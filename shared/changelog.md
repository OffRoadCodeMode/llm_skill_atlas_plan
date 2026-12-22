# Changelog — Atlas

All notable changes to the Atlas framework itself. Format: reverse chronological.
Bump `shared/VERSION` (semver) for convention changes; each skill's `version:` field mirrors it;
a major bump signals breaking convention changes.

This file is also the **per-release agent runbook** for plan upgrades — the
Upgrade protocol below and each release's migration notes live here, not
replicated in the active skills.

## Upgrade protocol

The plan root is the directory containing `project/` (also check
`plan/project/`). Compare the `atlas: X.Y.Z` headers in its `AGENTS.md` and
`project/DASHBOARD.md` against the installed `VERSION`. Never infer a version
from a folder or rewrite a stamp to suppress a warning.

**Workflow:**

1. **Both stamps match the installed VERSION** → proceed normally.
2. **Missing, ambiguous, or conflicting stamps** → ask the user to identify or
   confirm the correct source version before planning anything. Never fix
   them silently — not even by "repairing" one file to match the other. If a
   stamp claims a *newer* version than the installed one, never downgrade it
   — stop and report.
3. **Confirmed source = current, but the stamps are broken** (one file
   missing/mangled, a stray second stamp) → present a small *repair* plan
   ("restore `atlas: X.Y.Z` in `DASHBOARD.md`") and get the same explicit
   consent + `--strict` validation as a migration before restamping.
4. **Older stamps** → read only the *intervening* release sections below,
   oldest first. **If no documented path exists** — an intervening release
   lacks migration notes, or the stamped version predates the changelog's
   coverage — **stop** and obtain the notes or the user's direction before
   touching the plan. With a path in hand:
   - Inspect the working tree and inventory what is actually on disk —
     including nested systems and workstreams.
   - Show a concise list of what changed between the stamped version and the
     installed one, plus a proposed source→target map for this plan.
   - Link the fixes you would apply and flag the uncertainties you could not
     resolve from the notes.
   - **Ask once, explicitly, and wait** — e.g. *"This plan uses Atlas
     \<from\>; installed is \<to\>. Apply this migration to \<plan
     root\>?"* Await an explicit yes **before any edit** — including session
     logs and stamps.
5. **No, silence, an unattended run, or an audit context** → leave the plan
   untouched and report the mismatch. No current-version writes: do not apply
   new conventions to an old-stamped plan. Host approval rules still apply
   (on PackHound, plan changes go through G0). Only `/atlas-resume` or an
   explicit user-directed agent migration applies an upgrade after consent.

**Rules while migrating:**

- Preserve unrelated work — no overwrites or deletions of content the
  migration does not own. Handle partial or re-run migrations by diffing
  against the target state, and resolve ambiguity with the plan's owner.
- Approval to migrate is approval to *restructure* — it does not approve
  designs, baselines, or decisions. Content-level agreement still needs its
  own human confirmation.
- **Never restamp at intermediate versions.** When bridging several releases,
  apply every intervening release's notes in order and stamp only the final
  target — `atlas: 2.1.0` written mid-migration would misrepresent an
  incomplete upgrade.
- Validate the result with
  `python3 ../_atlas/scripts/atlas-check.py <plan-root> --strict` — where
  `../_atlas/` in executable commands resolves from the **invoking skill's
  `SKILL.md` location** (the installed Atlas directory — use its installed
  absolute path when clearer), not the plan root; nothing is copied or
  installed into the plan. It exits 1
  on the known stamp errors while the plan is still old-stamped — **inspect
  the findings, don't rely on the exit code alone**: the only expected
  findings before restamping are the version-stamp ones. Review all links,
  owner scope, and gate cells; flag stale gate claims rather than blessing
  them.
- When validation is otherwise clean, update **both** stamps (`AGENTS.md` and
  `project/DASHBOARD.md`) **last, together** — to the final target only —
  rerun `--strict`, and report what changed and what gaps remain.
- On failure, leave the prior stamps in place (or restore just the stamp
  edits) — the stamp records the last *successfully applied* version. Never
  auto-commit a migration, and never touch repositories outside the plan root
  (code repos keep their own contents).

## 3.0.0 — 2026-12-22

**Breaking: agreed design is separated from concept work, and every skill
checks the plan's version before writing.**

- **Concept vs agreed design** (`shared/design-baselines.md`, new). A system's
  `design/` folder now has an `INDEX.md` (`type: design-index`, `selected:`),
  a canonical `decisions/` home across versions, a `concept/` space for
  working material (docs, `diagrams/`, `contracts/`,
  `discussions/YYYY-MM-DD-topic.md`), and per-release `design/<version>/`
  baselines holding only explicitly approved content (`type: design-baseline`,
  `approval: partial | approved`, human approver/date/scope/provenance
  required). No other flat design content. Nothing but real human confirmation
  approves a design — not folder, phase, DR, `status: fresh`, MVP slice,
  merge, spike, or shipment.
- **Design discussions** — dated `concept/discussions/` records keep the
  history of thinking: verbatim captures unchanged (no frontmatter, no body
  links), syntheses written up with examples/options/uncertainty/OQs; the
  system index carries markers, outcomes, and backlinks.
- **Write for the next reader** (`shared/conventions.md`) — rationale,
  uncertainty, and limitations live in the owning artifact, proportional to
  the choice; chat and handoffs link rather than replace; the session log is
  reconciled against owning artifacts at closeout.
- **Decision records** — DR state moves into frontmatter:
  `status: proposed | accepted | superseded` (the `## Status` body line is
  gone; `commitment:` stays independent). `overview/DECISIONS.md` gains a
  `## Proposed` table; owners are `project` or slash-joined nesting names.
  Three homes reaffirmed: `project/decisions/`, `<sys>/design/decisions/`,
  `<ws>/decisions/`. Only *accepted* DRs close what they settle; superseded
  DRs stay canonical in place.
- **Versioned upgrades** — every skill carries an *Existing plan* precondition
  comparing both plan stamps with `VERSION`; the Upgrade protocol (above) is
  the bundled per-release runbook. The router and `/atlas-resume` offer and
  conduct confirmed upgrades; `/atlas-audit` only reports a mismatch and
  suggests `/atlas-resume` — it never migrates. Old-version branches and
  compatibility shims are removed from the active skills.
- **New templates:** `templates/design-index.md`, `design-baseline.md`,
  `design-discussion.md`.
- **No operational backward compatibility** — skills and conventions describe
  the current layout only; migration notes live here in the changelog.

### Upgrading a plan: 2.1.0 → 3.0.0

Follow the Upgrade protocol, then apply this checklist — report the proposed
map and get explicit consent **before any edit**:

