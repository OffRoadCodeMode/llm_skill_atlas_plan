---
type: design-baseline
version: <MVP>                  # project-defined release ID; the folder name
approval: partial               # partial | approved — nothing else
approved_by: <role>             # the human design owner who confirmed
approved_on: YYYY-MM-DD
---

# Design baseline — <system> <version>

> What was **explicitly agreed** for this release, recorded at approval time.
> Contract: `../_atlas/design-baselines.md`. Amend only on explicit
> re-approval, or supersede with a successor version that links back.

## Approved scope
- [exact accepted artifact](<file>.md) — [boundaries: which parts are approved,
  which are not; for inherited-unchanged items pin the revision or name the
  successor]

## Sources
- [source concept](../concept/<doc>.md) — [what was taken from it]
- [<owner>/DR-NNN](../decisions/DR-NNN-<slug>.md) — [the commitment it makes]
<!-- List every applicable owner-qualified DR link. -->

## Gaps
- [remaining un-agreed scope — write "none" explicitly if complete]

## Links
- Design index: [../INDEX.md](../INDEX.md)
- Baseline artifacts live in `diagrams/` / `contracts/` here **when they
  exist** — link only folders/files that are actually present.
