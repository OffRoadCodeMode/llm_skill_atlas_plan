# Proposal: Atlas v2.0 — Composable Multi-Skill Architecture

- **Status:** fleshing-out
- **Origin:** CIA planning retrospective (2026-12-03 → 2026-12-15), informed by
  multi-skill patterns from `mattpocock/skills` (invocation split, router
  skills, Wayfinder fog-of-war, out-of-scope memory, Design It Twice, handoffs).

---

## 1. Full Review of Atlas v1.7.0

Atlas currently totals **~3,782 lines across 26 markdown files** plus 22
templates, routed through a single 223-line `SKILL.md` monolith.

### What works well (keep)
- **Mission-anchored planning (`mission_link`):** Keeps scope honest and makes
  everything traceable.
- **Portable markdown + git backstop:** Standard relative links, Mermaid, YAML
  frontmatter; works in Obsidian, GitHub, and any editor with zero lock-in.
- **Design-tree interviews (`references/agents/interview.md`):** Numbered
  frontier rounds with recommended answers and *"facts are yours, decisions are
  theirs."*
- **Three-condition DR bar (`references/agents/decision-record.md`):** Clear,
  lightweight filter for when a choice deserves a full vs. short DR vs. none.
- **Research Goals (`RG-XXX`):** Tying research to a concrete decision so it
  has an exit condition.
- **Domain packs & host adapters:** Clean separation between domain phases
  (`software`, `general`) and host capabilities (`devin`, `claude-code`,
  `cursor`, etc.).
- **Read-only `audit`:** Verifies inline roll-ups and gates without silently
  mutating user content.

### Where v1.7.0 struggles (evidence from CIA + structural review)

| Failure mode | Evidence in `CIA_plan` / Atlas v1.7.0 | Root cause |
|---|---|---|
| **1. Context overload & inline roll-up drift** | 42 open questions (`OQ-001`–`042`) with only 1 marked resolved despite 6 DRs answering ~10 of them; `CURRENT_STATE.md` swelled to 156 lines (acting as a changelog); Dec 13 log says *"5 DRs"* then lists 6; `DASHBOARD.md` still labels workstreams with fresh DRs as *"placeholder"*. | One giant skill asks the LLM to hold ~2,000 lines of rules in memory across a long session. Re-reading `conventions.md` or `decision-record.md` mid-session rarely happens reliably. |
| **2. No "human trigger" ergonomics** | Only `/atlas` exists. Users can't explicitly invoke `/atlas-decision`, `/atlas-mvp`, or `/atlas-audit` to force the exact playbook into context. | Single entry point forces the LLM to self-route every verb from a 20-row table. |
| **3. Pre-system / MVP limbo & fake placeholders** | `project/conception/research/` became a catch-all; JD had to manually create `project/conception/MVP/mvp-proposal.md`; **8 of 12 workstreams** (`memory`, `agent-orchestration`, `ui-and-dashboards`, etc.) are proto-systems pretending to be workstreams, and 3 were empty `0/0` placeholders. | Atlas jumps straight from `Onboard → Systems`. There is no first-class MVP/shaping stage (`future/roadmap-releases.md`) and no "Fog of War" bucket for unsharp areas. |
| **4. No brownfield / already-in-flight path** | Alex's existing second brain, live vault, `secondbrain_audit`, and pilot clients had to be bolted on as a generic research doc (`alex-second-brain-baseline.md`). | `onboarding.md` asks one bullet (*"greenfield or existing?"*) and then assumes a blank slate with systems starting at `research`. |
| **5. No project-level or directional DRs** | `OQ-009` deferred DR capture *"until a web-app system exists"*; Dec 13 log first said *"not DRs"* then wrote 6 directional DRs into workstreams — including `0/0` empty placeholders (`ui-and-dashboards`, `hosting-and-tenancy`). | `decision-record.md` bans project-wide DRs and has no `directional` vs. `committed` distinction. |
| **6. No persistent "Out of Scope" memory** | Ruled-out ideas live scattered across `mission.md` Non-goals, session logs, and DRs, making them easy to re-litigate later. | No concept-level out-of-scope register checked before adding scope or writing DRs. |
| **7. Vestigial stubs & monolith glue** | `scope-check.md` (17 lines), `sync-tasks.md` (18 lines), `traceability.md` (15 lines), and `orchestrator.md` (92 lines) add indirection without pulling their weight. | Monolith design split responsibilities into internal "agent specs" that aren't independently invocable. |

