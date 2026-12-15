---
name: atlas-decision
description: Capture, supersede, or review an Atlas Decision Record (DR).
  Use whenever a real choice is made — immediately, not later. Handles
  project-, system-, and workstream-level DRs, commitment levels
  (directional|committed), the 3-condition DR bar, and the post-capture
  inline checklist (DECISIONS row, OQ/RG closure, gate check).
version: 2.0.0
---

# atlas-decision — Capture decisions

Full DR spec: `../_atlas/decision-record.md`. Template:
`../_atlas/templates/decision-record.md`. Capture **immediately** when a
choice is made — deferred DRs are lost DRs.

## The 3-condition DR bar

A choice needs a **full DR** when ≥2 of: hard to reverse · surprising /
contested · a real trade-off with meaningful rejected options. One condition
→ a short DR or a line in the parent's NOTES/INDEX. None → just proceed.
When unsure, write the DR — cheap insurance.

## Homes & naming

- Canonical filename: **`DR-NNN-<slug>.md`**; legacy `DR-NNN.md` tolerated
  for v1.x projects.
- Homes: `project/decisions/` (project level — pre-system or cross-cutting),
  `<sys>/design/decisions/` (system), `<ws>/decisions/` (workstream).
  Numbered **per owner**; qualify cross-references (`sys/DR-003`).
- `commitment:` — `directional` for pre-system leanings and brownfield
  inferences that will promote into a system later; `committed` for settled
  decisions. Optional `supersedes:` when replacing a DR.

## Before writing

- Scan `project/overview/DECISIONS.md` Active table for same-topic DRs —
  if the new one disagrees, either `supersedes:` the old explicitly or
  **stop and flag the conflict** to the user.
- Check `project/overview/out-of-scope.md` — a decision that resurrects a
  rejected concept needs the revisit trigger met, or stop and flag it.

## After capture — the 4-step inline checklist (same action)

1. **Conflict scan** — re-check DECISIONS.md Active table; mark
   `contradicts:`/`supersedes:` as needed.
2. **DECISIONS.md row** — add to the Active table (or move superseded rows
   to Superseded) in the same edit.
3. **Close answered OQs** — `Call the Skill tool with "atlas-oq"` to resolve
   any `OQ-NNN` this DR answers (linking the DR).
4. **Mark answered RGs + gate check** — tick the `RG-NNN` in the owner's
   INDEX Research goals; if it was the last open gate item, propose the
   phase advance (`Call the Skill tool with "atlas-system"`).

## Rules

- One decision per DR. Context/Options/Decision/Consequences — the template
  is short on purpose.
- Directional DRs name the system they expect to promote into (or say
  "unowned"); `atlas-system` re-qualifies IDs on promotion (`git mv`).
- In chat, cite DRs with owner + context ("payments/DR-004, database
  choice") — never a bare ID.
