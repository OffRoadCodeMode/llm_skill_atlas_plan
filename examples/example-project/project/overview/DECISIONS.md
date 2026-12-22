# Decisions — nightowl

> Index of every Decision Record in the project, maintained inline. The DR
> files are the source of truth; `audit` verifies this index against them.
> Owner is `project` or the slash-joined nesting path without
> `systems/`/`workstreams/` markers.

## Proposed

_None yet._

## Active decisions

| DR | Owner | Decision | Created | Link |
|----|-------|----------|---------|------|
| DR-001 | feed-collector | SQLite for the dedup store | 2026-10-23 | [DR-001](../systems/feed-collector/design/decisions/DR-001-sqlite-dedup-store.md) |

## Superseded

_None yet._

## Conventions

- Rows live in the table matching the DR's `status:` (proposed → Proposed,
  accepted → Active decisions, superseded → Superseded); links are exact
  relative paths from this file.
- Before writing a new DR, scan the Active table for a same-topic decision —
  a proposed DR does not displace an accepted one until it is itself accepted.
