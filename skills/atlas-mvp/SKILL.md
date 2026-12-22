---
name: atlas-mvp
description: Shape or re-baseline the project's MVP and release slices.
  Owns project/MVP.md — the cut, exit criteria, feature table
  (MVP|MVP-light|Later|Out), Sharp Frontier vs Fog of War, Estimate
  Headroom, out-of-scope links, and candidate system promotion. Use when
  scoping a release, cutting features, or re-planning after drift.
version: 3.0.0
triggers: [user]
disable-model-invocation: true
---

# atlas-mvp — Shape the MVP / release slice

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Hard dependency: an Atlas project with `mission.md` (`/atlas-new` first).
Template: `../_atlas/templates/mvp.md`. Interview style:
`../_atlas/interview.md`.

`project/MVP.md` is the single slice-of-record between mission and systems.
A healthy MVP doc has two honest halves: the **Sharp Frontier** (decided,
traced to DRs/specs) and the **Fog of War** (named `Not yet specified`
unknowns — visible, never silently assumed).

**Slices are not design baselines.** `MVP`, `MVP-light`, `Later`, `Out` mark
feature scope; a `design/<version>/` baseline marks agreed *design*. MVP and
V1 are distinct baselines unless MVP.md maps them explicitly — record the
release↔baseline mapping in MVP.md as baselines are approved
(`../_atlas/design-baselines.md` → "Versions and releases"). Including a
feature in the MVP is not design approval.

## Shaping (first pass)

1. Interview the cut: smallest release that proves the mission's value prop.
   Write **The cut** (one paragraph) + checkable **Exit criteria**.
2. Feature table — every candidate feature gets a slice:
   `MVP | MVP-light | Later | Out`. `MVP-light` = descoped fallback if
   estimates slip. `Out` entries move to `overview/out-of-scope.md`
   (`../_atlas/templates/out-of-scope.md`) — create it on demand; check it
   *before* proposing any "new" scope.
3. **Estimate Headroom** table — `Original Est | Projected | Headroom |
   Notes` per feature; `atlas-sync` keeps it live from `Delivery:` data.
   Negative headroom = slipping; triggers re-slicing, not silent overrun.
4. Fill **Sharp Frontier** (settled shape, each line traced to DR/spec) and
   **Fog of War** (each unknown an OQ/RG candidate — log them with
   `Call the Skill tool with "atlas-oq"` / `"atlas-research"`).
5. **Candidate systems** — name the system folders this slice promotes into
   existence (with target phase). Promotion itself goes through
   `Call the Skill tool with "atlas-system"`; pre-system research and
   directional DRs move with it (`git mv` + ID re-qualification).
6. Add the `MVP.md` link to `DASHBOARD.md` roll-up links inline; commit
   with `mvp:` prefix.

## Re-baselining (subsequent passes)

- On drift (headroom gone, scope creep, failed spike): re-cut the table —
   demote to `MVP-light`/`Later`, move rejects to out-of-scope, record the
   re-baseline as a DR (`Call the Skill tool with "atlas-decision"`).
- On feature completion, the `Delivery:`/`release:` truth lives in the
  `FEAT-NNN` specs; MVP.md summarizes — let `atlas-sync` reconcile, don't
  hand-edit statuses.
- Re-check Fog of War every pass: anything newly decidable leaves via DR/OQ.

## Rules

- Every `MVP`/`MVP-light` feature needs (eventually) a `FEAT-NNN-<slug>.md`
  spec via `Call the Skill tool with "atlas-design"` — but the table names
  the slice before specs exist.
- MVP is a *product* decision (CEO/user), not an agent decision — recommend
  cuts, never silently scope.
