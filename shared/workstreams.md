# Workstreams — processes you complete

A **workstream** is a process you work through and complete — not a thing you
build. It needs tasks, research, decisions, and notes, but it has no phase
gates and no physical artifacts. Workstreams are the companion to systems
(`../_atlas/system-lifecycle.md`): **systems are things you build;
workstreams are processes you complete.**

## When to create a workstream

Create one when a process needs structured tracking but doesn't involve
building a physical or software artifact with its own design lifecycle.
Signals:

- A chunk of work has decisions, research, and tasks.
- It's a process to *complete* (e.g. "secure financing", "get electrical
  certification", "choose an accountant").
- It doesn't need phase gates, a rich system INDEX, or AGENTS files.

**Not a workstream: a decision a system is built around.** If the outcome is a
choice that an existing (or about-to-exist) system will build on — which
tracker the tracker-integration system integrates, which database the backend
uses, which inverter the electrical system wires in — that research **is the
system's research phase**: a research goal (`RG-XXX`) in the system INDEX,
docs in `<system>/research/`, the DR in `<system>/design/decisions/`. Putting
it in a separate workstream hides the system's research from its own phase
gate and splits its decisions across two owners. Only when the process is a
substantial named bundle of its own (many tasks, notes, several decisions) does
it become a workstream — and then it is **nested** under that system.

The `orchestrator` **recommends**; the user **confirms**. Workstreams emerge
as needed — don't pre-create them "just in case".

## Where workstreams live

Workstreams can live at two levels:

- **Project-level** (`project/workstreams/<name>/`): processes not owned by any
  single system — they serve several systems, the whole project, or no system
  exists or is foreseen (e.g. "secure financing", "research vehicle options"
  before any vehicle system exists, "choose a PM tool for the team" when
  nothing will be built around it).
- **System-level / nested** (`project/systems/<system>/workstreams/<name>/`):
  processes owned by one system (e.g. "complete 3D CAD design" under the van
  system, "get electrical certification" under the electrical system).

**Placement test — ask in this order, at creation:**

1. *Does a system exist (or is one being scaffolded now) whose design depends
   on the outcome?* → it's that system's research: a goal in its INDEX, docs in
   its `research/`. Stop.
2. *Is it still big enough to be its own named process?* → **nested**
   workstream under that system, `feeds:` that system.
3. *Does it serve several systems, the whole project, or no system?* →
   project-level.

Same structure at both levels. Routine internal work (a few tasks, some
research) stays in the system's `TASKS.md` and `research/`.

The agent **recommends** the level — stating the test result, e.g. *"this
decides what tracker-integration integrates, so I'd make it tracker-integration's
research goal rather than a workstream"* — and the user **confirms**. If a system
is created later that a project-level workstream turns out to feed, **propose
moving it** under that system (`git mv`, re-qualify its IDs as
`<system>/<workstream>/DR-XXX`).

## Structure

```
<workstream>/
├── INDEX.md              # Lightweight index — purpose, tasks, research, decisions
├── TASKS.md              # Simple checklist (Open / In Progress / Done)
├── NOTES.md              # Running narrative — findings, summaries, state changes
├── decisions/            # DR-XXX.md files (same format as system DRs)
├── research/             # Research docs specific to this workstream
├── open-questions.md     # Optional — questions within this workstream's scope
└── risks.md              # Optional — risks within this workstream's scope
```

Optional files (`open-questions.md`, `risks.md`) reuse the existing templates
from `../_atlas/templates/system/open-questions.md` and `../_atlas/templates/system/risks.md` —
no separate workstream templates needed.

### What workstreams DON'T have

- **Light `INDEX.md`** — a workstream's INDEX is just a purpose line plus links
  (no system metadata: no `system_type`, `phase`, boundaries, or relationships).
- **No `AGENTS.md`** — workstreams inherit project-level rules.
- **No phase gates** — workstreams don't have phases. Tasks move from Open to
  Done; that's it.
- **No `CHANGELOG.md`** — no system has one either; the record lives in git
  history, DRs, and (for workstreams) `NOTES.md`.

## Decision Records

Workstreams get their own `decisions/` folder. DRs use the **same format** as
system DRs (`../_atlas/templates/decision-record.md`). Numbered **per workstream**,
starting at `DR-001`. Qualify across the project: `financing/DR-001`,
`base-vehicle/DR-002` (project-level); `van/cad-design/DR-001` (nested).

