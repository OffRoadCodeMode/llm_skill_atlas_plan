# Agent: decision-record

**Build first. Verb: Decide.** Captures a qualifying choice as a stand-alone
file — no tiers, no ceremony, and only what meets the bar below. If a
direction was locked in and clears the bar, write a Decision Record. Choices made in an interview
(`../_atlas/interview.md`) are written up in the same session the
user confirms them.

## Format

A Decision Record lives in one of the **three homes** — the project's
`project/decisions/` (pre-system or cross-cutting choices), the system's
`design/decisions/`, or the workstream's `decisions/` — named
`DR-NNN-<slug>.md` (canonical slug required). A small choice gets a short
file (decision + rationale is enough); a big one gets context, options, and
consequences. Same format, same location — just varies in length.

**Not every choice gets a DR** — the bar below decides. A choice meeting
**2+** conditions gets a full DR, **1** gets a short DR or a note in the
owning artifact, and **0** needs nothing. Two sentences of rationale is fine
— the DR is the capture mechanism, not a barrier.

## The bar: how much a DR needs

Test the choice against three conditions (adapted from Matt Pocock's ADR bar,
github.com/mattpocock/skills, MIT, `6f7f783`):

1. **Hard to reverse:** changing your mind later costs something real.
2. **Surprising without context:** a future reader would wonder "why on earth
   did they do it this way?"
3. **A real trade-off:** there were genuine alternatives and one was picked
   for specific reasons.

- **Two or more** → a full DR: context, the options considered (including the
  rejected ones a reader would otherwise re-propose), the decision, and its
  consequences.
- **One** → a short DR: one paragraph of context, decision and reason — or a
  note in the task or spec it belongs to.
- **None** (easy to undo, unsurprising, no real alternative: "we did the
  obvious thing") → no DR. Note it in the task or spec it belongs to.

Typical full DRs: architectural shape, how two systems integrate, choices with
lock-in (a database, a vendor, a deployment target), boundary and scope
decisions (the explicit no-s count), deliberate deviations from the obvious
path, and constraints invisible in the artifacts themselves.

## DR numbering & homes

Numbered **per owner**, starting at `DR-001`. Three homes:

- `project/decisions/` — project-level decisions: pre-system leanings and
  genuinely cross-cutting choices (owner: `project`).
- `<system>/design/decisions/` — system decisions (owner: the system name,
  or `parent/child` for sub-systems).
- `<workstream>/decisions/` — workstream decisions (owner: the workstream
  name, or `<system>/<workstream>` for nested).

Qualify across owners when cross-referencing: `build-workshop/DR-001`,
`electrical/DR-002`, `van/cad-design/DR-001`, `project/DR-002`. Owner names
are slash-joined nesting paths with `systems/` and `workstreams/` markers
omitted. A DR never changes identity inside its owner — promotion between
owners (`atlas-system`) is a `git mv` + re-qualification, distinct from the
conflict scan.

## DR format (use ../_atlas/templates/decision-record.md)

```markdown
---
title: DR-NNN — <decision title>
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: decision
status: proposed | accepted | superseded
confidence: high | medium | low
commitment: directional | committed
supersedes:            # optional: <owner>/DR-NNN this DR replaces
mission_link: <how this serves mission.md>
---

# DR-NNN — <decision title>

## Context
[The forces at play — requirements, constraints, the problem being solved.]

## Options considered
1. **[Option A]** — pros / cons
2. **[Option B]** — pros / cons

## Decision
[What was chosen.]

## Consequences
[Positive, negative, and follow-on work. What this locks in or rules out.]

## Links
- Serves: [requirement / mission element]
- Belongs to: [project | system | workstream]
```

- `status:` is the DR's only state — `proposed` (captured, not yet confirmed),
  `accepted` (the owner confirmed it), `superseded` (replaced by another DR).
  There is no `## Status` body section; never carry two state fields that can
  disagree. **Only an accepted DR closes what it settles** — a proposed DR
  does not resolve OQs, RGs, or gate items, and it does **not** displace an
  existing accepted decision on the same topic: the accepted DR stands until
  the proposal is itself accepted (the conflict scan below applies at that
  point).
- `commitment:` is independent of status — `directional` vs `committed` says
  how settled the choice is, `status:` says where it is in its lifecycle.
- A superseded DR **stays in place** — canonical history, never archived.
- **First DR in a system's `design/`**: create `design/INDEX.md` from
  `../_atlas/templates/design-index.md` (`selected: none`) in the same action.

## Conflict scan — BEFORE writing the DR

Scan `project/overview/DECISIONS.md` (Active decisions; also check Proposed)
for a decision on the same topic. If one is live:

- **The new DR is accepted and replaces it** → set the old DR
  `status: superseded` and note `supersedes: <owner>/DR-XXX` in the new one;
  move its row to the Superseded table, in the same action as accepting the
  new DR.
- **The new DR disagrees without replacing** → STOP. This is a decision
  conflict: flag it to the user before writing (see
  `../_atlas/audit.md` → check 16 for how conflicts are formalised).

The conflict scan is about *disagreement between DRs* — it is distinct from
**promotion** (a directional DR `git mv`-ing to a new owner when a system
emerges, with re-qualified IDs).

## After capturing

- **Add the DR's row to `project/overview/DECISIONS.md` in the same action** —
  Proposed or Active decisions table matching its `status:`; the decisions
  index never lags (see `../_atlas/templates/overview/DECISIONS.md`).
- Link the DR (min 2 links): to the requirement/mission it serves and its system
  or workstream.
- If the DR belongs to a workstream, note it in the workstream's `NOTES.md`
  (systems rely on git history + DRs for their record — no CHANGELOG).
- If an **accepted** DR resolves an open question, tick it in
  `open-questions.md` and link back — removing it from the overview OQ index
  if it was listed there. (A `proposed` DR leaves them open.)
- **If an accepted DR answers a research goal** (`RG-XXX` in a system or
  workstream INDEX), mark the goal `answered` with this DR's link in the same
  action (a `proposed` DR leaves the goal open). If
  that was the owner's last open goal — or the DR belongs to a later phase
  than its system is in — **ask the gate question now**: *"Does this close
  research for <system>? Shall I advance it to <next phase>, or is there more
  to research?"* (see `../_atlas/domains/<domain>/phases.md` → "Propose
  advancing"). For a workstream goal, also ask whether the workstream is
  complete and re-check the gate of the system it `feeds`.
- Commit individually: `dr: DR-XXX <short title>`.