---

## 2. Proposed Architecture: Atlas v2.0

Split Atlas into **14 small, single-purpose skills** in the same repository,
backed by one tiny **`shared/`** core, explicitly split by **invocation mode**
so always-on context stays minimal, and coordinated per-project by tiny
navigation pointers in the project's root **`AGENTS.md`**.

### 2.1 Invocation Split: User-Invoked vs. Model-Invoked

Adopted from `mattpocock/skills` (`writing-for-agents/SKILL-MECHANICS.md` &
`.agents/invocation.md`):

- **User-invoked skills** (`disable-model-invocation: true` in `SKILL.md`
  frontmatter + `policy.allow_implicit_invocation: false` in `agents/openai.yaml`):
  - **Zero always-on context cost** — their descriptions never enter the system
    prompt.
  - Reachable **only** when the human types `/atlas-*`. No other skill can call
    them directly.
  - **Proactive suggestion rule:** The model *is* allowed (and encouraged) to
    remind or suggest to the human to run a user-invoked skill at the right
    moment (e.g. suggesting `/atlas-challenge` or `/atlas-mvp` after onboarding,
    `/atlas-questionnaire` when blocking OQs need another person's input,
    `/atlas-handoff` when a system is ready for dev, or `/atlas-audit` after a
    heavy session). This keeps always-on context at zero without forcing the
    human to memorize every trigger.
  - Used for explicit lifecycle workflows, standalone utilities, and the router.
- **Model-invoked skills** (default; rich trigger description in frontmatter):
  - Reachable by **both** the human and the model (and callable by other skills).
  - Kept to the **smallest high-leverage set** (6 skills) so always-on system
    prompt cost stays tiny.
- **Operative chaining rule:** Whenever a skill's step invokes another
  (model-invoked) skill, write **`Call the Skill tool with "atlas-decision"`**
  explicitly — never a bare `/atlas-decision` mention in prose. If two skills
  are needed, explicitly state *"Call the Skill tool twice, for X and Y."* If a
  step's precondition is a user-invoked skill (e.g. `atlas-new`), instruct the
  human: *"Tell the user to run `/atlas-new`."*

---

### 2.2 The Skill Set (8 User-Invoked + 6 Model-Invoked)

