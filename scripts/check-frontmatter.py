#!/usr/bin/env python3
"""check-frontmatter.py — validate Atlas skill frontmatter + shared refs.

Default mode: validate the repo (skills/atlas* vs shared/VERSION).
Bundle mode:  --bundle <dir> --target <target> validates a generated bundle.
Stdlib only.
"""
import re, sys, os

USER_INVOKED = {"atlas", "atlas-new", "atlas-resume", "atlas-mvp",
                "atlas-challenge", "atlas-questionnaire", "atlas-handoff",
                "atlas-audit"}
MODEL_INVOKED = {"atlas-decision", "atlas-oq", "atlas-research",
                 "atlas-system", "atlas-workstream", "atlas-design",
                 "atlas-sync", "atlas-issues"}
ALL = USER_INVOKED | MODEL_INVOKED

def err(e, msg): e.append(msg)
def parse_fm(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end < 0:
        return None
    fm = {}
    for line in text[3:end].strip().splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip()
    return fm

def yaml_policy(path):
    try:
        t = open(path).read()
    except OSError:
        return None
    m = re.search(r"allow_implicit_invocation:\s*(true|false)", t)
    return m.group(1) == "true" if m else None

def check_repo(root):
    errors = []
    shared = os.path.join(root, "shared")
    try:
        version = open(os.path.join(shared, "VERSION")).read().strip()
    except OSError:
        return ["FATAL: shared/VERSION missing"]
    skills_dir = os.path.join(root, "skills")
    found = set()
    for name in sorted(os.listdir(skills_dir)):
        sp = os.path.join(skills_dir, name)
        if not (name.startswith("atlas") and os.path.isdir(sp)):
            continue
        found.add(name)
        sk = os.path.join(sp, "SKILL.md")
        if not os.path.isfile(sk):
            err(errors, f"{name}: SKILL.md missing"); continue
        text = open(sk).read()
        fm = parse_fm(text)
        if fm is None:
            err(errors, f"{name}: invalid/missing YAML frontmatter"); continue
        if fm.get("name") != name:
            err(errors, f"{name}: frontmatter name '{fm.get('name')}' != dir")
        if fm.get("version") != version:
            err(errors, f"{name}: version '{fm.get('version')}' != shared/VERSION '{version}'")
        # Catch unquoted ': ' inside plain multi-line YAML scalars (breaks strict YAML parsers)
        fm_block = text[4:text.find("\n---", 3)].splitlines()
        in_block_scalar = False
        for ln in fm_block:
            if not ln.startswith(" "):
                in_block_scalar = ln.rstrip().endswith((">", "|", ">-", "|-"))
            elif not in_block_scalar and ": " in ln:
                err(errors, f"{name}: unquoted ': ' in plain multiline YAML scalar: {ln.strip()}")
        is_user = name in USER_INVOKED
        has_trig = "triggers: [user]" in text
        has_dmi = re.search(r"^disable-model-invocation:\s*true", text, re.M) is not None
        if is_user and not (has_trig and has_dmi):
            err(errors, f"{name}: user-invoked skill missing 'triggers: [user]' or 'disable-model-invocation: true'")
        if not is_user and (has_trig or has_dmi):
            err(errors, f"{name}: model-invoked skill must NOT set triggers/disable-model-invocation")
        oy = yaml_policy(os.path.join(sp, "agents", "openai.yaml"))
        want = not is_user
        if oy != want:
            err(errors, f"{name}: agents/openai.yaml allow_implicit_invocation={oy}, want {want}")
        for m in re.finditer(r"\.\./_atlas/([A-Za-z0-9_./<>-]+)", text):
            p = m.group(1)
            if "<" in p or p.endswith("/") or ".." in p or p == "...":
                continue
            if not os.path.exists(os.path.join(shared, p)):
                err(errors, f"{name}: broken ../_atlas/{p} in SKILL.md")
    missing = ALL - found
    if missing:
        err(errors, f"missing skills: {sorted(missing)}")
    return errors

def check_bundle(bdir, target):
    errors = []
    found = set()
    for name in sorted(os.listdir(bdir)):
        sp = os.path.join(bdir, name)
        if not (name.startswith("atlas") and os.path.isdir(sp)):
            continue
        found.add(name)
        sk = os.path.join(sp, "SKILL.md")
        if not os.path.isfile(sk):
            err(errors, f"{name}: SKILL.md missing"); continue
        text = open(sk).read()
        if "../_atlas/" in text:
            err(errors, f"{name}: leftover ../_atlas/ in bundled SKILL.md")
        for m in re.finditer(r"references/_atlas/([A-Za-z0-9_./<>-]+)", text):
            p = m.group(1)
            if "<" in p or p.endswith("/") or ".." in p or p == "...":
                continue
            if not os.path.exists(os.path.join(sp, "references/_atlas", p)):
                err(errors, f"{name}: broken references/_atlas/{p}")
        has_trig = "triggers: [user]" in text
        has_dmi = re.search(r"^disable-model-invocation:\s*true", text, re.M) is not None
        oy = yaml_policy(os.path.join(sp, "agents", "openai.yaml"))
        if target == "packhound":
            if has_trig or has_dmi:
                err(errors, f"{name}: packhound bundle still has user triggers")
            if oy is not True:
                err(errors, f"{name}: packhound bundle allow_implicit_invocation != true")
        # size limits
        total = 0
        for dp, _, fns in os.walk(sp):
            for fn in fns:
                sz = os.path.getsize(os.path.join(dp, fn))
                total += sz
                if sz >= 1024 * 1024:
                    err(errors, f"{name}: file {fn} >= 1 MiB")
        if total >= 8 * 1024 * 1024:
            err(errors, f"{name}: skill bundle >= 8 MiB")
    missing = ALL - found
    if missing:
        err(errors, f"missing skills in bundle: {sorted(missing)}")
    return errors

def main():
    args = sys.argv[1:]
    if "--bundle" in args:
        i = args.index("--bundle"); bdir = args[i + 1]
        target = args[args.index("--target") + 1] if "--target" in args else "generic"
        errors = check_bundle(bdir, target)
        label = f"bundle {bdir} (target {target})"
    else:
        errors = check_repo(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        label = "repo"
    if errors:
        print(f"check-frontmatter [{label}]: {len(errors)} error(s)")
        for e in errors:
            print("  ERROR " + e)
        sys.exit(1)
    print(f"check-frontmatter [{label}]: OK — all {len(ALL)} skills valid")
    sys.exit(0)

if __name__ == "__main__":
    main()
