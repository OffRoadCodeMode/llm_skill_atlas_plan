# Proposal: roadmap and releases (MVP, phase 1, phase 2 …)

- **Status:** implemented in Atlas 2.0.0 (see `skills/atlas-mvp/`, `shared/templates/mvp.md`)
- **Origin:** CIA planning, 2026-12-03. The user brain-dumped a 19-item
  "dream feature list" (the post-funding end state) and needed a structure to
  say which features land in the MVP, which in phase 1, phase 2, phase 3, and
  to produce a roadmap from that. Atlas had nowhere to put it: candidate
  features ended up in a table in `mission.md` and an MVP draft in
  `conception/research/`.

## Problem

- Atlas tracks **system phases** (research → requirements → architecture →
  design → build …) and **tasks**, but has no notion of **product releases**:
  which features ship together, in what order, and why.
- `SKILL.md`'s description says Atlas can "create a project roadmap", but
  there is no roadmap artifact, template or agent behind that claim.
- The dashboard's "Next Milestones" is hand-maintained free text with no link
  to features or systems.
- Ambitious projects need to keep the long-term vision visible (so it shapes
  architecture choices, e.g. adapter seams) while scoping the first release
  hard.

## Proposal

A project-level **roadmap**: an ordered set of **releases** (MVP, then
release 1, 2, 3 … or named), each a slice of features across systems, with
an entry criterion and a goal.

### Naming (avoid the clash)

"Phase" already means a **system lifecycle phase** in Atlas. Product slices
should be **releases** (or "stages"/"horizons"), even if the user says
"phase 1". The glossary entry should record the mapping.

### Artifacts (sketch)

- `project/roadmap.md` (created on demand, like the other registers):
  - **Releases table:** release | goal (one line, traced to the mission) |
    status (`planned | in-progress | shipped | dropped`) | target (optional) |
    exit criteria (what "done" means for the release).
  - **Feature backlog by release:** each feature → owning system (or
    `candidate:<name>` before systems exist) → release → rationale.
    Unassigned features sit in a **Later / Vision** bucket so the dream list is
    kept, not deleted.
  - **Roadmap diagram:** Mermaid (gantt or timeline / flowchart by release).
- A **DR at each cut** (what's in the MVP and why) — a release cut meets the
  DR bar (hard to reverse, real trade-off).
- Feature specs (software pack) gain a `release:` frontmatter field; system
  `INDEX.md` can list which releases it contributes to.
- Dashboard: replace or feed "Next Milestones" from the current release's
  exit criteria; add a "Current release" line.

### Agent behaviour (sketch)

- **Onboarding:** when the user lists far more than an MVP, capture all of it
  in the Later / Vision bucket and say the release cut comes after validation.
- **Release cut:** run as an interview round (one question per contested
  feature, recommended release for each), often after a devil's-advocate run
  (see [devils-advocate.md](devils-advocate.md)) and competitor review.
- **Inline roll-up:** when a feature moves release, update roadmap, feature
  spec frontmatter and dashboard in the same action; `audit` verifies.
- **Scope-check:** a feature with no release and no Vision slot is a signal.

## Open design questions

- Releases vs system phases: must every system in a release reach `build` /
  `deployed` before the release ships? How does the release's exit gate
  relate to system gates?
- Fixed names (MVP, R1, R2…) vs user-chosen names (alpha, beta, GA, "phase 1")?
- Software-pack only, or core (a van build has "stage 1: livable" too)? Leaning
  core, with pack-specific templates.
- Dates: optional target per release, or no dates at all ("order, not
  calendar")?
- Where the feature backlog lives once it grows: one file vs per-release files.
- Relationship with workstreams that span releases (e.g. fundraising).
- Version impact: new optional artifact + template + onboarding behaviour is
  likely a minor bump.