1. **Inventory** every system and workstream on disk (nested ones too);
   compare against the dashboard.
2. **Sort design material.** For each `design/` folder: move
   `design/discussions/`, `design/diagrams/`, `design/contracts/`, and loose
   design docs into `design/concept/…` — **unless** explicit evidence
   (named approver role, `approved_on` date, scope, version, provenance)
   shows the material was agreed for an exact baseline; create
   `design/<version>/` only for that evidenced material, recording those
   fields in its `INDEX.md`. Keep the source material in `concept/` and
   **link** it from the baseline's Sources — don't move the source away.
   Resolve unknowns with the owner *before* moving anything; never
   auto-approve from a path.
3. **Label historical captures by evidence, not assumption.** Distinguish
   *actual* verbatim captures (meeting notes, pasted conversation) from prior
   written-up syntheses — don't presume everything old is verbatim. Mark each
   in the index accordingly; write up syntheses where a reader needs them.
   Carry each discussion's date, marker, and outcome into the system index's
   *Design discussions* list — do not edit verbatim text (to redact, withhold
   the file, or label it a synthesis instead — never alter it).
4. **Indexes.** Create `design/INDEX.md` and the *Design* section in each
   system `INDEX.md` (selected version + link, or "No agreed design yet").
   `selected:` is `none` unless a baseline is evidenced — and when several
   approved baselines exist, **choose the selected version with the owner**,
   don't guess. Use the indexes to express state — not prose scattered in
   folders.
5. **Rebuild references both directions** — external callers, the system map,
   feature specs, session logs, INDEX Contents: everything that pointed at
   old `design/` paths (including any `DR-NNN.md` → `DR-NNN-<slug>.md`
   renames), and backlinks from moved artifacts. Preserve verbatim text;
   repair links around it. Preserve supersession references — an old
   `## Status: Superseded by [DR-002](…)` body line carries a link that must
   land in the `supersedes:`/Superseded-table record, not be dropped. Never
   edit immutable histories (verbatim captures, concluded spike results,
   closed session logs) and never touch repositories outside the plan root.
6. **Decision records.** Keep DR identity, `commitment:`, and homes
   unchanged. Move each DR's explicit `## Status` body line into frontmatter
   `status: proposed | accepted | superseded` — `status: fresh` alone is *not*
   evidence of acceptance; where acceptance isn't recorded, mark `proposed`
   and list the ambiguity for the owner. Ensure canonical `DR-NNN-<slug>.md`
   filenames.
7. **DECISIONS.md.** Rebuild the three tables (Proposed / Active decisions /
   Superseded) with exact relative links and exact owners — `project` or
   slash-joined nesting names (`van/electrical`, `van/cad-design`), omitting
   `systems/` and `workstreams/` markers.
8. **Preserve** evidence, `Delivery:` lines, `release:` mappings, phases, and
   gate cells exactly. Update `AGENTS.md` house rules, each design index's
   `selected:`, and — only when `project/MVP.md` exists — its
   release↔baseline mapping (MVP and V1 are distinct unless explicitly
   mapped). For each FEAT with an evidenced exact approved scope, add
   `baseline: ../design/<version>/INDEX.md`. Otherwise omit it, report not
   ready; never guess from `release:` or `selected:`.
9. **Review the gaps without inventing history** — where approval evidence is
   absent, record open questions for the owner instead of fabricating
   approver, date, or scope.
10. **Validate then stamp** — `atlas-check.py <plan-root> --strict` clean of
    everything except known version findings; then stamp `atlas: 3.0.0` in
    `AGENTS.md` and `DASHBOARD.md` together, last, and rerun.

**Example source→target map** (what step 4 of the protocol shows the user):

```
design/decisions/DR-001.md              → design/decisions/DR-001-sqlite.md   (+ status: accepted, commitment: committed)
design/diagrams/flow.md                 → design/concept/diagrams/flow.md     (exploratory — no approval evidence)
design/notes.md                         → design/concept/notes.md
(meeting paste, dated)                  → design/concept/discussions/2026-10-24-dedup.md  (verbatim)
(evidence: owner approved dedup store   → design/MVP/INDEX.md                 (type: design-baseline, approval: partial,
 for MVP on 2026-10-24)                                              approved_by: product-owner, approved_on: 2026-10-24)
design/INDEX.md                         → new: type: design-index, selected: MVP
project/overview/DECISIONS.md           → Proposed / Active decisions / Superseded tables, owner=feed-collector, exact links
AGENTS.md + project/DASHBOARD.md        → atlas: 3.0.0 (both, last, together)
```

## 2.1.0 — 2026-12-17

**Issue log + code-pointer verification.**

- **`atlas-issues` (new model-invoked skill, 16th):** append-only
  `project/overview/issue-log.md` records out-of-scope bugs, codebase gaps,
  doc drift, flaky tests, and tech debt found during build or verification;
  triage updates only `Status:` and routes accepted fixes through the normal
  feature-spec/G0 flow. Template `shared/templates/overview/issue-log.md`;
  PackHound runtime appends entries G0-exempt.
- **`atlas-check.py --code-repo <owner/repo>=<path>` / `--code-root <dir>`:**
  statically verifies that code pointers in active `INDEX.md`/`standards.md`/
  contracts/`FEAT-*.md` files resolve against local code checkouts — missing
  paths WARN (ERROR under `--strict`), missing `::symbol`s WARN. Shipped/
  released specs and `_archive/` are skipped; unmapped repos INFO, never fail.
- **"Code is the truth" accuracy rules** (`shared/conventions.md`): docs are
  claims until verified against code; invariants name their enforcing
  module/function; state diagrams use literal status values and name each
  transition's writer; separate *today* from *intent*.

### Upgrading a plan: 2.0.0 → 2.1.0

Small, mostly additive step — apply after the 2.0.0 notes (and any earlier
ones) are done:

1. **Issue log on demand** — create `project/overview/issue-log.md` from
   `templates/overview/issue-log.md` only when the first `ISSUE-NNN` is
   logged; nothing to backfill.
2. **Code-pointer checks** — optional: if code repos are checked out locally,
   record the mapping and start passing `--code-repo <owner/repo>=<path>` (or
   `--code-root <dir>`) to `atlas-check.py`; unmapped repos never fail.
3. **Accuracy rules** — no file moves; apply the "code is the truth" wording
  to specs and invariants going forward.
4. If upgrading further, continue to the next release without stamping;
   otherwise validate and stamp both files per the upgrade protocol.

## 2.0.0 — 2026-12-15

**Multi-skill restructure.** The single `SKILL.md` monolith is replaced by 15
composable skills split by invocation mode (8 user-invoked `/atlas-*`, 7
model-invoked), backed by one `shared/` core and validated by
`scripts/check-frontmatter.py` + `scripts/atlas-check.py`.

