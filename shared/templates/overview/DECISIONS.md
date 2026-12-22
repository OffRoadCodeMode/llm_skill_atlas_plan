# Decisions — <Project Name>

> Index of every Decision Record in the project, across all systems and
> workstreams (project-level and nested).
>
> **Maintained inline.** Whenever a DR is created, accepted, or superseded,
> add or move its row here **in the same action** — the index never lags.
> The DR files are the source of truth; `audit` verifies this index against them.

## Proposed

| DR | Owner | Decision | Created | Link |
|----|-------|----------|---------|------|
| DR-002 | <owner> | [one-line decision] | YYYY-MM-DD | [DR file](../decisions/DR-002-<slug>.md) |

## Active decisions

| DR | Owner | Decision | Created | Link |
|----|-------|----------|---------|------|
| DR-001 | <system/workstream> | [one-line decision] | YYYY-MM-DD | [DR file](../systems/<system>/design/decisions/DR-001-<slug>.md) |

## Superseded

| DR | Owner | Decision | Created | Superseded by | Link |
|----|-------|----------|---------|---------------|------|
| DR-000 | <owner> | [one-line decision] | YYYY-MM-DD | <owner>/DR-XXX | [DR file](../decisions/DR-000-<slug>.md) |

## Conventions

- **Table = frontmatter `status:`.** `proposed` → Proposed; `accepted` →
  Active decisions; `superseded` → Superseded. The DR file's frontmatter is
  the only state — there is no `## Status` body section to disagree with.
  Move the row in the same action as the status change.
- **Owner** is `project` (for `project/decisions/`) or the slash-joined
  nesting path **without** `systems/`/`workstreams/` markers — e.g.
  `van/electrical` (sub-system), `van/cad-design` (nested workstream),
  `financing` (project-level workstream).
- **Link** is the exact relative path to the DR file — from
  `project/overview/` that is `../decisions/…`, `../systems/…`, or
  `../workstreams/…` as appropriate.
- **Conflict scan before writing a DR:** before creating a new Decision
  Record, scan Active decisions (and Proposed) for a decision on the same
  topic. If one exists and the new DR disagrees with it, either supersede the
  old DR in the new DR (set its `supersedes:` frontmatter) or stop and flag
  the conflict to the user (see `../_atlas/audit.md` → check 16).
- Only an **accepted** DR closes what it settles (OQs, RGs, gate items);
  superseded DRs stay in place — history, never archived.
- DR IDs are per-owner; qualify across owners: `<owner>/DR-XXX`.
- Keep the Decision cell to one line — the DR file holds the context.
