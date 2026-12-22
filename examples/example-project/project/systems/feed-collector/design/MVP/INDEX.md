---
type: design-baseline
version: MVP
approval: partial
approved_by: product-owner
approved_on: 2026-10-24
---

# Design baseline — feed-collector MVP

## Approved scope
- [dedup storage](dedup.md) — SQLite-backed deduplication store **only**;
  entry schema fields and digest rendering are not covered.

## Sources
- [dedup design discussion](../concept/discussions/2026-10-24-dedup.md) —
  synthesis where the product-owner confirmed the storage slice
- [feed-collector/DR-001](../decisions/DR-001-sqlite-dedup-store.md) —
  committed decision for SQLite

## Gaps
- Entry schema (TASK-001) — fields not yet agreed
- Digest render + email send — awaits hosting-options outcome

## Links
- Design index: [../INDEX.md](../INDEX.md)
