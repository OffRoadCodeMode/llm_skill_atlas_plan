#!/usr/bin/env bash
# bundle-skills.sh — build a self-contained Atlas bundle for a target host.
set -euo pipefail

TARGET= OUT= CLEAN=0
usage(){ cat <<USAGE
Usage: bundle-skills.sh --target packhound|devin|claude|codex|generic --out <dir> [--clean]
Copies each skills/atlas* into <out>/<skill>/ with shared/ vendored as
<out>/<skill>/references/_atlas/ and ../_atlas/ links rewritten to
references/_atlas/ (so ../_atlas/scripts/atlas-check.py resolves inside
the bundle). --target packhound strips user-trigger frontmatter for
autonomous invocation.
USAGE
}
while [ $# -gt 0 ]; do case "$1" in
  --target) TARGET="$2"; shift 2;;
  --out) OUT="$2"; shift 2;;
  --clean) CLEAN=1; shift;;
  -h|--help) usage; exit 0;;
  *) echo "unknown option: $1" >&2; usage >&2; exit 1;;
esac; done
if [ -z "$TARGET" ] || [ -z "$OUT" ]; then
  echo "ERROR: --target and --out are required" >&2; usage >&2; exit 1
fi
case "$TARGET" in packhound|devin|claude|codex|generic) ;; *) echo "ERROR: bad target '$TARGET'" >&2; exit 1;; esac

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [ "$CLEAN" -eq 1 ]; then rm -rf "$OUT"; fi
mkdir -p "$OUT"

count=0
for d in "$ROOT"/skills/atlas*/; do
  name="$(basename "$d")"; dest="$OUT/$name"
  mkdir -p "$dest"
  cp -R "$d"/. "$dest/"
  mkdir -p "$dest/references"
  rm -rf "$dest/references/_atlas"
  cp -R "$ROOT/shared" "$dest/references/_atlas"
  count=$((count+1))
done

# Rewrite ../_atlas/ -> references/_atlas/ in SKILL.md + bundled _atlas files,
# and (packhound) strip user triggers — portable via python3, pipefail-safe.
python3 - "$OUT" "$TARGET" <<'PY'
import os, re, sys
out, target = sys.argv[1], sys.argv[2]
for name in sorted(os.listdir(out)):
    sp = os.path.join(out, name)
    if not (name.startswith("atlas") and os.path.isdir(sp)):
        continue
    files = [os.path.join(sp, "SKILL.md")]
    atdir = os.path.join(sp, "references", "_atlas")
    for dp, _, fns in os.walk(atdir):
        for fn in fns:
            files.append(os.path.join(dp, fn))
    for f in files:
        try:
            t = open(f, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError):
            continue
        t2 = t.replace("../_atlas/", "references/_atlas/")
        if target == "packhound" and f.endswith("SKILL.md"):
            t2 = re.sub(r"^triggers: \[user\]\n", "", t2, flags=re.M)
            t2 = re.sub(r"^disable-model-invocation: true\n", "", t2, flags=re.M)
        if t2 != t:
            open(f, "w", encoding="utf-8").write(t2)
    if target == "packhound":
        oy = os.path.join(sp, "agents", "openai.yaml")
        if os.path.isfile(oy):
            t = open(oy).read()
            open(oy, "w").write(t.replace("allow_implicit_invocation: false",
                                          "allow_implicit_invocation: true"))
PY

if [ "$TARGET" = packhound ]; then
  STRIP="yes (triggers/disable-model-invocation removed; implicit invocation on)"
else
  STRIP="no"
fi

echo "== Bundle summary (target: $TARGET, out: $OUT)"
echo "skills: $count"
echo "total size: $(du -sh "$OUT" | cut -f1)"
echo "largest file: $(find "$OUT" -type f -exec du -h {} + | sort -rh | head -1)"
echo "packhound trigger-strip: $STRIP"