#### User-invoked skills (zero always-on context cost)
| Skill | Purpose | Key upgrades over v1.7.0 |
|---|---|---|
| **`atlas`** *(router)* | Human-friendly entry point ("where do I start / which skill fits?"). | Maps the **main flow** (`new → challenge → mvp → system → design`), **on-ramps** (brownfield, foggy idea, pivot), and standalone skills. Rule: *read a skill's `SKILL.md` before summarizing or recommending skipping it.* |
| **`atlas-new`** | Onboard a project into Atlas. | Explicit **Greenfield vs. Existing/In-flight** branch. For existing projects, asks where current state lives (code repos, docs, vaults, audits), inspects them first, and writes `project/baseline.md` before `mission.md`. Suggests the right next skill (`atlas-challenge`, `atlas-mvp`, or `atlas-system`). |
| **`atlas-resume`** | Cold-start orientation & session closeout. | Reads `DASHBOARD.md`, `CURRENT_STATE.md`, `mission.md` (+ `MVP.md` if present). Enforces a **≤60-line cap** on `CURRENT_STATE.md` (snapshot, never a changelog) and handles daily log + weekly compaction. |
| **`atlas-mvp`** | Shape or re-baseline the MVP & release slices. | **New first-class skill** (absorbs `future/roadmap-releases.md` + Wayfinder's **Fog of War**). Owns `project/MVP.md`: one-paragraph cut, exit criteria, feature table (`MVP / MVP-light / Later / Out`), **Sharp Frontier** vs. **Fog of War (`Not yet specified`)** (no more empty `0/0` placeholder workstreams!), and **Out of scope** links. Promotes candidate systems to `atlas-system` when ready. |
| **`atlas-challenge`** | Opt-in Devil's Advocate / red-team. | **New first-class skill** (absorbs `future/devils-advocate.md`). Offered after `atlas-new`, before `atlas-mvp` lock, or before expensive system gates (`architecture` / `implementation`). Feeds surviving unknowns to `atlas-oq`, threats to `risks.md`, and rejected ideas to `out-of-scope`. |
| **`atlas-questionnaire`** | Async stakeholder discovery. | **Mirrors `to-questionnaire`.** Turns blocking `OQ-XXX` items that only another person can answer (co-founder, client, lawyer, vendor) into a crisp async Markdown questionnaire (`Context`, `How to answer`, themed single-idea questions with `_Why this matters:_` + answer stubs). |
| **`atlas-handoff`** | Atlas → Dev context-pointer bridge. | **Mirrors `handoff`.** Packages a system's `INDEX.md`, active DRs, `MVP.md` slice, and glossary into a dated, pointer-only handoff doc (never duplicating content) so downstream dev skills (e.g. `to-spec`, `to-tickets`, `implement`) ingest Atlas cleanly. |
| **`atlas-audit`** | Read-only integrity, drift, gate & conflict check. | Tiered checklist (mechanical → structural → DR conflict detection). Adds checks for `CURRENT_STATE.md` bloat (>80 lines), stale OQs already answered by DRs, and un-promoted directional DRs. Never mutates project content. |

#### Model-invoked skills (callable autonomously & by other skills)
| Skill | Purpose | Key upgrades over v1.7.0 |
|---|---|---|
| **`atlas-decision`** | Capture, supersede, or review a Decision Record. | **Allows project-level DRs** (`project/decisions/DR-XXX.md`) before systems exist. Adds **`commitment: directional \| committed`**. Checks `out-of-scope` before adding scope. Built-in 4-step post-capture checklist: (1) conflict scan in `overview/DECISIONS.md`, (2) add row to `overview/DECISIONS.md`, (3) close answered `OQ-XXX` items, (4) mark answered `RG-XXX` goals and check gate. |
| **`atlas-oq`** | Log, triage, or resolve open questions (`OQ-XXX`). | Razor-thin (~50 lines). Tags `blocks:`, links resolutions to DRs/research, keeps `project/overview/open-questions.md` in sync inline, and includes a quick "triage stale OQs against recent DRs" mode. |
| **`atlas-research`** | Plan & execute goal-driven research (`RG-XXX`). | Works cleanly at **project/MVP level** (`project/research/`), **workstream level**, or **system level**. Prefers primary sources and delegates multi-source legwork to background subagents per host adapter. |
| **`atlas-system`** | Create, evolve, split, retire, or advance a system. | Supports **brownfield registration** (existing systems enter at their actual phase, e.g. `implementation` or `deployed`). Handles **promotion** of pre-system research and directional DRs into the new system (`git mv` + ID re-qualification). Runs phase-gate checks + inline scope-check (absorbing `scope-check.md`). |
| **`atlas-workstream`** | Create, advance, or complete a process workstream. | Strictly enforces the placement test (*process to complete*, e.g. competitor deep dive, pricing, legal/licences, vendor selection — never a proto-system or fog placeholder). |
| **`atlas-design`** | System architecture, specs, diagrams, spikes. | Absorbs `diagram.md`, software `spikes.md`, `feature-spec`, and `system-map.md`. Includes **Design It Twice** (`DESIGN-IT-TWICE.md` pattern): before locking a high-bar architectural DR, optionally spawn 3 parallel fresh-context subagents with radically different constraints and compare opinionatedly. |

> **What gets retired / folded in:**
> - `orchestrator.md` → replaced by `atlas` router + project `AGENTS.md` pointers + each skill owning its own verb.
> - `scope-check.md` → folded into `atlas-system` (at phase gates) and `atlas-audit`.
> - `diagram.md` & `spikes.md` → folded into `atlas-design`.
> - `session-log.md` → folded into `atlas-resume` + a short rule in `shared/conventions.md`.

---

### 2.3 Repository Layout, Shared Core & Multi-Harness Installer

```text
llm_skill_atlas_plan/
├── README.md
├── LICENSE
├── scripts/
│   ├── link-skills.sh            # Symlinks skills/* + shared/ (as _atlas/) into host skills dirs
│   └── check-frontmatter.mjs     # CI/local check: frontmatter + agents/openai.yaml in sync
├── skills/
│   ├── atlas/                    # User-invoked router (SKILL.md + agents/openai.yaml)
│   ├── atlas-new/
│   ├── atlas-resume/
│   ├── atlas-mvp/
│   ├── atlas-challenge/
│   ├── atlas-questionnaire/
│   ├── atlas-handoff/
│   ├── atlas-audit/
│   ├── atlas-decision/           # Model-invoked (SKILL.md + agents/openai.yaml)
│   ├── atlas-oq/
│   ├── atlas-research/
│   ├── atlas-system/
│   ├── atlas-workstream/
│   └── atlas-design/
├── shared/                       # Shared invariants (NOT a skill — no SKILL.md)
│   ├── conventions.md            # Slimmed (~150 lines): layout, frontmatter, IDs, inline roll-ups
│   ├── interview.md              # Shared design-tree interview protocol
│   ├── governance.md             # Versioning, custom packs, host adapters
│   ├── changelog.md
│   ├── hosts/                    # devin.md, claude-code.md, cursor.md, codex-cli.md, ...
│   ├── domains/                  # software/, general/
│   └── templates/                # mission, baseline, mvp, dr, out-of-scope, questionnaire, handoff, ...
├── examples/
└── future/
```

#### Solving the `shared/` path across hosts
- `scripts/link-skills.sh` symlinks every `skills/atlas*` folder **and** `shared/`
  (as `_atlas/`, which has no `SKILL.md` so hosts never list it as a skill) into
  each configured host skills directory (`~/.config/devin/skills`,
  `~/.claude/skills`, `~/.agents/skills`, etc.).
- Every skill resolves shared files via the same sibling path:
  `../_atlas/conventions.md`, `../_atlas/templates/...`, `../_atlas/hosts/...`.
- Works identically for dev symlinks (`git pull` updates everything at once)
  and for release zip/copy bundles (`--copy`).

---

### 2.4 Project `AGENTS.md` — Navigation Pointers, Not a Rulebook

Following `mattpocock/skills` (`setup-matt-pocock-skills` & `retro`), keep the
generated root `AGENTS.md` to **~25–30 lines** of navigation pointers + hard
invariants (never a 200-line rulebook):

```markdown
# AGENTS.md — <Project Name>

> Governed by Atlas v2.0.0 · Domain: software · Origin: greenfield | brownfield

Atlas project '<name>' at <path>. Focus: <one line>. Active systems: <list>. Active workstreams: <list>.

## Navigation
- Dashboard: `project/DASHBOARD.md` · Mission: `project/mission.md` · MVP: `project/MVP.md`
- State: `sessions/CURRENT_STATE.md` · Glossary: `project/overview/glossary.md`
- Roll-ups (maintained inline): `project/overview/TASKS.md`, `DECISIONS.md`, `open-questions.md`, `out-of-scope.md`

## Invariants
- Invoke `atlas-decision` immediately when a directional or committed choice is agreed.
- Invoke `atlas-oq` when a blocking unknown is raised or answered by a DR.
- Proactively suggest human-run skills (`/atlas-mvp`, `/atlas-challenge`, `/atlas-questionnaire`, `/atlas-handoff`, `/atlas-audit`) when their moment arrives.
- Refer to artifacts by **name** (ID rides inside the link), never bare IDs.
- Keep `sessions/CURRENT_STATE.md` ≤60 lines (snapshot only); narrative goes in `sessions/week-XX/YYYY-MM-DD.md`.
- Commit prefixes: `docs:` `dr:` `system:` `workstream:` `mvp:`.
```

#### Hard vs. soft dependency split (`.agents/adr/0001` pattern)
- **Hard-dependency skills** (`atlas-resume`, `atlas-mvp`, `atlas-system`,
  `atlas-audit`): require `project/` + `AGENTS.md` to exist; if missing, stop
  and tell the user to run `/atlas-new`.
- **Soft-dependency skills** (`atlas-challenge`, `atlas-research`,
  `atlas-questionnaire`, `atlas-design`): use `mission.md` and `glossary.md`
  when present, but still work cleanly in a bare folder without forcing setup.

---

### 2.5 Context Hygiene & Phase Boundaries

Borrowed from `ask-matt/PHASE-BOUNDARIES.md`:
- **Stay in one unbroken context window** for `interview → mvp`,
  `interview → decision`, or `challenge → mission update` so nuance isn't lost
  between agreement and write-up.
- **Start a fresh session (or `/clear`)** between independent research streams,
  between designing separate systems, or after running `atlas-handoff` into a
  dev repo.
- Watch the **smart zone** (~150k tokens): if a long planning session approaches
  it, close out with `atlas-resume` (update `CURRENT_STATE.md` + daily log) and
  continue fresh rather than pushing on degraded.

---

### 2.6 Generated Project Layout Changes (v1.7 → v2.0)

| Area | v1.7.0 | v2.0 |
|---|---|---|
| **Existing state** | None (ad-hoc research doc) | `project/baseline.md` (created by `atlas-new` on brownfield projects) |
| **MVP & Fog of War** | None (`conception/research/` or manual folder) | `project/MVP.md` (cut, exit criteria, Sharp Frontier, Fog of War `Not yet specified`, candidate systems) |
| **Pre-system DRs** | Forbidden (forced into empty workstreams) | `project/decisions/DR-XXX.md` with `commitment: directional \| committed` |
| **Pre-system research** | `project/conception/research/` | `project/research/` (cleaner; still migrates to systems when scaffolded) |
| **Out-of-scope memory** | Scattered in Non-goals / logs | `project/overview/out-of-scope.md` (or `project/out-of-scope/<concept>.md`) — durable reasons why concepts were rejected |
| **Glossary** | `project/overview/glossary.md` | Same (single canonical location; never duplicate at root) |

---

### 2.7 Migration Path for Existing v1.x Projects (e.g. `CIA_plan`)

1. **Version bump:** `2.0.0` (breaking restructure of skill packaging; generated
   project repos remain ~95% compatible).
2. **Existing v1.x repos** keep working out of the box. `atlas-audit` detects
   `atlas: 1.x` and offers an optional one-time migration:
   - Replace root `AGENTS.md` with the v2.0 pointer block.
   - Move `project/conception/MVP/mvp-proposal.md` → `project/MVP.md` (moving
     the 3 empty `0/0` placeholder workstreams into its `Not yet specified` fog
     section until ready).
   - Move `alex-second-brain-baseline.md` → `project/baseline.md`.
   - Run `atlas-oq` triage to close the ~10 OQs already answered by Dec 13 DRs.
   - Compact `sessions/CURRENT_STATE.md` from 156 lines down to ≤60 lines.

---

## 3. Open Design Questions (Decisions Needed Before Building)

1. **Skill naming — prefixed vs. bare:**
   - **Recommended:** `atlas-*` prefix (`atlas`, `atlas-new`, `atlas-mvp`,
     `atlas-decision`, `atlas-oq`, …). Avoids collisions with `mattpocock/skills`
     (`/research`, `/handoff`, `/to-questionnaire`) and groups cleanly under
     `/atlas`.
2. **Include `atlas-questionnaire` and `atlas-handoff` in v2.0 day one?**
   - **Recommended:** **Yes** — both are user-invoked (zero always-on context
     cost), tiny (~40–60 lines), and immediately useful for CIA (Alex
     questionnaires + Atlas → PackHound/dev handoffs).
3. **Out-of-scope storage — single file vs. folder?**
   - **Recommended:** Single `project/overview/out-of-scope.md` (created on
     demand, one `## <Concept>` section per rejected idea) for simplicity; split
     into `project/out-of-scope/<concept>.md` only if a project grows huge.
4. **Shared core resolution (`../_atlas/` via `scripts/link-skills.sh`):**
   - **Recommended:** Yes — one source of truth in `shared/`, works with both
     dev symlinks (`git pull` updates all skills) and `--copy` zip releases.
5. **Implementation order:**
   - Phase 1: Scaffold repo layout (`shared/`, `scripts/link-skills.sh`,
     `scripts/check-frontmatter.mjs`, slimmed `conventions.md` + new templates).
   - Phase 2: Author the 6 model-invoked skills (`atlas-decision`, `atlas-oq`,
     `atlas-research`, `atlas-system`, `atlas-workstream`, `atlas-design`) +
     their `agents/openai.yaml`.
   - Phase 3: Author the 8 user-invoked skills (`atlas`, `atlas-new`,
     `atlas-resume`, `atlas-mvp`, `atlas-challenge`, `atlas-questionnaire`,
     `atlas-handoff`, `atlas-audit`).
   - Phase 4: Update `README.md`, `examples/example-project/`, `changelog.md`,
     run `link-skills.sh`, and test on `CIA_plan` + a fresh greenfield sandbox.