See `../_atlas/decision-record.md` for the DR format and capture rules.

## Lifecycle

```
created → active → complete
                      ↓
                 (may spawn a system)
```

1. **Created** — agent recommends, user confirms. Scaffold from
   `../_atlas/templates/workstream/`. Record its **goal** — the decision it exists to
   make (`RG-XXX`, e.g. "decide which tracker app to use") — and which system
   it `feeds`, if any (see `../_atlas/research.md` → "Research goals").
2. **Active** — tasks progress, research accumulates, decisions captured.
3. **Complete** — all tasks done, goal(s) answered by DRs, outcome documented
   in NOTES.md. Set frontmatter `status: complete`. **When the DR answering the
   last goal lands, propose completing the workstream — and if it feeds a
   system, re-check that system's gate in the same breath**: *"DR-003 answers
   this workstream's goal. Complete it? It feeds tracker-integration — does
   that close its research, shall I advance it to requirements?"*

Not all workstreams lead to systems. "Choose an accountant" completes with a DR
and that's it — the outcome is a decision, not an artifact to build.

## Workstream → System transitions

When one or more completed workstreams produce research that references
building something physical (or a software system), the agent should
**recommend** creating a system. The user confirms. Systems are **never
auto-created**.

### Many-to-one spawning

Multiple workstreams can feed into a single system. Example:

```
financing (complete) ─┐
van-research (complete) ─┼──→ base-vehicle (system)
build-workshop (complete) ─┘
```

When recommending a system, the agent should cite which completed workstreams
informed it and link their research. Record the provenance in the new system's
`INDEX.md` ("Origin / informed by" section). The new system's `research/`
folder can reference or migrate relevant docs from the workstreams.

### Not all workstreams lead to systems

Some workstreams complete with just a decision (e.g. "choose a PM tool for the
team" → DR-001: chose Notion, with nothing built around it). No system is
needed. The workstream is done. (If something *will* be built around the
choice — an integration, a sync — the choice belongs to that system's
research; see "Not a workstream" above.)

## Relationship to overview/

Workstreams participate in the same overview roll-ups as systems:

- **Open questions** — workstream OQs are linked to
  `project/overview/open-questions.md` (the cross-system index), same as system
  OQs. Blocking or significant workstream questions appear in the overview
  index (added in the same action). See `../_atlas/conventions.md` →
  "Open Questions".
- **Risks** — workstream risks are linked to `project/overview/risks.md`, same
  as system risks. High-severity or blocking workstream risks appear in the
  overview index. See `../_atlas/conventions.md` → "Risks".
- **Tasks** — a workstream's `TASKS.md` (and every change to it) is mirrored
  into `project/overview/TASKS.md` in the same action. See
  `../_atlas/conventions.md` → "Tasks".
- **Decisions** — every DR captured in a workstream's `decisions/` folder gets
  a row in `project/overview/DECISIONS.md` at capture time. See
  `../_atlas/conventions.md` → "Decisions".
- **Provenance** — when a completed workstream feeds into a new system, record
  the link in that system's `INDEX.md` ("Origin / informed by" section), not
  on the system map. See "Workstream → System transitions" below.

## Research

Research is a folder that can live in three places: a workstream's
`research/`, a system's `research/`, or `project/conception/research/`
(pre-system / whole-project exploration). See `../_atlas/research.md`
for the full guide. Audit (check 17) flags misplaced research docs.

## Workstreams vs systems — quick reference

| | Systems | Workstreams |
|---|---|---|
| **Nature** | Things you build | Processes you complete |
| **Phase gates** | Yes | No |
| **INDEX.md** | Rich (identity + metadata + contents) | Light (purpose + links) |
| **AGENTS.md** | Only if custom conventions | No |
| **NOTES.md** | No | Yes |
| **DRs** | `design/decisions/` | `decisions/` |
| **Research** | `research/` | `research/` |
| **Tasks** | `TASKS.md` (phase-aligned) | `TASKS.md` (simple checklist) |
| **Lifecycle** | phases: research → design → build → ... | created → active → complete |
| **May spawn** | Sub-systems | Systems (optional) |