- **New files:** `project/MVP.md` (Sharp Frontier, Fog of War, Estimate
  Headroom), `project/baseline.md` (brownfield), `project/decisions/`
  (project-level DRs), `project/overview/out-of-scope.md`, `project/handoffs/`,
  `sessions/atlas-feedback.md`.
- **Decisions:** canonical `DR-NNN-<slug>.md` (legacy `DR-NNN.md` tolerated);
  new `commitment: directional | committed` frontmatter.
- **Ownership:** Atlas `TASKS.md` is pre-build planning only; `FEAT-NNN` specs
  carry a mechanical `Delivery:` line; coding tasks live only in the downstream
  dev tracker (no more TASKS.md mirroring).
- **Gates:** pre-implementation standards & cross-system contracts warning
  (`project/standards/coding-standards.md`, `domains/software/contracts.md`).
- **CURRENT_STATE.md:** hard 60-line snapshot cap.
- **PackHound:** `bundle-skills.sh --target packhound` strips `triggers: [user]`
  for autonomous invocation; new `shared/hosts/packhound.md` adapter;
  vendored bundles are read-only with a gated `atlas-upstream` feedback loop.
- **Retired/folded into skills:** `orchestrator`, `scope-check`, `session-log`,
  `sync-tasks`, `traceability`, root `SKILL.md`, `references/`, `templates/`.

### Upgrading a plan: 1.x → 2.0.0

(These steps used to live in the audit skill's "guided migration"; they moved
here when the per-release runbook centralised in this changelog — audit now
only reports version mismatches.)

1. **Research path** — `git mv project/conception/research project/research`
   (if `project/research` already exists, move the contents instead — never
   nest it inside itself) and repoint links (`project/research/` is the
   pre-system home now).
2. **DR filenames** — rename `DR-NNN.md` → `DR-NNN-<slug>.md` (canonical
   slug); update inbound links and the `DECISIONS.md` rows.
3. **DR frontmatter** — add `commitment: directional | committed` to every DR
   (pre-system leanings are `directional`).
4. **On-demand files** — create `project/MVP.md` and
   `project/overview/out-of-scope.md` only when first needed.
5. **FEAT mirrors** — remove mirrored `FEAT-NNN` rows from `TASKS.md`; coding
   tasks live in the dev tracker, the spec's `Delivery:` line is the only
   write-back.
6. If upgrading further, continue to the next release without stamping;
   otherwise validate and stamp both files per the upgrade protocol.

## 1.7.0 — 2026-11-25

Found dogfooding PackHound (after studying Matt Pocock's skills,
github.com/mattpocock/skills, MIT, `6f7f783`): one-question-at-a-time
interviews left decisions implicit and asked the user for facts the agent
could look up; the glossary existed only as a name; feature specs had no
place for test seams, out-of-scope or the agreed implementation shape; every
choice got a DR with no sense of how much it needed; and coding standards
had no home in the plan.

- **Interview** (new `../_atlas/interview.md`): onboarding and every
  plan change question the user in rounds over a design tree's frontier,
  numbered, each with a recommended answer that "yes" accepts; facts are
  looked up (or delegated), decisions are asked; the session ends on a
  confirmed shared understanding and the write-up happens in the same
  session. Onboarding and `SKILL.md` point to it.
- **Glossary** (new `../_atlas/templates/glossary.md`; `conventions.md` → "Glossary"):
  format (term, one or two sentences, `_Avoid_`, bold cross-references, no
  implementation details) and the discipline of challenging and sharpening
  terms during interviews.
- **DR bar** (`agents/decision-record.md` → "The bar"): hard to reverse,
  surprising without context, a real trade-off. All three: a full DR; one or
  two: a short DR; none: no DR, a note in the task or spec.
- **Standards** (`conventions.md` → "Standards"; software pack
  `../_atlas/domains/software/templates/coding-standards.md`): `project/standards/` in the plan, created
  on demand; systems may tighten, never relax; a "Checked" section lists the
  machine-checked rules.
- **Feature spec** (software pack template): Out of scope, Implementation
  decisions, Testing decisions (test seams), Context pointers, Merge Danger
  (initial); a longer user-story list.

## 1.6.0 — 2026-11-22

Found dogfooding PackHound: apps split across several repos (frontend,
backend, services) had no place in the plan to say which repo holds which
system, and nothing prompted the question of when a new repo is warranted.

- **Repos** (software pack, new `../_atlas/domains/software/repos.md`):
  a dedicated plan repo per project; `repo:` frontmatter on each system
  INDEX.md and a **Repo** column on the dashboard Systems table, maintained
  inline and checked by audit; repo-emergence criteria — the agent
  recommends a new repo, the user confirms, recorded as a DR.

## 1.5.2 — 2026-11-14

Found dogfooding PackHound: the agent referred to artifacts by bare ID in chat
("050–054 now, or discuss OQ-004"), leaving the user to work out what each
was, which system it belonged to and where that system stood.

- **Presentation** (`SKILL.md`): every artifact reference in chat states its
  type, owner (system / sub-system / workstream) and the owner's current
  phase — never a bare ID.

## 1.5.1 — 2026-11-14

Found dogfooding PackHound: a "choose the tracker" workstream was created at
project level next to the tracker-integration system it fed — the skill's own
canonical project-level example was "choose a PM tool" — so the system's
research and DRs lived outside it; spike records and spike code looked
duplicated.

