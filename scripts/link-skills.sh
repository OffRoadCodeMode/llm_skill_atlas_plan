#!/usr/bin/env bash
# link-skills.sh — install Atlas skills + shared/ (as _atlas/) into a host skills dir.
set -euo pipefail

HOST=devin DIR= COPY=0 FORCE=0 DRY=0
usage(){ cat <<USAGE
Usage: link-skills.sh [--host devin|claude|codex|cursor|all] [--dir <path>]
                      [--copy] [--force] [--dry-run]
Installs: shared/ -> <dest>/_atlas ; skills/atlas* -> <dest>/<skill>
USAGE
}
while [ $# -gt 0 ]; do case "$1" in
  --host) HOST="$2"; shift 2;;
  --dir) DIR="$2"; shift 2;;
  --copy) COPY=1; shift;;
  --force) FORCE=1; shift;;
  --dry-run) DRY=1; shift;;
  -h|--help) usage; exit 0;;
  *) echo "unknown option: $1" >&2; usage >&2; exit 1;;
esac; done

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
dest_for(){ case "$1" in
  devin) echo "$HOME/.config/devin/skills";;
  claude) echo "$HOME/.claude/skills";;
  codex) echo "$HOME/.agents/skills";;
  cursor) echo "$HOME/.cursor/skills";;
  *) echo "unknown host: $1" >&2; exit 1;;
esac; }

install_one(){ # src dest
  local src="$1" dst="$2"
  if [ -e "$dst" ] && [ ! -L "$dst" ]; then
    if [ "$FORCE" -eq 1 ]; then
      echo "  ! replacing existing non-symlink: $dst"
      if [ "$DRY" -eq 0 ]; then rm -rf "$dst"; fi
    else
      echo "ERROR: $dst exists and is not a symlink. Re-run with --force to replace, or move it aside." >&2
      exit 1
    fi
  fi
  if [ "$COPY" -eq 1 ]; then
    echo "  copy $src -> $dst"
    if [ "$DRY" -eq 0 ]; then rm -rf "$dst"; cp -R "$src" "$dst"; fi
  else
    echo "  link $dst -> $src"
    if [ "$DRY" -eq 0 ]; then ln -sfn "$src" "$dst"; fi
  fi
}

HOSTS=$([ "$HOST" = all ] && echo "devin claude codex cursor" || echo "$HOST")
for h in $HOSTS; do
  DEST=${DIR:-$(dest_for "$h")}
  echo "== host: $h -> $DEST"
  if [ "$DRY" -eq 0 ]; then mkdir -p "$DEST"; fi
  install_one "$ROOT/shared" "$DEST/_atlas"
  for d in "$ROOT"/skills/atlas*/; do
    install_one "$d" "$DEST/$(basename "$d")"
  done
done
if [ "$DRY" -eq 1 ]; then echo "Done. (dry-run — nothing written)"; else echo "Done."; fi
