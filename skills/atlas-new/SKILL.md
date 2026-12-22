---
name: atlas-new
description: >
  Onboard a project into the Atlas planning framework — greenfield
  or brownfield. Creates mission.md, DASHBOARD.md, CURRENT_STATE.md, the
  projects registry entry, and stamps atlas: 3.0.0. Use when starting
  planning for a project with no project/ folder yet.
version: 3.0.0
triggers: [user]
disable-model-invocation: true
---

# atlas-new — Onboard a project

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol. Only onboard when no plan exists.

Turn the working directory into an Atlas planning repo. Dependencies:
`../_atlas/conventions.md`, `../_atlas/interview.md`, `../_atlas/onboarding.md`,
`../_atlas/templates/` (agents-root, mission, baseline, dashboard, session-log).

## First-use orientation

If the user has never seen Atlas (no stamp, asks "what is this"): explain in
3 lines — a planning wiki of **systems** (things built, phase-gated) and
**workstreams** (processes completed), all tracing to `mission.md`, maintained
inline by agents — then continue.

## Step 0 — Greenfield or Brownfield?

Ask once, don't assume:

- **Greenfield** → interview (`../_atlas/interview.md` design-tree rounds)
  then write `mission.md` from `../_atlas/templates/mission.md`.
- **Brownfield / already in flight** → inspect reality **first** (code repos,
  existing docs, audits, CI, boards), then write
  `project/baseline.md` (`../_atlas/templates/baseline.md`) **before**
  `mission.md`. Register existing systems at their *actual* phase with
  `Call the Skill tool with "atlas-system"` (brownfield registration), and
  infer prior decisions as `commitment: directional` DRs via
  `Call the Skill tool with "atlas-decision"`.

## Steps

1. Interview: mission, vision, value prop, constraints, domain pack
   (`software` | `general` | custom — `../_atlas/domains/`). Facts are yours —
   look them up; decisions are theirs — numbered rounds with recommendations.
2. Scaffold the **day-one footprint** only:
   ```
   AGENTS.md (from ../_atlas/templates/agents-root.md, stamp atlas: 3.0.0)
   project/{mission.md,DASHBOARD.md} (+ baseline.md if brownfield)
   project/overview/{TASKS.md,DECISIONS.md}
   sessions/CURRENT_STATE.md (≤60 lines)
   sessions/week-XX/YYYY-MM-DD.md
   ```
   Everything else is created **on demand** (MVP.md at first slicing,
   decisions/, research/, standards/, out-of-scope.md, systems/, …).
3. Candidate systems & workstreams are *recommended* and confirmed — create
   them with `Call the Skill tool with "atlas-system"` / `"atlas-workstream"`,
   never by hand-scaffolding folders.
4. Register the project in `~/.atlas/projects.md` (name, plan path, domain,
   host, date). If the host overrides the registry location, use that (see
   your host file under `../_atlas/hosts/`).
5. Stamp `atlas: 3.0.0` in root `AGENTS.md` and the `DASHBOARD.md` header.
6. Record chosen companion skills in `AGENTS.md` (host file → "Companion").

## Finish

Show the generated tree + `mission.md`, ask the user to confirm the mission.
Then suggest: *"Run `/atlas-challenge` to stress-test it, or `/atlas-mvp` to
cut the first release slice."* Onboarding ends when the user confirms —
never roll straight into system creation silently.

## Rules

- Write into the **working directory**, never into the skill install.
- Standard relative links, no `[[wikilinks]]`; every artifact links ≥2 others.
- Keep `CURRENT_STATE.md` under 60 lines from line one.
