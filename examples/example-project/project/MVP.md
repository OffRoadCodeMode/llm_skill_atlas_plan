---
title: MVP — nightowl
created: 2026-10-24
updated: 2026-10-24
type: design
status: fresh
mission_link: The smallest release that proves the digest pipeline works end to end
---

# MVP — nightowl

## The cut
A personal RSS digest CLI: fetch configured feeds, dedup against a local
store, render a digest email, send it on a schedule. No web UI, no
multi-user — the smallest thing that delivers a daily digest to JD.

## Exit criteria
- [ ] One scheduled run produces a deduplicated digest email end to end
- [ ] Zero entries re-sent across two consecutive runs (dedup proven)

## Feature table
| Feature | Slice | Spec | Notes |
|---------|-------|------|-------|
| Feed fetch + parse | MVP | Not yet specified | feedparser validated by spike |
| Dedup store | MVP | Not yet specified | SQLite per feed-collector/DR-001 |
| Digest render + email send | MVP | Not yet specified | depends on hosting-options outcome |
| Web dashboard | Out | — | see out-of-scope when created |

## Estimate Headroom
| Feature | Original Est | Projected | Headroom | Notes |
|---------|--------------|-----------|----------|-------|
| Feed fetch + parse | 2d | 2d | 0 | spike de-risked parsing |
| Dedup store | 1d | 1d | 0 | DR-001 committed |
| Digest render + email | 3d | 3d | 0 | free-tier email TBD |

## Sharp Frontier
- SQLite dedup store chosen (feed-collector/DR-001, committed).
- `feedparser` parses 39/40 real feeds (feed-parse-benchmark spike).

## Fog of War
- Outbound email mechanism on the target host — `Not yet specified` (hosting-options open question).

## Out of scope
No [overview/out-of-scope.md](overview/out-of-scope.md) yet — created on first rejected concept.

## Design baselines
| Release | System | Baseline | Approval |
|---------|--------|----------|----------|
| MVP | feed-collector | [MVP](systems/feed-collector/design/MVP/INDEX.md) | partial (dedup storage only) |

## Candidate systems
- feed-collector (registered, design phase)
- digest-mailer (candidate; forms once hosting-options concludes)
