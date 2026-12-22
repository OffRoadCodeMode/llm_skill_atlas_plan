---
title: Spike results — <name>
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: spike-results
status: fresh
verdict: supports | refutes | inconclusive
related_spec: spec.md
mission_link: <how this spike serves mission.md>
---

# Spike results — <name>

Written when the spike concludes. Immutable once concluded — if findings are
later invalidated, capture that in a DR rather than editing this file.
Write for the next reader: this doc stands alone — what was tried, measured,
and learned — while raw evidence (logs, data) stays with the code
(`../_atlas/conventions.md` → "Write for the next reader").

## Verdict
[One line: hypothesis supported / refuted / inconclusive, against the spec's
success criteria.]

## Outcome vs success criteria

| Criterion (from spec) | Measured result | Met? |
|-----------------------|-----------------|------|
| | | |

## Findings
[What was learned — numbers, measurements, behaviour observed. Facts first,
interpretation second. Mark any result that couldn't be reproduced.]

## Surprises / new risks
[Anything unexpected. New risks go into the system's risks.md.]

## Reproduce
[How to re-run: where the code is (see `code_location` in spec.md) and the
commands / dataset used.]

## Next steps
[The decision this enables — **capture it as a DR now** if a choice follows.
Follow-up spike? Requirement or design doc to update?]

## Links
- Spec: [spec.md](spec.md)
- Decision recorded: [DR-XXX]
- Informs: [requirement / design doc]
- Belongs to: [system]
