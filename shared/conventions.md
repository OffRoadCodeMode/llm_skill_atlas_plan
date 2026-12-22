# Conventions (Atlas 3.0)

How Atlas structures files. Read this before generating or editing project
content. All paths below are inside the project's planning repo (the working
directory — never inside the skill install).

## Directory layout

```
my-project-plan/
├── AGENTS.md                  # Root navigation pointer + house rules + `atlas: 3.0.0` stamp
├── project/
│   ├── DASHBOARD.md           # Scoreboard: phase per system, workstreams, next milestones
│   ├── mission.md             # Mission, vision, value prop, principles, constraints
│   ├── MVP.md                 # The MVP/release slice: cut, exit criteria, feature table, headroom
│   ├── baseline.md            # Brownfield only: existing-state snapshot (written before mission.md)
│   ├── decisions/             # Project-level DRs: DR-NNN-<slug>.md
│   ├── research/              # Pre-system / whole-project research (migrates into systems)
│   ├── standards/             # Created on demand (coding-standards.md, …)
│   ├── handoffs/              # Dated pointer-only handoff notes (YYYY-MM-DD-<slug>.md)
│   ├── systems/               # Emerge over time; hierarchical sub-systems allowed
│   │   └── <system>/
│   │       ├── INDEX.md       # Identity + contents (frontmatter drives dashboard)
│   │       ├── research/  features/  spikes/
│   │       ├── design/
│   │       │   ├── INDEX.md       # Design index: selected baseline or none
│   │       │   ├── decisions/     # DR-NNN-<slug>.md, canonical across versions
│   │       │   ├── concept/       # Working docs, diagrams/, contracts/, discussions/
│   │       │   └── <version>/     # Approved baseline only (MVP/, V1/, …)
│   │       ├── TASKS.md       # Planning tasks only (see ownership rule below)
│   │       ├── standards.md   # Optional per-system tightening of project standards
│   │       ├── workstreams/   # Nested workstreams owned by this system
│   │       └── systems/       # Sub-systems (same structure, `parent:` set)
│   ├── workstreams/           # Processes to complete (no phase gates)
│   │   └── <workstream>/{INDEX.md,TASKS.md,NOTES.md,decisions/,research/}
│   └── overview/              # Roll-ups — mirrors, maintained inline
│       ├── TASKS.md  DECISIONS.md          # exist from day one
│       └── open-questions.md  risks.md  costs.md  glossary.md
│           system-map.md  out-of-scope.md  # created on demand
└── sessions/
    ├── CURRENT_STATE.md       # ≤60-line snapshot (hard cap; not a changelog)
    ├── conflicts/             # Auto-generated CONFLICT-XXX.md reports
    ├── atlas-feedback.md      # Optional: Atlas friction log (host-driven)
    └── week-XX/YYYY-MM-DD.md  # Daily logs, compacted weekly
```

## Overview roll-ups — maintained inline (core rule)

Roll-up files in `project/overview/` are **mirrors, not documents**: a roll-up
is updated **in the same action** as its source change — tick a task, log a
risk, capture a DR, change a phase; update the local file *and* the roll-up
before moving on. Deferred roll-up maintenance is where drift is born. The same
rule applies to `INDEX.md` Contents sections and `DASHBOARD.md` rows. Only
`overview/TASKS.md` and `overview/DECISIONS.md` exist from day one; the rest
are created on demand. `atlas-audit` verifies mirrors against sources.

## Atlas vs. Dev-Tracker ownership (hard boundary)

- Atlas `TASKS.md` holds **pre-build planning tasks only**: research, spikes,
  DRs, scoping, standards, contracts.
- Implementation features live as `FEAT-NNN-<slug>.md` specs in
  `<system>/features/`, carrying intent, acceptance criteria, and a mechanical
  `Delivery:` status line.
- Coding tasks live **only** in the downstream dev tracker (e.g.
  PackHound/Multica, Linear, Jira) — **never duplicated into Atlas `TASKS.md`**.
  The spec's `Delivery:` line is the single mechanical write-back from the dev
  tracker.

## Accuracy rules (code is the truth)

1. Code is the truth for *current* behaviour; docs, DRs, and baselines are
   claims until verified against code.
2. Documented invariants name their enforcing module/function, not just an
   aspiration.
3. State diagrams use literal code/schema status values and name each
   transition's writer.
4. Separate *today* (current reality) from *intent* (planned changes).

## Decision Records

- Canonical filename: **`DR-NNN-<slug>.md`** (slug required).
- Three homes: project level (`project/decisions/`), system level
  (`<sys>/design/decisions/`), workstream level (`<ws>/decisions/`). Numbered
  per owner; qualify cross-references (`sys/DR-003`, `ws/DR-001`,
  `parent/child/DR-001`). The DECISIONS.md **Owner** column is `project` or
  the slash-joined nesting path without `systems/`/`workstreams/` markers
  (`van/electrical`, `van/cad-design`).
- Frontmatter carries `status: proposed | accepted | superseded` — the only
  place a DR's state lives. Only an **accepted** DR closes what it settles
  (OQ, RG, gate item); a superseded DR stays in place as history, never
  archived away.
- Frontmatter carries `commitment: directional | committed` — independent of
  status. `directional` for pre-system leanings that promote into a system
  later, `committed` for settled decisions. Optional `supersedes:` points at
  the DR being replaced.
- Before writing a DR, scan `overview/DECISIONS.md` for same-topic decisions
  and `overview/out-of-scope.md` for rejected concepts. After capture: add the
  DECISIONS row (Proposed / Active / Superseded tables), close answered OQs,
  mark answered RGs — all inline.

## Design — concept vs agreed (baselines)

A system's `design/` folder separates exploration from agreement — the
contract lives in `design-baselines.md`:

