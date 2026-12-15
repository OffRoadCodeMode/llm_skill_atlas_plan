#!/usr/bin/env python3
"""atlas-check.py — Tier-1 mechanical validator for an Atlas plan repo.

Usage: python3 atlas-check.py [path] [--json] [--strict]
Plan root auto-detected: <path>/project or <path>/plan/project.
Exit codes: 0 clean, 1 errors, 2 merge-conflict halt.
Stdlib only.
"""
import json, os, re, sys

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
            fm[m.group(1)] = m.group(2).strip()
    return fm

def find_plan_root(path):
    for cand in (os.path.join(path, "project"), os.path.join(path, "plan", "project")):
        if os.path.isdir(cand):
            return os.path.dirname(cand), cand
    return path, None

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    strict = "--strict" in flags
    as_json = "--json" in flags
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
    link_re = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(#[^)]*)?\)")
    for f in check_set:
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

    # ---- 4. version stamp
    stamped = False
    for cand in (os.path.join(base, "AGENTS.md"), os.path.join(project, "DASHBOARD.md")):
        if os.path.isfile(cand):
            t = open(cand, encoding="utf-8").read()
            m = re.search(r"atlas:\s*v?([0-9.]+)", t, re.I) or re.search(r"Atlas\s+v([0-9.]+)", t, re.I)
            if m:
                stamped = True
                if m.group(1).startswith("1."):
                    report("INFO", f"project stamped atlas {m.group(1)} (v1.x — migration available via /atlas-audit)", cand)
    if not stamped:
        report("WARN", "no `atlas: <version>` stamp in AGENTS.md/DASHBOARD.md")

    # ---- 5. INDEX.md frontmatter + dashboard coverage
    dash = os.path.join(project, "DASHBOARD.md")
    dtext = open(dash, encoding="utf-8").read() if os.path.isfile(dash) else ""
    for dp, _, fns in os.walk(project):
        if "INDEX.md" in fns:
            p = os.path.join(dp, "INDEX.md")
            fm = fm_of(p)
            if fm is None or fm.get("type") not in ("system", "workstream"):
                report("WARN", "INDEX.md missing/invalid frontmatter type", p)
            name = os.path.basename(dp)
            if name not in dtext and fm:
                report("WARN", f"INDEX '{name}' not covered in DASHBOARD.md", p)

    # ---- 6. DRs: frontmatter + DECISIONS.md coverage
    dec_roll = os.path.join(project, "overview", "DECISIONS.md")
    droll = open(dec_roll, encoding="utf-8").read() if os.path.isfile(dec_roll) else ""
    dr_locs = [os.path.join(project, "decisions")]
    for dp, _, fns in os.walk(project):
        if os.path.basename(dp) == "decisions" and ("design" in dp or "workstreams" in dp):
            dr_locs.append(dp)
    dr_files = []
    for loc in set(dr_locs):
        if os.path.isdir(loc):
            for fn in os.listdir(loc):
                if re.match(r"^DR-\d+(-[A-Za-z0-9_-]+)?\.md$", fn):
                    dr_files.append(os.path.join(loc, fn))
    for p in dr_files:
        fm = fm_of(p) or {}
        if fm.get("type") != "decision":
            report("WARN", f"DR missing type: decision", p)
        if "confidence" not in fm:
            report("WARN", "DR missing confidence", p)
        num = re.match(r"DR-(\d+)", os.path.basename(p)).group(1)
        if os.path.basename(p) not in droll and f"DR-{num}" not in droll:
            report("WARN", f"{os.path.basename(p)} not indexed in overview/DECISIONS.md", p)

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
