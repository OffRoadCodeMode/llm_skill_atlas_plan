---
title: Contract — <name>
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: design
status: fresh
producer: <system>
consumers: [<system>]
confidence: medium
mission_link: <how this integration serves mission.md>
---

# Contract — <name>

> Lives in `<producer>/design/concept/contracts/<name>.md` while being
> worked; on approval the accepted pieces publish into
> `<producer>/design/<version>/contracts/` with a baseline — this source
> stays in `concept/contracts/` (`../_atlas/design-baselines.md`). Linked from both
> producer and consumer `INDEX.md` and the `system-map.md` edge.
> Formal spec (OpenAPI / Protobuf / JSON Schema) may replace or accompany
> this doc — link it under "Spec".

## Purpose
[What this interface is for, in one paragraph.]

## Parties
- **Producer:** <system> (owns the data / serves the contract)
- **Consumers:** <systems>

## Transport & pattern
[sync API (REST/gRPC/…) | async event stream | shared data | library —
traces to the DR that chose it: DR-NNN]

## Spec
[Link to OpenAPI/Protobuf/JSON Schema file, or the schema inline.]

## Semantics
- **Idempotency:** [which ops are idempotent; dedup keys]
- **Errors:** [error shape, retry policy, poison-message handling]
- **Auth/isolation:** [who may call; trust boundary crossed?]

## Versioning & compatibility
[Compatibility policy. Breaking changes require a DR + consumer alignment —
see `../_atlas/domains/software/contracts.md` §4.]

## Links
- Decisions: [DR-NNN]
- Features: [FEAT-NNN]