- `design/INDEX.md` (`type: design-index`, `selected:`) names the agreed
  baseline — an exact sibling `design/<version>/` folder — or `none`
  (**no agreed design yet**). Required whenever `design/` exists.
- `design/concept/` holds working material: loose docs, `diagrams/`,
  `contracts/`, and `discussions/YYYY-MM-DD-topic.md` (verbatim captures
  unchanged; syntheses via `templates/design-discussion.md`). No other flat
  design content.
- `design/<version>/` (`type: design-baseline`) holds **only** explicitly
  approved content for that release — human approver, date, scope, and
  provenance recorded; `approval: partial | approved`.
- Concept material is never approval and never counts for a gate or handoff;
  resume/search names the selected baseline or says *no agreed design yet*.
- Project release IDs (`MVP`, `V1`) are distinct baselines unless
  `project/MVP.md` maps them; `MVP-light`/`Later`/`Out` are slices, not
  baselines. `FEAT-NNN` `release:`/`Delivery:` stay independent of approval.

## CURRENT_STATE.md — hard 60-line cap

`sessions/CURRENT_STATE.md` is a **snapshot, not a changelog**: where the
project is, what's next, what's blocked — never a narrative of what happened.
Hard cap **60 lines** (audit warns >60, errors >80). Detail lives in
`sessions/week-XX/YYYY-MM-DD.md` daily logs, compacted weekly.

## Glossary

`project/overview/glossary.md` (`templates/glossary.md`) is the project's one
shared language: each term, what it **is** in a sentence, the synonyms to
avoid. Created with the first settled term; updated in the same action as the
conversation that settles one. No implementation detail — behaviour lives in
specs, choices in DRs.

## Standards

`project/standards/` holds the standards the work must meet, versioned with
the plan. Created on demand. Systems may **tighten** a project standard in
`systems/<sys>/standards.md` — never relax it. A standard names which rules a
machine checks (and with what); the rest are checked by review. Software
systems may not enter `implementation` without coding standards and
documented cross-system patterns (see `domains/software/phases.md`).

## AGENTS.md

The **root** always gets one (navigation pointer + house rules + the
`atlas: 3.0.0` stamp — `templates/agents-root.md`). A **system** gets one
only when its conventions genuinely differ from house rules. Keep it <30
lines; subfolders inherit the nearest parent's.

## Workstreams & research placement

Workstreams are **processes you complete** — light INDEX, TASKS checklist,
NOTES narrative, own `decisions/` and `research/`; no phase gates, no AGENTS.
Project-level (`project/workstreams/`) or nested in a system
(`<sys>/workstreams/`, `system:` in INDEX frontmatter). Research lives in
three homes — `project/research/` (pre-system), `<ws>/research/`,
`<sys>/research/` — and **the owner of the research goal is the home**; docs
migrate into systems as they emerge. Never a proto-system or a fog
placeholder (park those in `MVP.md` Fog of War).

## Cross-linking & naming

- Standard relative markdown links — `[title](../other/DR-003.md)` — never
  `[[wikilinks]]`. Every artifact links to at least 2 others (no orphans).
  **Exception:** verbatim design-discussion captures carry no mandatory
  outbound links — the index entry carries their metadata and backlinks.
- **Artifact-by-name citation:** refer to artifacts by their canonical
  name/ID and owner (`feed-collector/DR-003`, `OQ-012`), with a link; in chat
  always carry type + owner + phase context — never a bare ID.
- IDs: `DR-NNN`, `REQ-NNN`, `OQ-NNN`, `TASK-NNN`, `R-NNN`, `RG-NNN`,
  `FEAT-NNN`, `CONFLICT-NNN` — numbered per register/owner.
- Frontmatter: `type`, `status`, `confidence`, `mission_link` on claim-carrying
  artifacts; `type: system`, `system_type`, `parent`, `status`, `phase`,
  `repo:` on system INDEX.md; `type: workstream`, `status` on workstream
  INDEX.md. `updated:` is best-effort; git is the freshness source of truth.
- Superseded artifacts move to `_archive/`, keep links, mark
  `status: superseded`. **Exceptions:** superseded DRs stay in their
  `decisions/` folder (canonical history, `status: superseded`), and earlier
  design baselines stay in `design/<version>/` — both remain readable where
  they live.

## INDEX.md

System and workstream folders get `INDEX.md`; a system's `design/` folder
gets a `design/INDEX.md` (the design index — see above), and each approved
baseline gets a `design/<version>/INDEX.md` (`type: design-baseline`).
Container folders (`project/`, `systems/`, `workstreams/`, `overview/`,
`sessions/`, root) get none — the folder is its own index. Other sub-parts
get none.

## Version stamp

Projects stamp `atlas: 3.0.0` (from `shared/VERSION`) into the root `AGENTS.md`
and the `DASHBOARD.md` header. The stamp records the last version
**successfully applied** — set at onboarding or when an upgrade completes
(`changelog.md` → Upgrade protocol), never just because skills were
re-installed; `atlas-audit` notes when the installed Atlas has moved on.

## Write for the next reader

Could someone outside the conversation understand what we did, why, what we
learned and what remains undecided? Keep rationale, uncertainty, limitations
and clarifying examples or diagrams in the owning artifact, proportional to
the choice. Keep raw spike evidence with code. Chat and handoff link rather
than replace it. Log significant turns as they happen; at closeout and before
handoff reconcile the log against owning artifacts and surface gaps.
Read-only checks (audit) report gaps — they never move content.

## Git conventions

Commit prefixes: `docs:`, `dr:`, `system:`, `workstream:`, `mvp:`, `atlas:`.

## Portability

Plain markdown + YAML frontmatter + Mermaid fenced blocks. Renders in Obsidian,
GitHub, and any editor; zero lock-in.
