# Cross-system contracts & communication patterns (software pack)

Practical guide for documenting *how systems talk* before anyone builds.
Everything here feeds the pre-implementation gate (`phases.md` →
"Pre-implementation gate") and `atlas-handoff`'s readiness check.

## 1. Choose the patterns deliberately (and DR them)

For every edge between two systems, decide and record:

- **Sync API vs. async/event-driven** — a direct call (REST/gRPC) couples
  availability and latency; events decouple but add ordering/dedup concerns.
  State which, and why (DR).
- **Domain boundaries** — what each system owns conceptually; an edge that
  reaches inside another system's internals is a smell, not a contract.
- **Single data ownership** — every entity has exactly one system of record.
  Other systems read via contract or hold derived copies; two writers for one
  entity is a design bug.
- **Idempotency & retries** — which operations are idempotent, what the retry
  and dedup policy is, how poison messages/failures surface.
- **Auth & isolation boundaries** — who may call whom (service identity,
  scopes), and which edges cross a security/trust boundary (needs its own DR).

These choices are almost always DR-worthy (hard to reverse, architectural).

## 2. Contract artifacts

A **contract** is a named artifact describing one interface:

- Location: `<sys>/design/concept/contracts/<name>.md` while being worked
  (the *producing* system owns it); an approved contract publishes the
  accepted pieces into `<sys>/design/<version>/contracts/` with its baseline
  while the source stays in `concept/contracts/` (`../../design-baselines.md`). A formal spec file — OpenAPI, Protobuf,
  JSON Schema — committed in the owning system's folder or code repo may
  replace or accompany it, linked from the plan.
- Template: `templates/contract.md`.
- **Link it from both sides**: producer `INDEX.md` (Contents/Relationships)
  and consumer `INDEX.md` Relationships, plus a `system-map.md` edge that
  names the contract (`api` / `event-stream` / `shared-data`).
- Contents: purpose, producer/consumer, transport, schema or shape, error
  semantics, idempotency, versioning/compatibility policy, DRs.

## 3. Contract-first sequencing across repos

When a feature spans repos, sequence contract-first:

1. `FEAT-A` — producer/API feature in repo 1 (contract + server side).
2. `FEAT-B` — consumer/UI feature in repo 2, with
   `depends_on: [FEAT-A]` in its frontmatter and `repo:` naming its repo.

The contract artifact is the seam that lets `FEAT-B` be specced and tested
before `FEAT-A` ships. `atlas-handoff`'s readiness check verifies
`depends_on:` and `repo:` are set on cross-repo features.

## 4. Breaking-change rule

A change that breaks an existing contract **requires a DR** (surprising,
hard to reverse) **and explicit consumer alignment** — every consuming
system's feature specs/tasks are updated to name the new contract version
before the breaking change ships. Never silently edit a contract artifact
that other systems depend on; bump/version it instead.
