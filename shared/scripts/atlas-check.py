#!/usr/bin/env python3
"""atlas-check.py — Tier-1 mechanical validator for an Atlas plan repo.

Usage: python3 atlas-check.py [path] [--json] [--strict]
       [--code-repo <repo>=<local-path> ...] [--code-root <dir>]
Plan root auto-detected: <path>/project or <path>/plan/project.
Exit codes: 0 clean, 1 errors, 2 merge-conflict halt.
Stdlib only.
"""
import json, os, re, sys
from datetime import date
from pathlib import Path

FINDINGS = []

JSON_MODE = False

def report(level, msg, path=None):
    FINDINGS.append({"level": level, "check": msg, "path": path})
    if not JSON_MODE:
        print(f"{level}: {msg}" + (f"  [{path}]" if path else ""))

def strip_fences(text):
    """Remove fenced code blocks and inline backtick spans."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    return text

def fm_of(path):
    try:
        t = open(path, encoding="utf-8").read()
    except OSError:
        return None
    if not t.startswith("---"):
        return None
    end = t.find("\n---", 3)
    if end < 0:
        return None
    fm = {}
    for line in t[3:end].strip().splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = re.split(r'\s+#', m.group(2), 1)[0].strip().strip("\"'")
    return fm

def find_plan_root(path):
    for cand in (os.path.join(path, "project"), os.path.join(path, "plan", "project")):
        if os.path.isdir(cand):
            return os.path.dirname(cand), cand
    return path, None

CODE_EXTS = (".py", ".ts", ".tsx", ".js", ".jsx", ".sh", ".go", ".rs",
             ".yaml", ".yml", ".json", ".toml", ".sql", ".dockerfile")

def split_pointer(tok):
    """Split 'rel/path[::symbol|:symbol|:line]' -> (rel_path, symbol|None)."""
    if "::" in tok:
        p, _, sym = tok.partition("::")
        sym = sym.strip()
        return p.strip(), (sym if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", sym) else None)
    m = re.match(r"^(.*):[0-9]+$", tok)  # :42 line ref — strip, no symbol
    if m:
        return m.group(1).strip(), None
    m = re.match(r"^(.*):([A-Za-z_][A-Za-z0-9_]*)$", tok)
    if m:
        return m.group(1).strip(), m.group(2)
    return tok.strip(), None

def extract_code_pointers(text):
    """Inline-backtick spans (outside fenced blocks) that look like
    repo-relative code paths. Yields (rel_path, symbol|None)."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    for m in re.finditer(r"`([^`\n]+)`", text):
        path, sym = split_pointer(m.group(1))
        if "/" not in path or "://" in path:
            continue
        if any(c.isspace() for c in path):  # inline command, not a path
            continue
        if path.startswith(("plan/", "project/")) or "..." in path:
            continue
        if "<" in path or "*" in path:
            continue
        if path.startswith(("/", "~", ".")) and not path.startswith((".github/", ".packhound/")):
            continue
        if not (path.endswith(CODE_EXTS) or os.path.basename(path) == "Dockerfile"):
            continue
        yield path, sym

def symbol_in_file(fpath, sym):
    try:
        src = open(fpath, encoding="utf-8", errors="replace").read()
    except OSError:
        return True
    esc = re.escape(sym)
    if re.search(r"(?:def|class|function)\s+" + esc + r"\b|" + esc + r"\s*=", src):
        return True
    return re.search(r"\b" + esc + r"\b", src) is not None

def resolve_repo(repo, code_repo_map, code_root):
    """Map a system `repo:` value to a local checkout dir, or None."""
    name = repo.rsplit("/", 1)[-1]
    for key in (repo, name):
        if key in code_repo_map and os.path.isdir(code_repo_map[key]):
            return code_repo_map[key]
    if code_root:
        for cand in (os.path.join(code_root, repo), os.path.join(code_root, name)):
            if os.path.isdir(cand):
                return cand
    return None

def feat_shipped(path):
    try:
        t = open(path, encoding="utf-8").read()
    except OSError:
        return False
    return re.search(r"^\s*Delivery:\s*(shipped|released)\b", t, re.I | re.M) is not None


def check_stamps(base, project):
    """Check #4: both plan stamps vs installed VERSION. Read-only — reports
    findings, never repairs or restamps."""
    installed = (Path(__file__).resolve().parents[1] / 'VERSION').read_text(encoding='utf-8').strip()
    stamps = []
    for path in (Path(base)/'AGENTS.md', Path(project)/'DASHBOARD.md'):
        text = path.read_text(encoding='utf-8') if path.is_file() else ''
        values = re.findall(r'(?im)^[ \t]*(?:>[ \t]*)?(?:Governed by Atlas[ \t]*[-—:][ \t]*)?atlas:[ \t]*([^\s]+)[ \t]*$',
                            strip_fences(text))
        if len(values) != 1 or not re.fullmatch(r'\d+\.\d+\.\d+', values[0]):
            report('ERROR', 'Missing or ambiguous Atlas stamp; confirm source with user before upgrade', str(path))
        else:
            stamps.append(values[0])
    if len(stamps) != 2:
        return
    if stamps[0] != stamps[1]:
        report('ERROR', f'Conflicting Atlas stamps {stamps}; confirm source with user before upgrade')
    elif stamps[0] != installed:
        newer = tuple(map(int, stamps[0].split('.'))) > tuple(map(int, installed.split('.')))
        action = 'update installed skills; never downgrade the plan' if newer else 'use /atlas-resume and changelog.md for a user-confirmed upgrade'
        report('ERROR', f'Atlas stamp {stamps[0]} differs from installed {installed}; {action}')

def sections(text):
    """'## ' headings -> body text. Fenced code blocks stripped so inline
    examples are not parsed as real sections/rows; inline `code` spans kept
    (rollup cells may be code-formatted)."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    parts = re.split(r'^##[ \t]+(.+?)[ \t]*$', text, flags=re.M)
    return dict(zip(parts[1::2], parts[2::2]))

def check_design(folder):
    """Check #5b: validate a system's design/ folder — design index, baseline
    frontmatter/sections, scope-link placement, selected: consistency."""
    idx = folder / 'INDEX.md'
    fm = fm_of(idx) or {}
    if fm.get('type') != 'design-index':
        report('ERROR', 'Expected design-index', str(idx))
    versions = set()
    baselines = []
    for item in sorted(folder.iterdir()):
        if item.name.startswith('.') or item.name in {'INDEX.md', 'concept', 'decisions', '_archive'}:
            continue
        p = item / 'INDEX.md'
        data = fm_of(p) or {}
        if (not item.is_dir() or data.get('type') != 'design-baseline'
                or item.name in ('none', 'MVP-light', 'Later', 'Out')):
            report('ERROR', 'Unclassified design material: use concept/ or a versioned baseline', str(item))
            continue
        versions.add(item.name)
        baselines.append((item, p, data))
    root = folder.resolve()
    for item, p, data in baselines:
        body = sections(p.read_text(encoding='utf-8'))
        try:
            date.fromisoformat(data.get('approved_on', ''))
        except ValueError:
            report('ERROR', 'Missing or invalid approved_on', str(p))
        if (data.get('version') != item.name or data.get('approval') not in ('partial', 'approved')
                or not data.get('approved_by', '').strip() or '<' in data.get('approved_by', '')):
            report('ERROR', 'Invalid baseline version, approval or approved_by', str(p))
        for heading in ('Approved scope', 'Sources', 'Gaps'):
            if not body.get(heading, '').strip():
                report('ERROR', f'Missing baseline section: {heading}', str(p))
        # Approved scope must link concrete artifacts inside this or an
        # explicitly inherited sibling version folder — never concept/,
        # decisions/, an INDEX, or anything outside design/.
        scope = body.get('Approved scope', '')
        links = re.findall(r'\[[^\]]+\]\(([^)#\s]+)', scope)
        if scope.strip() and not links:
            report('ERROR', 'Baseline Approved scope needs concrete artifact links', str(p))
        for link in links:
            tgt = (p.parent / link).resolve()
            try:
                rel = tgt.relative_to(root)
            except ValueError:
                report('ERROR', f'Baseline scope link escapes design/: {link}', str(p))
                continue
            if (len(rel.parts) < 2 or rel.parts[0] not in versions
                    or rel.parts[-1] == 'INDEX.md' or not tgt.is_file()):
                report('ERROR', f'Baseline scope link outside a version folder: {link}', str(p))
        srcs = body.get('Sources', '')
        if srcs.strip() and not re.findall(r'\[[^\]]+\]\(([^)#\s]+)', srcs):
            report('ERROR', 'Baseline Sources needs a provenance link', str(p))
        gaps = body.get('Gaps', '').strip()
        if data.get('approval') == 'partial' and gaps.lstrip('-* \t').strip().rstrip('.').lower() == 'none':
            report('ERROR', 'Partial baseline must list its remaining Gaps (not "none")', str(p))
    if fm.get('selected') not in versions | {'none'} or (versions and fm.get('selected') == 'none'):
        report('ERROR', 'Invalid selected design baseline', str(idx))

def verbatim_files(project):
    """Discussion captures marked `verbatim` in system indexes — their literal
    links are history, not active links to verify."""
    files = set()
    for idx in Path(project).rglob('INDEX.md'):
        if '_archive' in idx.parts:
            continue
        fm = fm_of(idx) or {}
        if fm.get('type') != 'system':
            continue
        try:
            body = sections(idx.read_text(encoding='utf-8'))
        except OSError:
            continue
        for line in body.get('Design discussions', '').splitlines():
            cells = [c.strip().strip('`') for c in line.strip().strip('|').split('|')]
            if 'verbatim' not in cells:
                continue
            for m in re.finditer(r'\[[^\]]+\]\((design/concept/discussions/[^/)#\s]+\.md)\)', line):
                files.add(str(idx.parent / m.group(1)))
    return files

