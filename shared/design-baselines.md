# Design baselines — separating agreed design from concept work

The single reference for how a system's `design/` folder separates **what has
been agreed for a release** from **material that is still being explored**.
Templates: `../_atlas/templates/design-index.md`,
`../_atlas/templates/design-baseline.md`,
`../_atlas/templates/design-discussion.md`.

A reader opening `design/` must be able to answer two questions without reading
every document: *What have we agreed to build for this version?* and *Where can
I explore alternatives without changing that agreement?*

## Layout

```text
<system>/design/
├── INDEX.md                 # Design index — required when design/ exists, even for DRs only
├── decisions/               # DR-NNN-<slug>.md — the system's DR home, canonical across versions
├── concept/                 # Working ideas — NOT instructions to build
│   ├── discussions/         # YYYY-MM-DD-topic.md — dated history of the thinking
│   ├── diagrams/            # Journeys, competing options, experiments
│   ├── contracts/           # Draft interface contracts
│   └── *.md                 # Alternatives, worked examples, explorations
├── MVP/                     # An agreed baseline, when one exists (name = release ID)
│   ├── INDEX.md             # Approved scope, sources, gaps
│   ├── diagrams/            # Only the approved diagrams
│   └── contracts/           # Only the approved contracts
└── V1/                      # Next agreed baseline, if distinct — same shape
```

Rules of the layout:

- `design/INDEX.md` exists **whenever `design/` does** — including when the
  folder holds only `decisions/`. The first DR captured for a system creates
  it if missing (`../_atlas/decision-record.md`).
- `design/decisions/` is the one home for this system's DRs, **canonical
  across versions**, directional and committed alike. A DR is never copied,
  renumbered, or relocated inside its owner to suit a version — baselines
  *link* the DRs they rely on.
- `design/concept/` holds working material: loose working docs, `diagrams/`,
  `contracts/`, and `discussions/YYYY-MM-DD-topic.md`. **No other flat design
  content** lives in `design/` — a file directly under `design/` that isn't
  `INDEX.md` or a baseline folder is drift.
- `design/<version>/` holds **only** what was explicitly approved for that
  release: its `INDEX.md` plus approved content, `diagrams/`, `contracts/`.
  Create the folder only when approval actually happens.
- `<system>/INDEX.md` carries a **Design** section: the selected version with
  a link, or the words **No agreed design yet**; plus a **Design discussions**
  list whose links are marked `verbatim` or `synthesis`.

## The design index

`<system>/design/INDEX.md` (template `../_atlas/templates/design-index.md`):

```markdown
---
type: design-index
selected: none            # or the exact sibling baseline folder ID, e.g. MVP
---
```

- `selected:` is `none` or the exact name of a sibling `design/<version>/`
  folder — never a path, never "latest".
- The index lists **approved baselines** separately from **target/concepts**
  and **gaps**, and links the system `INDEX.md` and applicable records (DRs,
  feature specs, sessions that produced agreement).
- Anything resume or search surfaces from `concept/` must be labelled as
  context, not agreement.

## A design baseline

`design/<version>/INDEX.md` (template `../_atlas/templates/design-baseline.md`):

```markdown
---
type: design-baseline
version: MVP
approval: partial              # partial | approved
approved_by: design-owner
approved_on: YYYY-MM-DD
---

## Approved scope
- [exact accepted artifact](...) — what part of it is in scope / boundaries

## Sources
- [source concept](../concept/alternative-a.md) and applicable owner-qualified DR links

## Gaps
- [remaining gaps — write "none" explicitly if complete]
```

## How a design becomes agreed

1. Alternatives, worked examples, exploratory diagrams, and draft contracts
   start in `concept/` — even when aimed at a release. A concept may cite an
   existing commitment; it does not acquire its authority.
2. The **design owner — a real human — confirms** the exact scope and target
   version. Approval records the confirming role, the date, the approved
   scope, the version, and provenance (source concepts + applicable DRs),
   linked **both ways** (baseline ↔ sources). `approval: partial` covers only
   the named scope; `approval: approved` covers the version's stated scope.
   Source concepts **stay in `concept/`** — the baseline links the accepted
   extract/artifact rather than moving the source away.
3. **Nothing else counts as design approval** — not the folder name, not a
   phase, not a DR, not `status: fresh`, not inclusion in `project/MVP.md`,
   not a merge, a passed spike, or a shipped feature.
4. **Partial approval stays partial.** `partial` names exactly what is
   approved; everything else remains concept material listed under Gaps or as
   open questions.
5. **Inheritance is explicit.** An item carried unchanged from an earlier
   version is listed under Approved scope with a direct link (pin the revision
   or name the successor if it will change — no implicit "latest").
6. **Changes go back through `concept/`** — explore without silently editing
   an agreed baseline. Amend a version only on explicit re-approval, or record
   a successor version linking to what it replaces. Earlier versions stay
   readable; approval of a successor does not delete history.

## Versions and releases

- Baseline names are **project-defined release IDs** (`MVP`, `V1`, …). `MVP`
  and `V1` are distinct baselines unless the project explicitly maps them in
  `project/MVP.md`. `MVP-light`, `Later`, and `Out` are feature-table slices —
  they are never baselines.
- `FEAT-NNN` specs keep `release:` and `Delivery:` independent of baseline
  approval; a spec links its baseline explicitly (frontmatter `baseline:`)
  when one is agreed and it implements that scope.
- A baseline is a *design* agreement, not proof of delivery — a version is not
  evidence that anything shipped.

## Gates, handoff, resume

- **Implementation/execute gates and handoff readiness** name the exact
  baseline version and approved scope they rely on. Concept material — however
  polished — never counts as an approved design for a gate, and gates never
  auto-advance on it.
- **Concept-only work is fine.** A system may research and explore indefinitely
  with `selected: none`; that is an honest state, not drift.
- **Resume and search** must name the selected baseline (or state *no agreed
  design yet*) before citing design material, and label concept/discussion
  material as context — never fall back to the newest draft.

## Design discussions

`concept/discussions/YYYY-MM-DD-topic.md` records a dated account of thinking —
not a requirement, agreed design, decision, or gate evidence.

- **Two kinds.** A *verbatim* capture keeps the text exactly as produced: no
  frontmatter, no mandatory links, no edits when thinking changes — dates and
  status live in the filename and the index entry. A *synthesis* (template
  `../_atlas/templates/design-discussion.md`) is a written-up account carrying
  the examples, options considered, uncertainty, and open questions.
- **The index carries the metadata.** `<system>/INDEX.md` → *Design
  discussions* lists each discussion with a `verbatim`/`synthesis` marker and
  its outcome; backlinks to what it influenced live there and in the daily
  session log, not retro-fitted into a verbatim file.
- **Check the audience before publishing.** Discussion content is written for
  the repository's readers — use roles rather than personal names for pilot
  contributors. **Never edit a verbatim capture to redact it** — that breaks
  its integrity as a record. If content shouldn't be published, withhold the
  file, or write up a labelled *synthesis* instead.
- **A discussion never promotes itself.** A real choice is captured separately
  as a DR; settled design moves into a baseline through the approval flow
  above; significant unanswered questions go to the OQ register. History is
  immutable — later discussions and outcomes link forward via the index.
- Create a dedicated discussion only for **enduring reasoning** (alternatives
  weighed, worked examples, unresolved tension). A routine exchange belongs in
  the daily log.
