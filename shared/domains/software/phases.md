# Software domain pack — phases & exit criteria

Phases for software projects. Each **system** tracks its own phase in its
`INDEX.md` frontmatter (`phase:`); the `DASHBOARD.md` shows the aggregate.
Systems can be in different phases simultaneously. There is no single
project-level phase.

| Phase | Description | Exit criteria (the gate) |
|-------|-------------|--------------------------|
| **onboarding** | Gathering project context, defining mission | Mission written, initial systems identified, `DASHBOARD.md` created |
| **research** | Investigating approaches, competitors, technology | Every research goal (`RG-XXX`, system INDEX → "Research goals") answered by a DR or dropped with a reason; supporting research docs/spikes reviewed; open questions logged |
| **requirements** | Defining what the system must do | Functional + non-functional requirements written, each has an ID (REQ-XXX), reviewed against mission |
| **architecture** | Designing system structure | Architecture diagrams created, DRs for key decisions, component decomposition done, data flow mapped |
| **design** | Detailed design | **Agreed design baseline** for the targeted release — `design/<version>/` naming the exact scope: `approval: approved` for the version's scope, or `approval: partial` **only** when the targeted release scope is exactly the specifically approved scope (all other exit criteria — including the baseline's own blocking Gaps — still apply; concept material never counts; see `../../design-baselines.md`) — plus API contracts defined, data models designed, wireframes for user-facing parts, spike prototypes for risky components — concluded `spikes/<name>/spec.md` + `results.md` per spike (see `spikes.md`) |
| **implementation** | Building the system | Code repo created, plan↔code links established, CI/CD running, iterative delivery |
| **deployed** | In production | System deployed, monitoring in place, runbook written |

## Gates need evidence

A system advances only when **every exit criterion is satisfied by a named
artifact**. `audit` checks each criterion against real files and reports met /
missing / stale; the advance must still align with `mission.md`. A gate
with unmet criteria or unresolved **blocking** open questions does not pass.

## Propose advancing — don't wait to be asked

Gates are checked **proactively**, like decisions are captured: the agent
proposes the advance the moment a gate looks met; the user confirms. Check the
gate of the affected system when:

- a DR answers a research goal (especially the last open one);
- a spike concludes or a workstream completes that feeds the system;
- a DR or artifact belonging to a **later** phase lands (e.g. a design-level DR
  while the system is in `research`) — phase lag is a signal the gate may have
  been passed without anyone noticing;
- a session resumes or ends (the dashboard's `Gate` column is the quick view).

Phrase it as a question with the evidence: *"RG-001 is answered by DR-003 and
the spikes are concluded — advance tracker-integration to requirements, or is
there more research to do?"* Never skip a phase silently; if the user wants to
jump (e.g. research → design), name the skipped gates and their missing
evidence first.

## Phases vs folders

`architecture` (system structure, component decomposition, key DRs) and `design`
(API contracts, data models, wireframes) are distinct **phases**, but both produce
artifacts that live in the `design/` folder (`design/decisions/`, plus working
material in `design/concept/`). The phase is the *stage of work*; the folder is
*where artifacts land*. They don't map 1:1 — a system in the `design`
phase still has its `architecture` DRs sitting in `design/decisions/`.
Phase position also says nothing about approval: only an explicit
`design/<version>/` baseline counts as agreed design — see
`../../design-baselines.md`.

## Template override

The software pack **overrides** the generic system template to add a `features/`
subfolder (for `feature-spec.md` documents) alongside `research/` and `design/`.

## Pre-implementation gate — standards & patterns required

Before a system enters `implementation`, verify **and warn loudly if missing**:

1. **Per-system coding standards** — `project/standards/coding-standards.md`
   and/or `systems/<sys>/standards.md` must exist and name machine-checkable
   rules.
2. **Cross-system architectural & communication patterns** — documented in
   `contracts.md` artifacts (`<sys>/design/concept/contracts/<name>.md` while
   working; `<sys>/design/<version>/contracts/` once approved in a baseline),
   `system-map.md` relationship edges, and the DRs that chose them
   (sync vs. async, domain boundaries, data ownership, idempotency,
   auth/isolation). See `contracts.md`.

Entering `implementation` without either is a deliberate-risk decision: warn
the user, propose writing them first (or a `directional` DR deferring them
explicitly). `atlas-system`, `atlas-design`, `atlas-handoff`, and
`atlas-check.py` all enforce this warning.