- **Placement test for workstreams** (`workstreams.md` → "Where workstreams
  live"; referenced from onboarding, orchestrator, system-lifecycle): a
  decision a system is built around is that system's **research goal**, not a
  workstream; if big enough to be its own process it is **nested** under that
  system; project-level only for whole-project / multi-system / no-system
  processes. Propose moving a project-level workstream when a system it feeds
  appears. "Choose a PM tool" examples requalified ("…when nothing will be
  built around it"); the onboarding tree now shows a nested workstream.
- **Research precedence** (`research.md`, `conventions.md`,
  `system-lifecycle.md`): the owner of the research goal is the home.
- **System INDEX template:** Boundaries hint — don't delegate a built-around
  decision to a workstream.
- **Spikes** (`spikes.md`): in-repo path is `<system>/spikes/<name>/code/`;
  exactly one `results.md` per spike (in the plan), raw evidence in the code
  folder is `FINDINGS.md`/`logs/`; external code folder should not mirror the
  plan's `spikes/` name; cross-list spikes that inform another system.
- **Audit check 17** also flags misplaced project-level workstreams and
  un-cross-listed informing spikes.
- **Fix:** `../_atlas/templates/overview/TASKS.md` mirror links pointed at
  `../project/...` (wrong from `project/overview/`); now `../systems/…`,
  `../workstreams/…`.
- Example project: `hosting-options` now states its goal and why it is
  project-level.

## 1.5.0 — 2026-11-14

Found dogfooding PackHound (A-011): a system sat in `research` for days after
its gate was met, and the agent never suggested advancing — gate rules were
never in context unless the user said "advance", and research had no defined
finish line.

- **Research goals (new concept).** Every research stream starts with the
  decision it exists to make — "we are researching to decide …" — recorded as
  `RG-XXX` in the system INDEX ("Research goals" table, new in the template)
  or the workstream INDEX ("Goal" line, with `feeds: <system>`). A DR answers
  a goal. The research gate (software + general packs) is now "every goal
  answered or dropped". `research.md` → "Research goals".
- **Propose advancing — don't wait to be asked.** New section in both
  `phases.md` files; `Advance` in `SKILL.md` reframed like `Decide`. Triggers:
  a DR answers the last goal, a feeding workstream/spike concludes, a
  later-phase artifact lands (phase lag), resume and end of session. Skipping a
  phase requires naming the skipped gates first.
- **Hooks.** `decision-record.md` (mark goal answered, ask the gate question),
  `workstreams.md` (complete → re-check the fed system's gate), `spikes.md`
  (conclude → re-check gates, list the spike in other systems it informed),
  `system-lifecycle.md` (seed goals at scaffold; propose advance).
- **Gate column** on the dashboard Systems table (template + conventions
  roll-up table); resume checks it; end of session updates it **and now runs
  the audit** (was only stated in `audit.md`).
- **Phase-aligned TASKS templates** (core + software pack) — phase headings.
- **Audit check 5** also reports unticked/missing research goals and phase lag.
- **Upgrading a project:** add the `Gate` column to the dashboard, a
  "Research goals" table to each system in `research`, and goal lines to
  active workstreams (convention change — ask the user first, per
  `governance.md`).

## 1.4.4 — 2026-11-10

- **Doc fix (no convention change).** `system-lifecycle.md` → "Scaffolding a
  system" still told agents to add new systems to `project/systems/INDEX.md`,
  a container index removed in an earlier release and forbidden by
  `conventions.md`. It now says: add the DASHBOARD row, list nested systems in
  the parent's Sub-systems section, and add a system-map node if the map
  exists.

## 1.4.3 — 2026-11-10

- **Doc fixes (no convention changes).** Session-one intro: removed the
  duplicate `5.` "ask" beat and its repeated paragraph, so the script matches
  "five short blocks plus one tree". Replaced stale host enumerations in the
  `SKILL.md` activation prompt and `README.md` with references to the host
  table. `README.md` status and `SKILL.md` "Version" section no longer repeat
  the version number; the `SKILL.md` frontmatter is the single source.

## 1.4.2 — 2026-11-02

- **Orientation tightened to one screen.** The session-one intro script is now
  five short blocks instead of long paragraphs: first-use framing ("As this
  appears to be your first time using Atlas..."), the registry's role, the
  mission anchor, systems/workstreams/decisions in three lines, continuity in
  three, then the 7-file promise and the generic tree. The ask step now handles
  users who answer before being asked (capture the description, move straight
  to placement questions).

## 1.4.1 — 2026-11-02

- **Registry location is now user-confirmed, not assumed.** First onboarding
  asks where the projects registry should live, suggesting the default
  `~/.atlas/projects.md`. A custom path is recorded in the memory pointer so
  future sessions can find it.

## 1.4.0 — 2026-11-02

- **Projects registry** (new, `../_atlas/session-continuity.md`): Atlas keeps a
  lean per-user registry of the projects it maintains — name, path, domain,
  last-worked date, one-line state — at `~/.atlas/projects.md` by default.
  Deliberately outside the skill folder: install directories may be read-only
  or replaced wholesale on marketplace updates, and the registry must survive
  that. Host adapters may override the location (governance capability table
  updated). Rows are added at onboarding finish and refreshed at meaningful
  session ends; rows for vanished folders are marked `missing?`, never deleted.
- **Session-one orientation now runs on genuine first use only.** Onboarding
  reads the registry first; returning users get a one-line welcome-back (naming
  their existing projects) and go straight to the interview.
- **Orientation script de-hyphenated**: the buyer-visible onboarding text no
  longer uses em-dashes (plain punctuation throughout the script beats).

## 1.3.0 — 2026-11-02

- **Onboarding confirms location & git before generating anything.** Two real
  recipient scenarios were previously unhandled: running Atlas inside an
  existing (code) repo — planning files would have littered the source tree —
  and wanting a gitless vault. New `onboarding.md` section: confirm the
  planning-repo location (default cwd; subfolder or other path offered; warn
  when the target already contains an unrelated repo), then confirm git use.
  `git init` + onboarding commit when wanted, reuse an enclosing repo when
  present, and a documented no-git path (`version control: none` in AGENTS.md;
  audits fall back to full passes, freshness via frontmatter `updated:`).
  Quick-start mode updated to match.

## 1.2.0 — 2026-11-02

- **Onboarding now opens with a session-one orientation** (new section in
  `onboarding.md`): a short scripted intro that defines the vocabulary before
  the first question — mission as anchor, systems (things you build, phases
  per domain pack, emerge over time with agent recommend / user confirm),
  workstreams (processes you finish, no gates), decision records, roll-ups,
  session continuity, and the audit's verify-only posture. Includes a generic
  mature-project tree with placeholder identifiers so buyers see what the
  structure grows into. Interview flow unchanged (one question at a time);
  the intro is a single message, not a wall. SKILL.md "Presentation" updated.
  (Motivated by first-run role-play: vocabulary was being explained reactively
  mid-interview instead of introduced up front.)

## 1.1.1 — 2026-11-02

- **Onboarding "Finish" now requires showing the result**, not just confirming
  it happened: the generated file tree (with one-line purposes), the mission
  file content for user confirmation, what was deliberately not created, and
  the recommended next step. SKILL.md "Presentation" section reinforces it.
  (The first-run response is the user's trust signal; a bare "done" isn't.)

## 1.1.0 — 2026-10-26

Marketplace-readiness release (prepared for sale on Agensi). No framework
conventions changed — additive packaging, licensing, and host coverage.

- **License:** replaced MIT with the **Atlas Personal License** — use in
  unlimited projects with any agent; no redistribution, resale, or public
  sharing. Paid distribution requires it.
- **SKILL.md frontmatter:** description retuned for reliable triggering —
  explicit trigger phrases buyers actually say ("plan a project", "project
  roadmap", "track decisions/ADRs", "pick up a project after a break") plus a
  negative trigger ("Do not use for one-off drafts or general Q&A").
- **New: `examples/example-project/`** — a small, internally consistent
  example planning repo ('nightowl', an RSS digest CLI) showing the v1.0.0
  conventions in practice: dashboard scoreboard, one system in design phase
  with a DR and a concluded spike (spec + results), one workstream, the
  overview roll-ups mirrored, a conception research doc, and session files.
  Shows buyers what Atlas output looks like before they run it.
- **New host adapters** (six-capability contract, from vendor docs):
  `hosts/claude-code.md`, `hosts/cursor.md`, `hosts/codex-cli.md`,
  `hosts/gemini-cli.md`, `hosts/openclaw.md` — covering the mainstream
  marketplace agents. OpenClaw gets a first-class scheduled-audit recipe via
  its built-in Automations. SKILL.md host table updated accordingly.
- **Packaging:** `.gitattributes` added (`export-ignore` for dotfiles);
  README documents the release recipe —
  `git archive --format=zip --prefix=atlas/ HEAD -o atlas-<version>.zip`.

Projects onboarded under 1.0.0 need no changes; new adapters and the example
are available going forward.

## 1.0.0 — 2026-10-26

**Breaking.** `project/shared/` replaced by `overview/` + `conception/`;
roll-ups are now maintained **inline** (updated in the same action as their
source); audit becomes a **read-only verifier**. Projects onboarded under 0.x
need a one-time migration (below).

- **BREAKING — `project/shared/` is gone**, split by lifecycle:
  - **`project/overview/`** — permanent cross-project registers & roll-ups:
    (NEW) `TASKS.md` — global task roll-up, a full mirror of every system and
    workstream `TASKS.md`; (NEW) `DECISIONS.md` — index of every Decision
    Record; plus glossary, open-questions, risks, costs, system-map (moved from
    `shared/` unchanged in role).
  - **`project/conception/`** — the pre-system space; `research/` moves here
    from `shared/research/`. Expected to drain as systems emerge and absorb it.
- **Inline maintenance is the new core rule** (SKILL.md principle 4): any
  change to a local register — task tick, DR capture, risk, OQ, cost, system
  frontmatter, relationship edge — is mirrored to its roll-up **in the same
  action**, never deferred. Local registers remain the source of truth;
  roll-ups are redundant, regenerable views.
- **Audit is now a verifier, not a regenerator.** It no longer rebuilds INDEX
  Contents, dashboard rows, or roll-ups, and auto-fixes nothing. It verifies
  that inline discipline held and reports findings with suggested inline
  corrections; it may *offer* user-approved regeneration of a badly drifted
  roll-up via orchestrator. Audit writes only its own records: conflict
  reports (`sessions/conflicts/`) and `.atlas-audit-state`.
- **Decisions get an index and a cheap conflict scan.** `overview/DECISIONS.md`
  is updated at DR-capture time; the pre-DR conflict scan (decision-record
  agent) checks the Active table before a new DR is written. Audit check 16
  becomes the backstop and uses the index as its fast path.
- **Template changes:** new `../_atlas/templates/overview/TASKS.md` and
  `../_atlas/templates/overview/DECISIONS.md`; dashboard Systems table gains a `Tasks
  (open)` column and its comment block switches from "REGENERATED by audit" to
  "updated INLINE, verified by audit"; system/workstream TASKS templates state
  the mirror rule; system INDEX/Risks/Costs/AGENTS templates repointed.
- **Audit checklist:** new check 19 (roll-up integrity — TASKS mirror and
  DECISIONS index vs sources); check 14 now also compares `budget.xlsx` totals
  against `costs.md` (previously promised in the research agent but never
  specified — doc drift fixed); check 17 paths updated to `conception/research/`.
- **session-continuity:** resume now skims `overview/TASKS.md` as the
  actionable "what's next"; end-of-session step 3 becomes *verify the roll-ups
  held* (a spot-check, not a deferred maintenance pass).
- **orchestrator:** index/roll-up regeneration is an explicit, user-approved
  repair (`/orchestrator:rebuild`), replacing the previously dangling
  `/orchestrator:sync` reference.
- **Simplification pass — fewer files, all earning their place:**
  - **Pure-MOC `INDEX.md` files cut** (root, `project/`, `systems/`,
    `workstreams/`, `overview/`, `conception/`, `sessions/`). A bullet list of
    links to files already visible in the folder listing is permanent
    maintenance cost for zero information. System and workstream `INDEX.md`
    stay — they hold real metadata, not links.
  - **Per-system `CHANGELOG.md` cut.** The record lives in git history, DRs,
    and session logs — no third overlapping history to maintain.
  - **`DASHBOARD.md` slimmed to a scoreboard** (Systems / Workstreams /
    Milestones + links). Top Risks, Costs, and Recent Decisions were pure
    mirrors of overview registers — link, don't copy.
  - **Deferred seeds.** Onboarding no longer creates empty files. `glossary`,
    `open-questions`, `risks`, `costs`, `system-map`, and per-system
    `AGENTS.md` are all created on demand; container folders appear with their
    first content. Day one is ~7 files.
- **SKILL.md:** principles restated (inline roll-ups; audit verifies), router
  rows added for the task and decision roll-ups, version 1.0.0.

### Migration (projects onboarded under 0.x)

Apply via the governance "After pulling a skill update" flow:

1. `git mv project/shared project/overview` (if `project/overview` already
   exists, move the contents instead — never nest it inside itself); move
   `overview/research/` to `project/conception/research/`.
2. Repoint `shared/` links to `overview/` (audit check 1 catches stragglers).
3. Delete pure-MOC `INDEX.md` files (root, `project/`, `systems/`,
   `workstreams/`, `overview/`, `conception/`, `sessions/`) and per-system
   `CHANGELOG.md` files (history lives in git).
4. Slim `DASHBOARD.md` to the scoreboard template (drop Top Risks / Costs /
   Recent Decisions sections).
5. Create `overview/TASKS.md` (mirror all local `TASKS.md` contents and counts)
   and `overview/DECISIONS.md` (one row per existing DR) from the new
   templates. Optionally delete any still-empty overview registers — recreate
   on demand.
6. From here on, maintain roll-ups inline (same action as the source change).
7. Stamp `atlas: 1.0.0` in root `AGENTS.md` and the dashboard footer.

## 0.10.0 — 2026-10-26

Software pack gains **spikes**: timeboxed, hands-on experiments that answer
technical questions research alone can't settle. Additive, optional — no changes
to core conventions.

- **New: `../_atlas/domains/software/spikes.md`** — defines the convention.
  Spikes live in a **system-level `spikes/` folder**, separate from `research/`,
  one folder per spike. The **spec/results split** is the core rule: `spec.md`
  (question, hypothesis, success criteria, approach, timebox) is written *before*
  running; `results.md` (verdict vs criteria, measurements, next steps) is
  written at conclusion and is immutable thereafter.
- **Code location is a spec-time user decision**, recorded in spec frontmatter:
  `code_location: in-repo` (code in `spikes/<name>/code/`) or `external`
  (recorded in `code_ref:` — project's code repo or scratch repo).
- **New templates**: `../_atlas/domains/software/templates/spike-spec.md` and
  `../_atlas/domains/software/templates/spike-results.md`.
- **phases.md**: the software design-phase exit gate now names the concrete
  evidence — a concluded `spec.md` + `results.md` per spike for risky components.
- **SKILL.md**: router gains a "Run / conclude a technical spike" row; version
  bumped to 0.10.0.

No backfill needed for existing projects — spikes folders are only created when
a spike is proposed. Projects onboarded under earlier versions may adopt the
convention going forward.

## 0.9.0 — 2026-08-08

Host-agnostic architecture: Atlas now runs under any LLM agent with file access.
All host-specific (Hermes) tooling moved behind a **host adapter** layer. No
planning-framework behaviour changed (file conventions, phases, templates, agent
behaviours are identical).

- **New: `../_atlas/hosts/`** — host adapter files mapping Atlas's generic
  capabilities (loading skill files, memory pointer, scheduled audits,
  delegation, session search, companion skills) to concrete host tools:
  - `hosts/hermes.md` — `skill_view`, `memory()`, `cronjob()` (full recipe),
    `delegate_task`/`tasks`, `session_search`, companion skill table.
  - `hosts/devin.md` — `read` tool, `AGENTS.md` memory pointer, CI/system-cron
    audit recipe, `run_subagent` delegation, available-skills list.
  - `hosts/generic.md` — capability descriptions for any other agent.
- **SKILL.md**: "How to load skill files in Hermes" → "Host environments
  (identify yours first)" with host table; **activation prompt now loads the
  host file as step 2** (before conventions/onboarding); router gains a
  host-file row; "Complementary Hermes skills" → "Complementary skills"
  pointing at host files.
- **README.md**: install instructions for Hermes, Devin (global + project), and
  any other agent; usage flow notes host-file loading; repo tree includes
  `../_atlas/hosts/`; Contributing now lists host adapters alongside domain
  packs; status bumped to 0.9.0.
- **onboarding.md / session-continuity.md**: complementary-skills check, audit
  cadence, and memory pointer now route through the host file.
- **conventions.md**: Hermes mentions → host-agnostic wording.
- **governance.md**: new rule 6 ("host specifics stay in host adapters") and a
  "Creating a host adapter" section defining the six-capability contract every
  host file must answer, plus the `host:` commit prefix.
- **agents/research.md / diagram.md**: `skill_view(...)` calls → "load via the
  host's skill mechanism (see your host file)".
- **agents/orchestrator.md**: `delegate_task`/`tasks` specifics moved to
  `hosts/hermes.md`; generic delegation patterns remain.
- **agents/audit.md**: Hermes `cronjob(...)` wrapper moved to `hosts/hermes.md`;
  the **canonical audit prompt now lives here** (in the audit agent's own spec)
  and all host files reference it rather than duplicating it. Scheduled-audit
  section states host-independent requirements (workdir, skill load, prompt,
  delivery, honesty caveats). Conflict-alert delivery no longer assumes Hermes
  gateways.

Migration note for existing installs: behaviour under Hermes is unchanged —
Hermes sessions just load `../_atlas/hosts/hermes.md` first.

## 0.8.0 — 2026-07-26

Merged `OVERVIEW.md` into `INDEX.md`: a system now has a single entry file.

- **OVERVIEW.md removed.** A system's `INDEX.md` is now its single entry file,
  combining hand-authored identity (frontmatter + Purpose, Boundaries, Origin,
  Sub-systems, Relationships, External Links sections) with an auto-generated
  **Contents** section. `../_atlas/templates/system/OVERVIEW.md` deleted;
  `../_atlas/templates/system/INDEX.md` rewritten as the merged file.
- **System frontmatter.** System `INDEX.md` carries `type: system`,
  `system_type`, `parent`, `status`, `phase`. The dashboard's Systems table
  derives its rows from this frontmatter (was: OVERVIEW sections). `parent:`
  now lives unambiguously in frontmatter.
- **conventions.md**: "INDEX.md — the single entry file" section rewritten
  (three flavours: container MOC, system entry file, light workstream index).
  Directory tree updated (system folders show `INDEX.md`, not `OVERVIEW.md`).
  Frontmatter guidance documents system INDEX fields.
- **audit.md**: checks 3, 4, 15, reconcile, tier-2 trigger, and cron prompt
  updated to read/regenerate system `INDEX.md` frontmatter + Contents (only the
  Contents section is regenerated; authored metadata is left intact). Check 4
  now validates system INDEX frontmatter.
- **system-lifecycle.md**: scaffolding, relating systems, hierarchy creation,
  retiring, and the Workstreams-vs-Systems table updated (OVERVIEW → INDEX).
- **workstreams.md**: "what workstreams DON'T have" and quick-reference table
  reworded (systems have a rich INDEX; workstreams have a light INDEX).
  Provenance line points to the system's INDEX "Origin / informed by" section.
- **../_atlas/templates/system-map.md, ../_atlas/templates/dashboard.md**: OVERVIEW references
  updated to INDEX.
- **Domain packs** (`software`, `general`): phases and system-types docs now
  reference the system `INDEX.md` (phase in frontmatter; relationships in INDEX).
- **README.md**: directory tree shows `INDEX.md` as the system entry file.
  Status bumped to 0.8.0.
- **SKILL.md**: version 0.8.0.

## 0.7.0 — 2026-07-26

Workstreams (project + system level), three-home research model, workstreams
off the system map, audit and template updates.

- **Workstreams at two levels**: project-level (`project/workstreams/`) and
  system-level / nested (`project/systems/<system>/workstreams/`). Same
  structure at both levels. `../_atlas/workstreams.md` adds "Where workstreams
  live" section. `../_atlas/conventions.md` directory tree and workstream
  structure updated. `../_atlas/system-lifecycle.md` notes systems can spawn
  nested workstreams.
- **Research three-home model**: research lives in `<workstream>/research/`,
  `<system>/research/`, or `project/shared/research/` (general / cross-cutting).
  `shared/research/` is **no longer deprecated**. `../_atlas/research.md`,
  `../_atlas/conventions.md`, `../_atlas/onboarding.md`, and
  `../_atlas/workstreams.md` updated.
- **Workstreams off the system map**: workstream nodes and dashed arrows removed
  from `../_atlas/templates/system-map.md`. Provenance recorded in system `OVERVIEW.md`
  ("Origin / informed by" line) instead. `../_atlas/conventions.md` system map
  section updated. `../_atlas/audit.md` check 15 updated (workstream
  dependency bullets removed).
- **Dashboard Workstreams table**: added **Owner** column (project | <system>).
  `../_atlas/templates/dashboard.md` updated. Audit reconcile derives Owner from
  `system:` frontmatter in workstream INDEX.md.
- **Audit updates**: check 17 rewritten to three-way research placement (shared
  vs system vs workstream), judgment-based, report-only. Checks 3/4 and
  reconcile updated to walk `project/systems/**/workstreams/` recursively for
  nested workstreams. Check 15 workstream dependency bullets removed.
- **Workstream INDEX template**: optional `system: <name>` frontmatter for
  nested workstreams. Optional `risks.md` added to artifacts list.
- **Orchestrator**: workstream suggestions now state project- or system-level
  with heuristic.
- **OVERVIEW template**: optional "Origin / informed by" section for workstream
  provenance.
- **Naming/qualification**: nested workstream DRs qualified as
  `system/workstream-name/DR-001` (e.g. `van/cad-design/DR-001`).
- **Optional workstream files**: `open-questions.md` and `risks.md` reuse
  existing `../_atlas/templates/system/` templates (no new template files).
- **README.md**: Systems vs Workstreams concept line added. Directory tree
  updated with `project/workstreams/`, nested `systems/<system>/workstreams/`,
  and `shared/research/`. Status bumped to 0.7.0.
- **SKILL.md**: Version 0.7.0 (already bumped).

## 0.6.1 — 2026-07-26

Open questions shared index, risks shared index, hierarchical system maps,
and tiered audit execution.

- **open-questions.md template**: Rewritten to show both formats: per-system
  file (owns questions in its scope) and shared file (cross-system questions +
  index links to blocking/significant per-system OQs).
- **risks.md templates**: Shared template rewritten to show project-wide risks
  + per-system index (links to high-severity/blocking per-system risks). Per-system
  template updated to mention linking into the shared index.
- **system-map.md template**: Rewritten to cover both top-level (all top-level
  systems as nodes, unrelated neighbours shown as disconnected) and per-system
  maps (shows a parent's sub-systems and their relationships). Unrelated
  neighbours appear as disconnected nodes. Parents marked with `(has sub-systems)`.
  Added explicit Mermaid guidance (system maps are Mermaid diagrams; native arrow
  syntax `-->`/`-.->`/`<-->`). Direction notation standardised on ASCII to match
  Mermaid.
- **OVERVIEW.md template**: Relationships reconcile note now covers hierarchical
  maps (top-level system -> shared map; sub-system -> parent's map). Direction
  notation aligned to ASCII (`->`/`<->`).
- **conventions.md**: New "Open Questions", "Risks", and "System maps" sections
  explaining the per-system and shared index/hierarchy relationships. Updated
  directory layout comment.
- **audit.md**: Check 6 expanded to reconcile shared OQ index. Check 13 expanded
  to reconcile shared risks index. Check 15 expanded to walk per-system maps
  recursively and reconcile hierarchy. New check 17 (research placement): flags
  research docs in the wrong folder (shared research that should be per-system,
  or vice versa). Report-only, suggests the move, does not relocate. Checklist
  restructured into three tiers: tier 1 (always, cheap mechanical checks),
  tier 2 (when OVERVIEWs/system-map/research changed), tier 3 (when DRs changed,
  expensive conflict detection). Cron prompt updated. Merged "Tiered execution"
  and "Incremental reconciliation" into one section.
- **system-lifecycle.md**: "Relating systems" section updated for hierarchical
  maps. "Add artifacts" bullet mentions logging new OQs to both per-system file
  and shared index. "Track risk/cost" bullet mentions linking high-severity risks
  into shared index.
- **../_atlas/templates/system/INDEX.md**: Added system-map.md to optional artifacts.
- **README.md**: Shared file labels updated to note index role.
- **SKILL.md**: Bumped to 0.6.1.

## 0.6.0 — 2026-07-25

Simplified decision model and added decision conflict detection.

- **decision-record.md**: Removed two-tier system (DR + DECISIONS.md). Every
  decision is now a DR file in `<system>/design/decisions/`. No project-wide
  DRs; cross-system decisions go to the most-affected system. Simpler, less
  friction, same format.
- **audit.md**: Added check 16 (decision conflicts). Scans all DRs across
  systems for contradictory claims on the same topic. Creates conflict files
  at `sessions/conflicts/CONFLICT-XXX.md`, alerts via gateways, auto-resolves
  when conflicting DRs are superseded. Includes detection criteria, conflict
  file template, and lifecycle (created/resolved/stale).
- **session-continuity.md**: Resume now checks for open conflict files before
  continuing. End-of-session step 6 checks for decision conflicts created
  during the session.
- **Removed**: `../_atlas/templates/decisions.md`, `../_atlas/templates/system/DECISIONS.md`,
  `project/shared/DECISIONS.md`, `project/shared/decisions/` from all
  directory layouts and scaffolding lists.
- **SKILL.md**: "Decide" verb updated to reflect single-tier DR model.
  Bumped to 0.6.0.
- **README.md**: Updated output tree (removed DECISIONS.md, added
  sessions/conflicts/). Fixed IDE italic formatting. Updated status version.
- **conventions.md**: Removed shared/DR-XXX from naming section. Added
  sessions/conflicts/ to directory layout.
- **onboarding.md**: Removed DECISIONS.md and shared/decisions/ from
  generated structure. Added sessions/conflicts/.

## 0.5.0 — 2026-07-25

Hierarchical systems — a system may contain sub-systems, each with the same
structure (OVERVIEW, research, design, decisions) and its own independent phase.

- **system-lifecycle.md**: Added "Hierarchical systems" section — when to create
  a sub-system (distinct research, own decisions, own phase progression, size),
  how to scaffold (nested `systems/` folder, `parent:` field in OVERVIEW), what
  stays at parent level, depth guidance (2-3 levels). Updated splitting section
  with two options: extract as peer or extract as sub-system.
- **conventions.md**: Updated directory layout to show nested system structure.
  Updated INDEX.md section to mention sub-system children. Updated cross-linking
  and naming sections with sub-system path qualification (e.g. `van/electrical/DR-001`).
- **OVERVIEW.md template**: Added `Parent` field and `Sub-systems` section.
- **system-map.md template**: Added `subgraph` cluster guidance and example for
  grouping sub-systems under their parent in the Mermaid diagram.
- **audit.md**: Updated checks 3, 5, 12, and 15 to handle nested systems
  recursively. Check 15 adds hierarchy consistency (parent field, parent
  Sub-systems section, subgraph clusters match OVERVIEW). Reconcile walks
  recursively; sub-systems name their parent in the dashboard Parent column. Added
  "Conservatism guardrails" section — audit finds and fixes mechanical problems
  only, never refactors/restructures/rewrites/deletes content. Subjective checks
  are report-only. Tightened cron prompt to reinforce report-only conservatism.
- **SKILL.md**: Updated core principle 2 to mention hierarchical systems. Router
  table updated. Bumped to 0.5.0.
- **dashboard.md template**: Added `Parent` column to the Systems table so
  sub-systems name their parent (blank = top-level).
- **orchestrator.md**: "System suggestions" now recommends sub-systems as well as
  top-level systems.
- **onboarding.md**: Added note that hierarchy emerges later, not during
  onboarding.

## 0.4.0 — 2026-07-25

- **SKILL.md**: Added "Diagram" verb to operation vocabulary — creates visual
  diagrams proactively when conversations involve spatial layouts, dimensions,
  system relationships, or structural planning. Added diagram router entry.
  Added excalidraw to the complementary Hermes skills table.
- **diagram.md**: Expanded from stub to full agent spec. Defines 5 proactive
  triggers for suggesting diagrams (spatial layout emerges, system map hits 3+
  systems, DRs with dimensions, research with dimensioned results, phase
  transitions involving physical construction). Includes tool selection priority
  (Excalidraw for spatial/dimensioned drawings, Mermaid for system relationship
  graphs and process flows, architecture-diagram for tech infrastructure) and
  excalidraw workflow.
- **onboarding.md**: Added "Check complementary skills" step — agent checks
  which Hermes skills (obsidian, xlsx, youtube-content, excalidraw, pdf) are
  installed, explains what each adds, and offers to install missing ones.
  Records available skills in root AGENTS.md.

## 0.3.2 — 2026-07-25

- **session-continuity.md**: Added end-of-session step 5 (capture decisions) and
  step 6 (save Hermes memory pointer). Added "Mid-session decision capture"
  section — don't wait for end-of-session, capture as soon as a choice is made.
- **SKILL.md**: Updated "Decide" verb in operation vocabulary to emphasise
  immediate capture ("not later"), not deferred. Added "Staying on-rails"
  section — re-read conventions.md before new task types and re-read router-table
  files when changing verbs, to prevent drift in long sessions.

## 0.3.1 — 2026-07-25

- **governance.md**: Added "After pulling a skill update" section — agent reads
  the changelog after each pull, assesses impact on the current project
  (convention changes vs new guidance vs optional features), reports to the
  user, and applies updates on confirmation or defers to "moving forward only".
  Uses the stamped version in AGENTS.md as the "last reviewed" marker.

## 0.3.0 — 2026-07-25

Complementary Hermes skills integration — Atlas now recommends and documents
how to use obsidian, xlsx, youtube-content, and pdf skills alongside the
framework.

- **SKILL.md**: Added "Complementary Hermes skills" section with a table mapping
  each skill to its Atlas integration point.
- **research.md**: Added YouTube as a research source (step 5 in search
  strategy) — use the `youtube-content` skill to fetch transcripts and cite them
  in research docs. Particularly valuable for practical/build domains.
- **research.md**: Added "Cost tracking — markdown + spreadsheet" section
  defining the two-layer model: `costs.md` as canonical markdown record,
  `budget.xlsx` as living spreadsheet with formulas. Includes sync strategy
  (markdown is canonical, spreadsheet is derived view) and per-system sheet
  approach to avoid multi-file sync problems.
- **conventions.md**: Added `budget.xlsx` to the directory layout (optional).
  Added Obsidian section documenting that Atlas wikis are Obsidian-optimised and
  how to use the `obsidian` skill for vault interaction.

## 0.2.0 — 2026-07-25

Hermes integration improvements — surfaced from real usage test-driving the
framework on the VanV2 project.

- **SKILL.md**: Added "How to load skill files in Hermes" section with
  `skill_view(file_path=...)` guidance for on-demand reference loading.
- **session-continuity.md**: Added "Hermes memory pointer" — save a compact
  project signpost to Hermes persistent memory so fresh sessions know the project
  exists before the skill loads. Added "Recalling past sessions" — use
  `session_search` as a fast path to conversation context before reading daily
  logs.
- **orchestrator.md**: Added "Hermes delegate_task patterns" — when to delegate
  vs do inline, parallel batch research, audit delegation, and what context to
  pass to subagents.
- **research.md**: Expanded from stub to full agent spec. Added research
  methodology (when to delegate vs inline, search strategy, handling conflicting
  sources, structuring research docs for scannability) and cost research guidance
  (pricing as first-class output, confidence levels on estimates).
- **audit.md**: Fixed cron guidance — delivery target should match user's
  configured gateway (not hardcoded to telegram), documented `deliver="local"`
  for CLI-only sessions, and added `attach_to_session=true` for conversational
  audit follow-up.
- **general/phases.md**: Added "Phases are not strictly linear" section —
  acknowledges iterative/overlapping phases common in physical builds, phase
  regression is normal, research never fully stops.
- **onboarding.md**: Added "Research before system scaffolding" — blesses the
  pattern of doing general research in `shared/research/` before any system
  exists. Added Hermes memory pointer to the finish step.

## 0.1.0 — 2026-07-25

Initial release. Minimal-but-complete framework (*prove before scaling*).

- Router `SKILL.md` with activation prompt and planning-verb vocabulary.
- Core guides: `../_atlas/conventions.md`, `../_atlas/onboarding.md`,
  `../_atlas/system-lifecycle.md`, `../_atlas/session-continuity.md`,
  `../_atlas/governance.md`.
- Generic agents: `orchestrator`, `session-log`, `decision-record`, `audit`
  (fully specified); `research`, `diagram`, `scope-check` (stubs, grow as needed).
- Domain packs: `software` (SDLC phases, system types, templates, traceability +
  sync-tasks agents) and `general` (plan → research → design → execute → review).
- Templates: generic system-folder scaffold (incl. `risks.md` + `costs.md`) and
  top-level templates (mission, decision-record, decisions, open-questions, risks,
  costs, session-log, dashboard).
- Costs & risks are core canon: optional/emergent registers at project level and
  optionally per-system, rolled up to the dashboard by `audit`.
- Inter-system relationships are core canon: `project/shared/system-map.md`
  (Mermaid graph + relationship register) is the source of truth, mirrored by a
  `Relationships` section in each `OVERVIEW.md` and reconciled by `audit`
  (check 15). Relationship types are domain-pack-defined; interface contracts are
  optional and deferred until an edge needs one.
- Audit hardening: conflict pre-flight halt, git-derived freshness, git-diff
  incremental reconciliation, context-budget cold start + weekly roll-up.
