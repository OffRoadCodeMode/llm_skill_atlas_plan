---
name: atlas-workstream
description: Create, advance, or complete an Atlas workstream — a process
  to complete (research push, migration, compliance effort), never a
  proto-system or fog placeholder. Project-level or nested in a system.
version: 3.0.0
---

# atlas-workstream — Processes you complete

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Full spec: `../_atlas/workstreams.md`. Template:
`../_atlas/templates/workstream/INDEX.md`.

## The placement test (strict)

A workstream is a **process with a completion state** — something you
finish, not something you build. Before creating one:

- **Not a proto-system.** If it will produce a built artifact with phases
  and design docs, it's a candidate system → `Call the Skill tool with
  "atlas-system"`.
- **Not a fog placeholder.** If the idea is too vague to name tasks, park
  it in `MVP.md` Fog of War (`Not yet specified`), not in an empty
  `0/0` workstream. An empty placeholder is audit-flagged drift.
- Right answer: "we need to complete X by doing tasks Y" — competitor
  review, vendor selection, compliance effort, migration.

## Create

- Project level: `project/workstreams/<name>/`. Nested (owned by one
  system): `systems/<sys>/workstreams/<name>/` with `system:` in INDEX
  frontmatter. Same structure both places: `INDEX.md` (`type: workstream`,
  `status`), `TASKS.md` checklist, `NOTES.md`, `decisions/`, `research/`
  on demand.
- Update `DASHBOARD.md` workstream row + `overview/TASKS.md` mirror inline.

## Advance / complete

- No phase gates — progress is the task checklist + NOTES.md narrative.
- DRs capture workstream decisions (`Call the Skill tool with
  "atlas-decision"`, home: `<ws>/decisions/`).
- On completion: mark `status: complete`, tick all tasks, mirror the
  dashboard row, and run the feeding system's gate check
  (`Call the Skill tool with "atlas-system"` — a completed feeding
  workstream is advance evidence).

## Anti-patterns this skill rejects

Proto-systems in disguise · fog placeholders · permanent "ongoing" buckets
with no completion state · workstream tasks duplicating dev-tracker coding
work (`../_atlas/conventions.md` → ownership rule).
