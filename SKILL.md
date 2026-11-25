---
name: atlas
description: Project planning framework. Onboards any project (software,
  business, research, personal builds) into a mission-anchored planning wiki
  with systems, phases, decisions, and session continuity. Use when the user
  asks to plan a project, create a project roadmap, organize project research,
  track decisions or ADRs, manage phases or workstreams, plan a build, spike
  an idea, or pick up a project after a break. Do not use for one-off drafts
  or general Q&A.
version: 1.7.0
tags: [planning, project-management, wiki, framework]
---

# Atlas: Planning Framework

Atlas is a reusable, domain-agnostic planning framework. It turns a plain folder
into a **goal-directed planning wiki**: mission-anchored, organised by
`system x phase` and `workstream x task`, and maintained by agents. It is
*forward-looking*: it drives what must be done, not just what is known.

**Systems** are things you build (with phases, design, artifacts). **Workstreams**
are processes you complete (with tasks, research, decisions, notes — no phase
gates). Workstreams can be project-level or nested inside a system. Research
lives in a workstream, a system, or `conception/research/`. See
`references/workstreams.md`.

This file is the **router**. It tells you (the agent) what to read and when. Load
bundled files on demand; do not read everything up front.

## Host environments (identify yours first)

Atlas runs under any LLM agent with file access. At the start of a session,
identify your host and load the matching host file — it maps Atlas's generic
capabilities (loading skill files, memory pointer, scheduled audits, delegation,
session search, companion skills) to your host's concrete tools:

| Host | Read |
|------|------|
| Claude Code | `references/hosts/claude-code.md` |
| Cursor | `references/hosts/cursor.md` |
| Codex CLI | `references/hosts/codex-cli.md` |
| Gemini CLI | `references/hosts/gemini-cli.md` |
| OpenClaw | `references/hosts/openclaw.md` |
| Hermes | `references/hosts/hermes.md` |
| Devin CLI / Windsurf | `references/hosts/devin.md` |
| Anything else / unsure | `references/hosts/generic.md` |

Throughout the skill, "see your host file" means the file you loaded above.

Load reference files on demand — paths like `references/conventions.md` are
relative to this skill's install directory. Never read all references upfront;
load only what the router table below says to load for the current task, and
only when that task is active. Templates work the same way
(`templates/mission.md`).

---

## Activation prompt (run this first, every session)

```
You are operating under the Atlas planning framework (installed skill).
Read these skill files in order before doing anything else:
  1. SKILL.md                        (this file: what Atlas is + router)
  2. references/hosts/<host>.md      (your environment's tool mappings;
                                      see the host table above)
  3. references/conventions.md       (how files are structured)
  4. references/onboarding.md        (how to onboard this project)
Then check the working directory for an existing project/ folder:
  - If NO  -> begin onboarding: generate the project structure here.
  - If YES -> read project/DASHBOARD.md, sessions/CURRENT_STATE.md,
             and project/mission.md to resume where we left off.
Do not create system folders until onboarding says to.
```

**Working directory vs skill directory.** You *read* instructions, templates, and
agent specs from this installed skill's directory (wherever the host installed
it — see your host file). You *write* generated project content into the user's
**working directory** (their planning repo). Never write project content into
the skill folder.

---

## Operation vocabulary (planning verbs, not wiki verbs)

Speak and act in these verbs, whatever the interface:

- **Onboard**: establish `mission.md` and the initial systems. See `references/onboarding.md`
- **Advance**: move a system through a phase gate, with evidence — **propose it the moment a gate looks met; don't wait to be asked** (a DR answers the last research goal, a feeding workstream/spike concludes, a later-phase artifact lands, resume/end of session). See `references/domains/<domain>/phases.md` → "Propose advancing"
- **Decide**: capture a Decision Record when a choice is made — **immediately**, not later. Every decision is a DR file in the system's `design/decisions/` folder or the workstream's `decisions/` folder. See `references/agents/decision-record.md`
- **Diagram**: create a visual diagram when the conversation involves spatial layouts, physical dimensions, system relationships, or structural planning — don't wait to be asked. See `references/agents/diagram.md`
- **Plan**: break work into tasks / milestones for a system or workstream. See `templates/system/TASKS.md` or `templates/workstream/TASKS.md`
- **Audit**: integrity + gate + mission-alignment check. See `references/agents/audit.md`
- **Resume**: cold-start orientation at the top of a session. See `references/session-continuity.md`
- **Workstream**: create, advance, or complete a workstream — a process you complete (not a thing you build). See `references/workstreams.md`

