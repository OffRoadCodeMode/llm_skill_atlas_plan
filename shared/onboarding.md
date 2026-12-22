# Onboarding — starting a new project

Runs when the working directory has **no `project/` folder**. Goal: establish the
mission and generate the initial structure, *without* prematurely declaring
systems.

## Session-one intro (runs once, before any questions)

**First use only.** Read the projects registry (`~/.atlas/projects.md`; see
`../_atlas/session-continuity.md` → "Projects registry") first. If it exists
and lists projects, the user has done this before: skip the orientation
entirely, offer a one-line "welcome back" naming their existing projects, and
go straight to the interview. Only a registry-free first run gets the
orientation below. Either way, add the new project to the registry at
onboarding finish.

The user has never seen Atlas work. Before the first interview question, deliver
a short orientation so their answers land in the right vocabulary. **Keep it
tight: one screen, five short blocks plus one tree.** Then the interview begins:
one open question first, then rounds (`../_atlas/interview.md`). Adapt the wording; cover these beats:

1. **First-use framing + registry.** *"As this appears to be your first time
   using Atlas, here is a quick run down of how it works. Welcome to Atlas, the
   plan-anything framework. I keep a registry of the projects I maintain, so
   once this one exists I can resume it, or any of them, in future sessions."*
2. **The anchor.** Everything traces to one file: the mission. The user
   confirms it today.
3. **The two nouns.** **Systems**: things you build (software, a product line,
   a room conversion). Each moves through phases, typically research → design →
   build, advancing only on named evidence. Systems emerge as the work is
   understood: the agent recommends, the user confirms. **Workstreams**:
   processes you finish (sourcing, research, choosing a supplier), with tasks,
   notes, and decisions but no phase gates. Decisions become short Decision
   Records the moment they're made.
4. **What keeps it alive.** A state file means any new session resumes in three
   file reads. Two roll-ups (all tasks, all decisions) update at the moment of
   change. An optional scheduled audit verifies integrity and reports only,
   never rewriting content.
5. **Day one is about 7 files.** Nothing exists until it's real. Then show what
   a project grows into (generic tree, placeholder identifiers):

   ```
   planning/
   ├── AGENTS.md                  # house rules for the agent
   ├── project/
   │   ├── mission.md             # the anchor; confirmed on day one
   │   ├── DASHBOARD.md           # scoreboard: phase/status per system, milestones
   │   ├── systems/
   │   │   ├── system-a/          # in design: research/, design/{INDEX,decisions/,concept/}, TASKS.md
   │   │   │   └── workstreams/   # a process owned by system-a (nested)
   │   │   └── system-b/          # still in research; its research goals + research/
   │   ├── workstreams/
   │   │   └── workstream-a/      # a process serving the whole project
   │   ├── overview/              # always-current roll-ups: all tasks, all decisions,
   │   │                          # open questions, costs, risks
   │   └── research/              # exploration that predates any system
   └── sessions/                  # CURRENT_STATE.md + dated logs
   ```

**The ask.** End with the first interview question, e.g. *"So, tell me about
your project. What's the mission, and who's it for?"* — unless the user already gave it, in which case capture the
description and move to the placement questions (location / git / registry).

## Location & version control (confirm *before* generating anything)

Never write into a folder without confirming placement and git first. Ask both
as a single question during the interview:

1. **Where the planning repo lives.** Default: the working directory. Offer
   alternatives — a new subfolder (e.g. `planning/`) or another absolute path.
   **If the chosen folder already contains a code project or an unrelated git
   repo, recommend a separate planning folder** — the planning repo is the
   project's map, not its source tree — unless the user explicitly wants them
   together. (Plan↔code crossing references come later; see the domain pack.)
