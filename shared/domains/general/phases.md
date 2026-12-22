# General domain pack — phases & exit criteria

Fallback pack for non-software projects (business launch, research paper, van
conversion, event, personal build). Each **system** tracks its own phase in its
`INDEX.md` frontmatter (`phase:`); the `DASHBOARD.md` shows the aggregate.

| Phase | Description | Exit criteria (the gate) |
|-------|-------------|--------------------------|
| **plan** | Defining the project, its mission and scope | Mission written, initial systems identified, `DASHBOARD.md` created |
| **research** | Investigating options, approaches, constraints | Every research goal (`RG-XXX`, system INDEX → "Research goals") answered by a DR or dropped with a reason; supporting research docs reviewed; open questions logged |
| **design** | Designing the solution | Design docs created, DRs for key decisions, diagrams where useful; the agreed scope for the next phase recorded as a `design/<version>/` baseline where the project uses releases (concept material never counts — `../../design-baselines.md`) |
| **execute** | Building / doing the work | Work in progress, tasks tracked, progress visible on dashboard |
| **review** | Testing, validating, refining | Validation complete, issues logged, ready for completion |

## Phases are not strictly linear

Real projects — especially physical builds — rarely follow a clean
plan -> research -> design -> execute -> review sequence. Expect iteration:

- **Build discoveries send you back to research.** You start building and find
  an unexpected constraint (e.g. a structural member where you planned to run
  wiring). That triggers a research spike, then a design revision, then back to
  building. This is normal, not a process failure.
- **Phases overlap.** You may be executing the electrical system while still
  researching the plumbing system. Each system tracks its own phase
  independently — the dashboard shows the aggregate.
- **Research never fully stops.** Even in execute/review, ad-hoc research
  happens (sourcing a replacement part, checking a spec, comparing a late
  alternative). Log it in the relevant system's `research/` folder.

The gate still matters — a system shouldn't advance to `execute` until its
`design` is substantively complete — but don't treat phase transitions as
one-way doors. If new information invalidates a design, move the system back to
`research` or `design` and note the regression in the session's daily log.

## Gates need evidence

A system advances only when every exit criterion is satisfied by a **named
artifact**. `audit` verifies the gate; the advance must still align with
`mission.md`. Unmet criteria or unresolved blocking open questions hold the gate.

## Propose advancing — don't wait to be asked

Gates are checked **proactively**: propose the advance the moment a gate looks
met (the user confirms). Check the affected system's gate when a DR answers a
research goal, when a workstream that feeds it completes, when an artifact
belonging to a later phase lands (phase lag), and at session resume/end (the
dashboard's `Gate` column). Ask with the evidence: *"RG-002 is answered by
DR-004 — advance the van system to design, or is there more research to do?"*
If the user wants to skip a phase, name the skipped gates first.