Research/ingest lives *inside* Onboard and the research phase: a means to unblock
requirements -> design -> build, never the product. **Every research stream has
a goal — the decision it lets us make** ("we are researching to decide …",
`RG-XXX`); a DR answers it, and the last answered goal triggers the Advance
question. See `references/agents/research.md` → "Research goals".

---

## Router: read the right file for the task

| The user wants to... | Read |
|----------------------|------|
| Use host-specific tools (memory, cron, delegation, session search) | `references/hosts/<host>.md` (loaded at session start) |
| Start a new project / no `project/` exists | `references/onboarding.md` |
| Resume after any gap | `references/session-continuity.md`, then `project/DASHBOARD.md`, `sessions/CURRENT_STATE.md`, `project/mission.md` |
| Understand file/naming/link/git rules + the inline roll-up rule | `references/conventions.md` |
| Create, evolve, split, or retire a system (or sub-system) | `references/system-lifecycle.md` |
| Create, advance, or complete a workstream | `references/workstreams.md` |
| See all work across the project (the global task roll-up) | `project/overview/TASKS.md` (mirror it on every local task change — same action) |
| Browse all decisions / scan for same-topic DRs before deciding | `project/overview/DECISIONS.md` (add a row at every DR capture) |
| Track how systems relate (APIs, streams, power, adjacency) | `references/system-lifecycle.md` (section "Relating systems"); `project/overview/system-map.md` |
| Know the phases + exit gates for this project; check whether a gate is met (at resume, end of session, after a DR / spike / workstream closes) | `references/domains/<active-domain>/phases.md` |
| Start research / set what it must decide | `references/agents/research.md` (section "Research goals") |
| Log what happened this session | `references/agents/session-log.md` |
| Interview the user before a plan change (onboarding, new system or feature, plan revision, re-opened decision) | `references/agents/interview.md` |
| Capture a significant decision (and how much it needs: the DR bar) | `references/agents/decision-record.md` (+ row in `overview/DECISIONS.md`) |
| Define or sharpen a project term | `references/agents/interview.md` → "Sharpen the language as you go"; `templates/glossary.md` |
| Write the project's working standards (software: coding standards) | `references/conventions.md` → "Standards"; `references/domains/software/templates/coding-standards.md` |
| Create a diagram (layout, schematic, plan, system map) | `references/agents/diagram.md` |
| Run / conclude a technical spike (de-risk a component) | `references/domains/<active-domain>/spikes.md` (software pack) |
| Decide where the plan and each system's code live; suggest a new repo | `references/domains/software/repos.md` (software pack) |
| Check integrity / advance a phase / reconcile drift | `references/agents/audit.md` |
| Maintain indexes, suggest new systems, delegate | `references/agents/orchestrator.md` |
| Modify Atlas itself | `references/governance.md` |

Domain-specific agents/templates live under `references/domains/<domain>/`. The
active domain is chosen during onboarding and recorded in `project/DASHBOARD.md`
(and root `AGENTS.md`). If unset or no match, use `general/`.

---

## Core principles (do not violate)

1. **Everything traces to `mission.md`.** If an artifact can't say why it serves
   the mission, flag it (scope-check).
2. **Systems emerge, they're not declared upfront.** Gather context, then
   *recommend* systems; the user confirms. Systems can be hierarchical — a
   system may contain sub-systems, each with its own phase and artifacts. See
   `references/system-lifecycle.md` → "Hierarchical systems".
   **Workstreams emerge similarly** — recommend them when a process needs
   tracking but doesn't involve building an artifact. See
   `references/workstreams.md`.
3. **Gates need evidence.** A system advances a phase only when every exit
   criterion is satisfied by a named artifact (see `references/domains/<domain>/phases.md`).
4. **Roll-ups are maintained inline.** `overview/` files, dashboard rows, and
   INDEX contents mirror their sources — the roll-up is updated *in the same
   action* as the source change, never deferred. See
   `references/conventions.md` → "Overview roll-ups — maintained inline".