2. **Git.** Recommended: it's the reconciliation backstop ("single active
   writer"), powers the audit's incremental diff, and is the real source of
   freshness truth. If yes and the folder isn't a repo: `git init` and make the
   onboarding commit. If the folder is already inside a git repo: reuse it,
   don't re-init, follow the commit-prefix conventions. If the user declines
   git (e.g. a plain Obsidian vault): that works — record `version control:
   none` in the root AGENTS.md so future sessions know; note that audits fall
   back to full read-and-compare passes and freshness is tracked via the
   frontmatter `updated:` field instead of git history.
3. **Projects registry (first use only).** If `~/.atlas/projects.md` doesn't
   exist yet, ask where Atlas should keep it — the cross-project registry it
   uses to remember what it maintains. Suggest the default
   `~/.atlas/projects.md`; most users should accept it. If the user picks a
   custom path, record that path in the **memory pointer** (host memory if the
   host has it, otherwise every planning repo's root AGENTS.md) so future
   sessions can find the registry without the default file. See
   `../_atlas/session-continuity.md` → "Projects registry".

Only then generate the structure. The location is then fixed for the project's
life; the memory pointer and (if scheduled) the audit job record the path.

## Two modes

Ask the user which fits, or infer from scope.

### Quick start (small projects / evaluation)

1. Ask for **project name** + **one-paragraph description**.
2. Ask the **domain** (default `general` if unclear).
3. Confirm **location & git** (see above).
4. Generate the minimal structure (below) and **one** starter system folder.
5. Write a first-pass `mission.md` from the description; confirm with the user.
6. Can expand into full onboarding later.

### Full onboarding (complex projects)

Guided interview in **rounds** (`../_atlas/interview.md`): open with
the one broad question, then ask the frontier, each question numbered with a
recommended answer; look facts up instead of asking for them. Cover:

- **Idea & mission** — what is this, and why does it matter? What's the goal?
- **Value proposition** — who benefits, and how?
- **Constraints** — budget, deadlines, compliance, tech/material limits, team.
- **Current state** — greenfield or existing? What already exists?
- **Domain** — "what kind of project is this?" Load the matching pack from
  `../_atlas/domains/`; fall back to `general/` if no match. If no shipped pack
  fits well, use `general/` for now. A custom pack can be created later once
  enough project context exists (see `../_atlas/governance.md`).

Gather enough context to *recommend* systems — **do not create system folders
yet**. Terms the user settles along the way start the glossary
(`../_atlas/templates/glossary.md`). Write `mission.md` and the shared scaffold first.

## What to generate (both modes)

Create in the **working directory** from the skill's `../_atlas/templates/` — this is the
**entire day-one footprint**, deliberately small:

```
AGENTS.md                       ← root rules; record `atlas: <version>`
project/DASHBOARD.md            ← ../_atlas/templates/dashboard.md (seed headings; Domain: <domain>)
project/mission.md              ← ../_atlas/templates/mission.md (fill from interview)
project/overview/TASKS.md       ← ../_atlas/templates/overview/TASKS.md (global roll-up; the inline-mirror target)
project/overview/DECISIONS.md   ← ../_atlas/templates/overview/DECISIONS.md (decisions index; the pre-DR scan target)
sessions/CURRENT_STATE.md       ← seed with onboarding summary
sessions/week-01/YYYY-MM-DD.md  ← ../_atlas/templates/session-log.md; first entry
```

**Everything else emerges** — do NOT create it at onboarding:

- **Container folders** (`project/systems/`, `project/workstreams/`,
  `project/research/`, `sessions/conflicts/`) appear with their first
  content (first system, first workstream, first pre-system research doc,
  first conflict report). Git doesn't track empty folders anyway — no
  placeholder files, no MOC indexes (see `../_atlas/conventions.md` →
  "INDEX.md").
- **Overview registers** (`glossary.md`, `open-questions.md`, `risks.md`,
  `costs.md`, `system-map.md`, `budget.xlsx`) are created on demand: first
  shared term, first cross-cutting question, first risk, first cost, first
  relationship edge. Load the matching template from the skill when that
  moment comes.

Also create the project's own `.gitignore` (ignore `.obsidian/`, `.DS_Store`).

**Stamp the version.** Record the skill version (from `SKILL.md` frontmatter) in
the root `AGENTS.md` and the `DASHBOARD.md` footer (`atlas: <version>`).

## Recommending the first system(s)

When enough context exists (full mode), propose the first system folder(s) and the
rationale. On user confirmation, hand off to `../_atlas/system-lifecycle.md` to
scaffold.
Systems **emerge** — expect to add more over time, not all at once. Systems can
also be **hierarchical**: a system may later gain sub-systems (e.g. a `van` system
may spawn `electrical`, `climate`, `insulation` sub-systems). Don't try to predict
the full hierarchy during onboarding; let it emerge as the project develops (see
`../_atlas/system-lifecycle.md` → "Hierarchical systems").

## Workstreams emerge as needed

Workstreams (processes you complete — see `../_atlas/workstreams.md`) are not
created during onboarding by default. They emerge as the project develops and
processes are identified that need tracking (e.g. "secure financing", "research
vehicle options", "get certified"). The agent recommends creating a workstream
when a process warrants structured tracking; the user confirms. Don't force
workstream creation during onboarding — let them emerge naturally, like systems.
**When systems are being scaffolded in the same breath**, run the placement test
(`../_atlas/workstreams.md` → "Where workstreams live"): a choice one of those
systems will be built around is that system's research goal, not a workstream.

## Research before system scaffolding

It's normal — and often ideal — to do **general research before any system
exists**. Early research (vehicle selection, site surveys, technology surveys,
market analysis) lives in `project/research/` — the pre-system
exploration space — or in a **workstream's** `research/` folder if the research
is part of a defined process (see `../_atlas/workstreams.md`). Don't rush to
scaffold systems just to have a place for research. Systems become worth
scaffolding once a research stream has enough focus to own its own decisions,
design, and tasks.

## Check complementary skills

Atlas works standalone, but companion skills enhance it when available in the
host environment (see the "Complementary skills" table in `SKILL.md`, and your
host file `../_atlas/hosts/<host>.md` for what this host supports and how to
check what's installed). For any that are missing, briefly explain what it does
and ask if the user wants to install it. Do not block onboarding if they
decline; the skills are optional enhancements, not dependencies. Record which
complementary skills are available in the root `AGENTS.md` so future sessions
know.

## Set up the audit cadence

If the host supports scheduled/recurring jobs, offer to set up a recurring
`atlas-audit` job (see `../_atlas/audit.md` → "Scheduled audit", and
your host file for the concrete recipe). It's optional; manual `audit` works
everywhere.

## Finish

**Show the result — don't just say it happened.** The user's first impression of
Atlas is this response; concrete output is the trust signal. Present:

1. **The generated structure as a tree**, with a one-line purpose per
   file/folder (the day-one footprint from "What to generate").
2. **The mission file content** (in full if short, else the key sections) —
   mission.md is the anchor; ask the user to confirm or adjust it before
   anything else is built on top.
3. **What was deliberately NOT created**: no empty registers, no system folders
   yet — state that systems and registers emerge as the project develops, so
   the repo never fills with placeholder files.
4. **The recommended next step**: typically early research (into
   `project/research/`) or proposing the first system from the interview
   context.

Then append a session-log entry
(`../_atlas/session-continuity.md`) and **add the project to the registry**
(`~/.atlas/projects.md`; see `../_atlas/session-continuity.md` → "Projects
registry") with today's date and the one-line state.

**Save a memory pointer** so future sessions know this project exists even
without the Atlas skill loaded (see `../_atlas/session-continuity.md` →
"Memory pointer", and your host file for where to store it — persistent memory
if the host has it, otherwise the root `AGENTS.md`):
```
Atlas project '<name>' at <abs-path>. Phase: plan. Key focus: <one line>.
```