def decision_owner(parent):
    """Owner ('project' or slash-joined nesting names) for a DR's decisions/
    dir relative to project/, or None when the home is not canonical."""
    if parent == Path('decisions'):
        return 'project'
    parts = parent.parts
    if parts[-2:] == ('design', 'decisions') and len(parts) % 2 == 0:
        pairs = parts[:-2]
        if not pairs or any(k != 'systems' for k in pairs[::2]):
            return None
    elif len(parts) >= 3 and len(parts) % 2 == 1 and parts[-3::2] == ('workstreams', 'decisions'):
        pairs = parts[:-1]
        if any(k != 'systems' for k in pairs[:-2:2]):
            return None
    else:
        return None
    return '/'.join(pairs[1::2])

def check_code_pointers(project, code_repo_map, code_root, strict):
    """Check #9: verify code pointers in active system docs against local
    checkouts. Runs only when at least one code repo is mapped."""
    systems_root = os.path.join(project, "systems")
    if not os.path.isdir(systems_root):
        return
    for dp, _, fns in os.walk(systems_root):
        if "_archive" in dp.split(os.sep) or "INDEX.md" not in fns:
            continue
        fm = fm_of(os.path.join(dp, "INDEX.md")) or {}
        if fm.get("type") != "system":
            continue
        repo = fm.get("repo")
        if not repo:
            continue
        repo_dir = resolve_repo(repo, code_repo_map, code_root)
        if repo_dir is None:
            report("INFO", f"system '{os.path.basename(dp)}' repo '{repo}' not checked out locally — code pointers unverified",
                   os.path.join(dp, "INDEX.md"))
            continue
        files = [os.path.join(dp, "INDEX.md")]
        if "standards.md" in fns:
            files.append(os.path.join(dp, "standards.md"))
        # Approved contracts only: design/<version>/contracts/*.md whose
        # version folder is a real design-baseline (concept/draft contracts
        # and the retired design/contracts/ path are not checked).
        for c in sorted(Path(dp).glob("design/*/contracts/*.md")):
            cfm = fm_of(c.parent.parent / "INDEX.md") or {}
            if cfm.get("type") == "design-baseline":
                files.append(str(c))
        fdir = os.path.join(dp, "features")
        if os.path.isdir(fdir):
            for fn in sorted(os.listdir(fdir)):
                if not (fn.startswith("FEAT-") and fn.endswith(".md")):
                    continue
                fp = os.path.join(fdir, fn)
                if not feat_shipped(fp):
                    files.append(fp)
        for f in files:
            try:
                text = open(f, encoding="utf-8").read()
            except OSError:
                continue
            seen, checked = set(), {}
            for path, sym in extract_code_pointers(text):
                if (path, sym) in seen:
                    continue
                seen.add((path, sym))
                if path not in checked:
                    checked[path] = os.path.exists(os.path.join(repo_dir, path))
                    if not checked[path]:
                        report("ERROR" if strict else "WARN",
                               f"missing code pointer '{path}' in {repo}", f)
                if checked[path] and sym and not symbol_in_file(os.path.join(repo_dir, path), sym):
                    report("WARN", f"symbol '{sym}' not found in '{path}' ({repo})", f)

