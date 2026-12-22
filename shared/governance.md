# Governance — Modifying Atlas

Atlas is a **standard**, not a per-project scratchpad. These rules keep it
coherent as it evolves.

## Layout (Atlas 3.0)

```
atlas/
├── skills/atlas*/           # The 16 skills (SKILL.md + agents/openai.yaml each)
├── shared/                  # Shared core — NOT a skill (no SKILL.md)
│   ├── VERSION              # Single source of truth for the Atlas version
│   ├── conventions.md  interview.md  governance.md  changelog.md
│   ├── hosts/               # Host adapters (devin, packhound, claude-code, …)
│   ├── domains/{software,general}/
│   └── templates/
└── scripts/
    ├── link-skills.sh       # Interactive install (symlink/copy into host dirs)
    ├── bundle-skills.sh     # Self-contained bundles (packhound|devin|claude|codex|generic)
    ├── check-frontmatter.py # Repo + bundle validator
    └── atlas-check.py       # Tier-1 plan validator (bundled with atlas-audit/atlas-sync)
```

## Rules

1. **Atlas is a standard** — don't modify it for project-specific needs. Put
   project-specific content in the project's `project/` folder or its
   `AGENTS.md`.
2. **Modifications must be justified** — a change to a skill should apply
   broadly, not just to the project in front of you.
3. **Log notable changes** — record what changed and why in `changelog.md`;
   bump `shared/VERSION` for convention changes (it is the single source of
   truth — each skill's `version:` frontmatter must match).
4. **Project-specific needs stay in the project.**
5. **Domain packs are shareable** — prefer adding a pack over bending the core.
6. **Host specifics stay in host adapters** (`shared/hosts/<host>.md`) — never
   hardcode one environment's tool names into core files.
7. **Invocation split is enforced** — `scripts/check-frontmatter.py` verifies
   every skill's `SKILL.md` frontmatter and `agents/openai.yaml` policy. Run it
   before committing skill changes.

## Versioning

The version (semver) lives in `shared/VERSION`; every `skills/*/SKILL.md`
`version:` field mirrors it. Projects stamp `atlas: X.Y.Z` in root `AGENTS.md`
and `DASHBOARD.md` — the stamp records the last version **successfully
applied** to the plan (set at onboarding or at the end of a completed upgrade,
not merely installed), so `atlas-resume` can offer the right migration and
`atlas-audit` can note drift.

**Every release carries an upgrade delta.** Each `changelog.md` release
section includes either an actionable migration checklist for plans coming
from the previous release(s) or an explicit "no structural change" note —
plus the checks to run (`atlas-check.py --strict`). The Upgrade protocol in
`changelog.md` is the bundled per-release agent runbook; active skills never
carry backwards-compatibility logic for old layouts.

## Maintaining Atlas

Manual, like any markdown-in-git project. Friction → edit → commit with the
`atlas:` prefix → note in `changelog.md` → run
`python3 scripts/check-frontmatter.py`.

**The agent's role is advisory.** It may surface recurring friction but does
not modify Atlas on its own.

## Vendored copies are read-only (upstream feedback rule)

Bundles produced by `bundle-skills.sh` (e.g. the Atlas bundle vendored into
PackHound) are **read-only in the downstream repo** — never edit them there.
Instead:

1. Log the friction in the consuming plan repo
   (`<app>-plan/plan/sessions/atlas-feedback.md` — a mechanical, gate-exempt
   write).
2. The Audit role vets recurring friction and files a `proposal` tagged
   `atlas-upstream`.
3. A human applies the fix in this Atlas repo, bumps `shared/VERSION`, and
   re-bundles downstream (`bundle-skills.sh --target packhound`).

This keeps one editable upstream and prevents divergent skill forks.

## Creating a host adapter

Every host file maps the same six capabilities (keep headings consistent):

| Capability | What the adapter must answer |
|---|---|
| Loading skill files | Which tool reads `../_atlas/...` paths, and what they resolve against (note: bundled installs expose them as `references/_atlas/`) |
| Memory pointer | Where the cross-session project signpost lives (default `~/.atlas/projects.md` registry + root `AGENTS.md`) |
| Scheduled audits | How/whether a recurring `atlas-audit` run can be scheduled |
| Delegation / sub-agents | How to spawn sub-agents; parallel support |
| Session search | Whether past conversations are searchable |
| Companion skills | Which optional skills exist and how to load them |

If the host lacks a capability, **say so explicitly** and name the fallback —
`generic.md` is the model. To add one: copy `generic.md`, fill in real tool
names, add a row to the router's host table, commit `host: add <host> adapter`.

## Creating a custom domain pack

Copy `shared/domains/general/` to `shared/domains/<name>/`, customize
`phases.md`, `system-types.md`, and `templates/`. Commit `domain:` prefix;
note in `changelog.md`. Packs are self-contained and never modify the core.
