---
type: design
status: fresh
confidence: high
mission_link: Local-first storage for daily feed deduplication
---

# MVP — dedup storage (approved slice)

Approved scope is **SQLite-backed dedup storage plus its thin wrapper module
only** — the store technology, single-file layout, and swap-ability are the
settled parts per [feed-collector/DR-001](../decisions/DR-001-sqlite-dedup-store.md).

Boundary: the entry schema fields (TASK-001) and digest rendering remain
un-agreed concept work — see [MVP scope](INDEX.md).