def main():
    args, flags, code_repo_specs, code_root = [], set(), [], None
    argv = sys.argv[1:]
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--code-repo" and i + 1 < len(argv):
            code_repo_specs.append(argv[i + 1]); i += 2; continue
        if a.startswith("--code-repo="):
            code_repo_specs.append(a.split("=", 1)[1]); i += 1; continue
        if a == "--code-root" and i + 1 < len(argv):
            code_root = argv[i + 1]; i += 2; continue
        if a.startswith("--code-root="):
            code_root = a.split("=", 1)[1]; i += 1; continue
        if a.startswith("--"):
            flags.add(a)
        else:
            args.append(a)
        i += 1
    strict = "--strict" in flags
    as_json = "--json" in flags
    code_repo_map = {}
    for spec in code_repo_specs:
        repo, sep, path = spec.partition("=")
        if sep and repo:
            code_repo_map[repo] = os.path.abspath(path)
    if code_root:
        code_root = os.path.abspath(code_root)
    global JSON_MODE
    JSON_MODE = as_json
    root = os.path.abspath(args[0] if args else ".")
    base, project = find_plan_root(root)
    if project is None:
        print(f"FATAL: no project/ or plan/project under {root}")
        sys.exit(1)
    sessions = os.path.join(base, "sessions")

    # ---- 1. merge-conflict markers -> HALT
    halt = False
    for dp, _, fns in os.walk(base):
        if ".git" in dp.split(os.sep):
            continue
        for fn in fns:
            if not fn.endswith(".md"):
                continue
            p = os.path.join(dp, fn)
            try:
                in_fence = False
                for i, line in enumerate(open(p, encoding="utf-8"), 1):
                    if line.startswith("```"):
                        in_fence = not in_fence
                        continue
                    if in_fence:
                        continue
                    if re.match(r"^(<{7}|={7}|>{7})\s", line):
                        report("HALT", f"merge-conflict marker in {p}:{i}", p)
                        halt = True
                        break
            except OSError:
                pass
    if halt:
        if as_json:
            print(json.dumps({"root": root, "summary": {"errors": len([f for f in FINDINGS if f["level"] == "HALT"]), "warnings": 0, "info": 0}, "findings": FINDINGS}, indent=1))
        sys.exit(2)

    md_files = []
    for dp, _, fns in os.walk(base):
        if ".git" in dp.split(os.sep):
            continue
        for fn in fns:
            if fn.endswith(".md"):
                md_files.append(os.path.join(dp, fn))

    # ---- 2. broken relative links (AGENTS.md, project/**, sessions/CURRENT_STATE.md)
    check_set = [f for f in md_files
                 if os.path.basename(f) == "AGENTS.md"
                 or f.startswith(project + os.sep)
                 or f == os.path.join(sessions, "CURRENT_STATE.md")]
    verbatim = verbatim_files(project)
    link_re = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(#[^)]*)?\)")
    for f in check_set:
        if os.path.normpath(f) in verbatim:
            continue  # indexed verbatim capture: literal links are history
        text = strip_fences(open(f, encoding="utf-8").read())
        for m in link_re.finditer(text):
            tgt = m.group(1)
            if re.match(r"^[a-z]+://|mailto:", tgt):
                continue
            tpath = os.path.normpath(os.path.join(os.path.dirname(f), tgt))
            if not os.path.exists(tpath):
                report("ERROR", f"broken link {tgt}", f)

    # ---- 3. CURRENT_STATE.md cap
    cs = os.path.join(sessions, "CURRENT_STATE.md")
    if os.path.isfile(cs):
        n = sum(1 for _ in open(cs, encoding="utf-8"))
        limit = 60 if strict else 80
        if n > limit or (strict and n > 60):
            report("ERROR", f"CURRENT_STATE.md is {n} lines (> {limit})", cs)
        elif n > 60:
            report("WARN", f"CURRENT_STATE.md is {n} lines (> 60 snapshot cap)", cs)
    else:
        report("WARN", "sessions/CURRENT_STATE.md missing", cs)

    # ---- 4. version stamps vs installed VERSION (read-only; a mismatch is a
    # finding for /atlas-resume — other checks still run on the old-stamped plan)
    check_stamps(base, project)

    # ---- 5. INDEX.md frontmatter + dashboard coverage + design/ folders
    dash = os.path.join(project, "DASHBOARD.md")
    dtext = open(dash, encoding="utf-8").read() if os.path.isfile(dash) else ""
    for dp, _, fns in os.walk(project):
        if "INDEX.md" not in fns:
            continue
        p = os.path.join(dp, "INDEX.md")
        parts = os.path.relpath(dp, project).split(os.sep)
        # A real <sys>/design/INDEX.md or <sys>/design/<version>/INDEX.md is
        # check_design's job — not the generic system/workstream INDEX check
        # (a workstream or sibling named "design" still gets checked here).
        if (len(parts) >= 3 and parts[-1] == "design" and parts[-3] == "systems"
                and len(parts) % 2 == 1):
            continue
        if (len(parts) >= 4 and parts[-2] == "design" and parts[-4] == "systems"
                and len(parts) % 2 == 0 and parts[-1] not in ("concept", "decisions")):
            continue
        fm = fm_of(p)
        if fm is None or fm.get("type") not in ("system", "workstream"):
            report("WARN", "INDEX.md missing/invalid frontmatter type", p)
        name = os.path.basename(dp)
        if name not in dtext and fm:
            report("WARN", f"INDEX '{name}' not covered in DASHBOARD.md", p)
        if fm and fm.get("type") == "system":
            design = Path(dp) / "design"
            if design.is_dir():
                check_design(design)

    # ---- 6. DRs: canonical home + frontmatter + DECISIONS.md row match
    dec_roll = os.path.join(project, "overview", "DECISIONS.md")
    droll = open(dec_roll, encoding="utf-8").read() if os.path.isfile(dec_roll) else ""
    headings = {"accepted": "Active decisions", "proposed": "Proposed",
                "superseded": "Superseded"}
    rows = []
    for heading, body in sections(droll).items():
        if heading not in headings.values():
            continue
        for line in body.splitlines():
            cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
            if len(cells) < 3 or not re.fullmatch(r"DR-\d+", cells[0]):
                continue
            m = re.search(r"\]\(([^)]+)\)", cells[-1])
            rows.append((heading, cells[0], cells[1], m.group(1) if m else ""))
    seen_ids = {}
    for p in sorted(Path(project).rglob("DR-*.md")):
        if "_archive" in p.parts:
            continue
        name = p.name
        if not re.fullmatch(r"DR-\d+-[A-Za-z0-9_-]+\.md", name):
            report("ERROR", "DR filename must be canonical DR-NNN-<slug>.md", str(p))
            continue
        # Canonical home: project/decisions/, (systems/<n>/)+design/decisions/,
        # or (systems/<n>/)*(workstreams/<n>/)?decisions/.
        owner = decision_owner(p.parent.relative_to(project))
        if owner is None:
            report("ERROR", "DR not in a canonical decisions/ home "
                   "(project/decisions/, <sys>/design/decisions/, <ws>/decisions/)", str(p))
            continue
        dr_id = re.match(r"DR-\d+", name).group(0)
        fm = fm_of(p) or {}
        if fm.get("type") != "decision":
            report("ERROR", "DR missing/invalid type: decision", str(p))
        if fm.get("status") not in headings:
            report("ERROR", "DR status must be proposed | accepted | superseded", str(p))
        if fm.get("commitment") not in ("directional", "committed"):
            report("ERROR", "DR commitment must be directional | committed", str(p))
        if "confidence" not in fm:
            report("WARN", "DR missing confidence", str(p))
        if dr_id in seen_ids.setdefault(owner, set()):
            report("ERROR", f"duplicate {dr_id} for owner '{owner}'", str(p))
        else:
            seen_ids[owner].add(dr_id)
        expected = (headings.get(fm.get("status")), dr_id, owner,
                    Path(os.path.relpath(str(p), os.path.dirname(dec_roll))).as_posix())
        if expected in rows:
            rows.remove(expected)
        else:
            report("ERROR", f"{name}: no matching DECISIONS.md row "
                   f"(expected [{expected[0]}] | {dr_id} | {owner} | … | {expected[3]})", str(p))
    for row in rows:
        report("ERROR", f"DECISIONS.md row has no matching DR on disk: {row[1]} (owner {row[2]})",
               dec_roll)

    # ---- 7. feature specs
    feat_ids = {}
    feat_files = []
    for dp, _, fns in os.walk(project):
        for fn in fns:
            if re.match(r"^FEAT-\d+", fn) and fn.endswith(".md"):
                feat_files.append(os.path.join(dp, fn))
                num = re.match(r"FEAT-(\d+)", fn).group(1)
                feat_ids.setdefault(num, []).append(os.path.join(dp, fn))
    for num, paths in feat_ids.items():
        if len(paths) > 1:
            report("ERROR", f"duplicate FEAT-{num}: {paths}")
    for p in feat_files:
        t = strip_fences(open(p, encoding="utf-8").read())
        if not re.search(r"^##\s+acceptance\s+criteria\b", t, re.I | re.M):
            report("WARN", "feature spec missing '## Acceptance criteria'", p)
        baseline = (fm_of(p) or {}).get('baseline')
        if baseline:
            target = Path(p).parent / baseline
            if (not re.fullmatch(r'\.\./design/[^/]+/INDEX\.md', baseline)
                    or (fm_of(target) or {}).get('type') != 'design-baseline'):
                report('ERROR', 'Feature baseline must link an agreed design/<version>/INDEX.md', p)
    task_rows = set()
    for dp, _, fns in os.walk(project):
        for fn in fns:
            if fn == "TASKS.md":
                p_ = os.path.join(dp, fn)
                t = strip_fences(open(p_, encoding="utf-8").read())
                for line in t.splitlines():
                    for m in re.finditer(r"FEAT-(\d+)", line):
                        task_rows.add((p_, m.group(1)))
    for f, num in sorted(task_rows):
        report("WARN", f"FEAT-{num} appears as a task row in TASKS.md (coding tasks live in the dev tracker)", f)

    # ---- 8. pre-implementation standards warning (software domain)
    software = "software" in dtext or os.path.isdir(os.path.join(project, "standards"))
    has_proj_std = os.path.isfile(os.path.join(project, "standards", "coding-standards.md"))
    for dp, _, fns in os.walk(os.path.join(project, "systems") if os.path.isdir(os.path.join(project, "systems")) else project):
        if "INDEX.md" in fns:
            fm = fm_of(os.path.join(dp, "INDEX.md")) or {}
            if fm.get("type") == "system" and fm.get("phase") in ("design", "implementation", "deployed"):
                sys_std = os.path.isfile(os.path.join(dp, "standards.md"))
                if software and not (has_proj_std or sys_std):
                    report("WARN", f"system '{os.path.basename(dp)}' in phase '{fm.get('phase')}' without coding standards (project/standards/coding-standards.md or <sys>/standards.md)", os.path.join(dp, "INDEX.md"))

    # ---- 9. code-pointer verification (only when repos mapped)
    if code_repo_map or code_root:
        check_code_pointers(project, code_repo_map, code_root, strict)

    errors = [f for f in FINDINGS if f["level"] in ("ERROR", "HALT")]
    warns = [f for f in FINDINGS if f["level"] == "WARN"]
    infos = [f for f in FINDINGS if f["level"] == "INFO"]
    if as_json:
        print(json.dumps({"root": root,
                          "summary": {"errors": len(errors), "warnings": len(warns), "info": len(infos)},
                          "findings": FINDINGS}, indent=1))
    else:
        print(f"\natlas-check [{root}]: {len(errors)} error(s), {len(warns)} warning(s), {len(infos)} info")
    sys.exit(1 if errors else 0)

if __name__ == "__main__":
    main()
