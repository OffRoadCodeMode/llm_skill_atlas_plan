---
title: feed-collector
created: 2026-10-20
updated: 2026-10-24
type: system
system_type: backend
parent: none
status: active
phase: design
---

# System: feed-collector

> Identity + contents. Frontmatter changes are mirrored to the dashboard in the
> same action.

Fetches RSS/Atom feeds on a schedule, deduplicates entries against a local
store, and composes the daily digest email.

## Purpose
The only system the project has so far. Everything else (email sending,
scheduling) is expected to emerge as sub-systems or separate systems once the
fetch/parse core proves itself.

## Boundaries
- Owns: feed fetching, parsing, dedup storage, digest composition.
- Delegates: email delivery → future system (not yet created). Where the
  whole project runs (hosting/scheduling) is a project-wide choice, tracked in
  the project-level `hosting-options` workstream — not feed-collector's own
  research, because future systems (email, scheduler) depend on it too.

## Origin / informed by
Early feed-library survey: [rss-ecosystem](../../research/rss-ecosystem.md).
Spike: [feed-parse-benchmark](spikes/feed-parse-benchmark/spec.md).

## Research goals
| ID | We are researching to decide… | Status | Answered by |
|----|--------------------------------|--------|-------------|
| RG-001 | Where deduplicated entries are stored | answered | [DR-001](design/decisions/DR-001-sqlite-dedup-store.md) |

## Design
Selected baseline: [MVP](design/MVP/INDEX.md) — `approval: partial`
(product-owner, 2026-10-24; dedup storage only). Material in
`design/concept/` is context only; DRs cover their stated choices.
Index: [design/INDEX.md](design/INDEX.md).

## Design discussions
| Date | Discussion | Form | Outcome |
|------|-----------|------|---------|
| 2026-10-24 | [dedup storage for MVP](design/concept/discussions/2026-10-24-dedup.md) | synthesis | MVP baseline approved for storage only |

## Relationships
None yet — only system in the project.

## External Links
Code repo: https://github.com/offroadcodemode/nightowl (created, empty)

## Contents
> Maintained inline; verified by audit.

- [Design](design/INDEX.md) — selected: [MVP](design/MVP/INDEX.md) (partial);
  [decisions](design/decisions/), [concept](design/concept/)
- [Spikes](spikes/) — [feed-parse-benchmark](spikes/feed-parse-benchmark/spec.md)
- [Tasks](TASKS.md)