5. **Audit verifies, it doesn't repair.** Atlas does not passively self-heal.
   Audit runs when invoked (manually or by cron), *verifies* that inline
   discipline held, and reports — it never rewrites project content.
6. **Portable markdown.** Standard relative links (not `[[wikilinks]]`), Mermaid
   fenced blocks, YAML frontmatter. Render well everywhere, shine in Obsidian.
7. **Single active writer.** Git is the reconciliation backstop.
8. **Delegate to sub-agents** to keep the main context clean.

## Staying on-rails (preventing drift in long sessions)

In long sessions, the activation prompt and conventions fade from the agent's
attention as the context window fills. To prevent drift:

- **Re-read `references/conventions.md` before starting a new task type**
  (e.g. switching from research to design, or before scaffolding a new system).
  The conventions are short; the refresh keeps frontmatter, linking, and naming
  rules intact.
- **Re-read the relevant router-table file** when changing verbs (e.g. moving
  from Onboard to Advance, or from Plan to Audit). Each verb has its own spec;
  loading it fresh ensures the agent follows the current process, not a
  half-remembered one.
- **Audit catches drift after the fact**, but re-anchoring prevents it from
  accumulating in the first place. Prevention is cheaper than repair.

## Presentation (chat interfaces)

- Summarise file contents; don't dump raw markdown.
- For status/dashboard queries, return a formatted summary.
- For audits, report what was found and what was fixed/proposed.
- **Every artifact reference in chat carries its context** — never a bare ID.
  State the **type** (requirement, open question, decision, task, research
  goal, risk, spike…), the **owner** (system / sub-system / workstream) and
  the owner's **current phase**, e.g. "REQ-050–054 (non-functional
  requirements, tracker-integration — requirements phase)" or "OQ-004 (open
  question, tracker-integration — requirements phase; blocks REQ-009)". The
  user may not hold the ID scheme in their head; a bare `OQ-004` forces a
  lookup. In files, the qualified-ID rule in `references/conventions.md`
  still applies.
- Onboard conversationally: open with the session-one orientation (framework
  nouns + a generic mature structure), then one open question, then interview rounds. See
  `references/onboarding.md` → "Session-one intro" and
  `references/agents/interview.md`.
- **On onboarding completion, show the concrete output** — the generated file
  tree and the mission file — and ask the user to confirm the mission before
  building anything on it. See `references/onboarding.md` → "Finish".

## Complementary skills

Atlas is self-contained, but these companion skills enhance project workflows
when available in the host environment. Which ones exist and how to load them
depends on the host — see your host file (`references/hosts/<host>.md`).

| Skill | When to use | Atlas integration |
|-------|-------------|-------------------|
| **obsidian** | Reading, searching, creating, or editing notes in an Obsidian vault | Atlas project wikis are Obsidian-optimised (standard relative links, Mermaid, YAML frontmatter). If the user runs Obsidian, use this skill to interact with the vault directly. |
| **xlsx** | Creating or maintaining cost spreadsheets, budget trackers, comparison tables | Use alongside Atlas cost registers — an `.xlsx` for living budgets/formulas, `costs.md` for the durable record (see `references/agents/research.md` → "Cost research" and `templates/costs.md`). |
| **youtube-content** | Extracting knowledge from YouTube tutorials, reviews, build guides | Research often involves video sources (build tutorials, product reviews, owner walkthroughs). Use this to turn transcripts into cited research-doc material (see `references/agents/research.md` → "Research methodology"). |
| **excalidraw** | Creating layout diagrams, floor plans, schematics, physical drawings | Useful when research or design involves spatial decisions (e.g. workshop layout, interior plan, physical dimensions). Creates .excalidraw files viewable at excalidraw.com. See `references/agents/diagram.md` for when to suggest diagrams. |
| **pdf** | Creating, merging, splitting, or filling PDF documents | Useful for certification forms, vehicle registration paperwork, insurance docs, NSAI standards — any formal document in the project. |

These are recommendations, not dependencies — Atlas works fully without them.
Domain packs may recommend additional skills specific to the domain.

## Version

This skill's version is in the `version:` field of this file's frontmatter
(the single source of truth; don't repeat the number elsewhere). On
onboarding, stamp it into the project (root `AGENTS.md` and
`project/DASHBOARD.md` footer, e.g. `atlas: <version>`).
See `references/governance.md` for versioning and maintenance rules.
