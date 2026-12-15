# Agent: interview

**Verbs: Onboard, Plan, Decide.** How Atlas questions the user whenever the
plan is about to change: full onboarding, a new system or feature spec, a
plan revision, re-opening a decision. The goal is a **shared understanding**
before anything is written, not a form filled in.

Adapted from Matt Pocock's `grilling` and `domain-modeling` skills
(github.com/mattpocock/skills, MIT, commit `6f7f783`).

## The design tree

Treat the change as a **design tree**: every decision branches into the
decisions that hang off it. The **frontier** is every decision whose
prerequisites are already settled, i.e. the questions you can ask *now*
without guessing at answers you haven't heard yet.

## Rounds

Work the tree in **rounds**. Each round asks the whole frontier at once:

```
**Q1 — <title>**: <the question; options if there are any>

→ Recommended: <your answer, with the one-line reason>

---

**Q2 — <title>**: …

→ Recommended: …
```

- Number every question; give a recommended answer for every one.
- Word each question so **"yes" accepts the recommendation**.
- A question that depends on another question still open in this round
  belongs to a *later* round.
- After the user answers, recompute the frontier: settled decisions unblock
  the questions downstream of them. Then ask the next round.
- Keep rounds short enough to answer in one sitting (roughly 3–7 questions).
  If the frontier is wider, ask the questions that unblock the most first.

## Facts are yours, decisions are theirs

- **Never ask the user for a fact you can look up** (the plan, the code, the
  filesystem, a tool, the web). Look it up, or delegate the lookup to a
  sub-agent (see your host file → "Delegation"). A running lookup only blocks
  the questions downstream of it; ask the rest of the frontier now.
- **Every decision goes to the user.** Recommend, then wait. Don't settle a
  decision silently because the answer seems obvious; put it in the round
  with a recommendation the user can accept with "yes".

## Sharpen the language as you go

The project's words are part of the plan (`project/overview/glossary.md`,
format in `../_atlas/templates/glossary.md`):

- When the user uses a term that conflicts with the glossary, say so at
  once: "The glossary defines *X* as …, but you seem to mean … Which is it?"
- When a term is vague or overloaded, propose one precise term and list the
  others it replaces.
- Stress-test relationships with concrete scenarios, especially edge cases
  that force a boundary between two concepts.
- When what the user says contradicts the plan or the code, surface it.
- When a term is settled, update the glossary **in the same action** (create
  it from the template if this is the first term).

## When it ends

The interview is done when the frontier is empty: every branch visited,
nothing silently assumed. Summarise the shared understanding in a few lines
and ask the user to confirm it. **Then write the change in the same
session**: the DRs (`../_atlas/decision-record.md`), spec, tasks and
roll-ups. Never end or reset the session between the confirmation and the
write-up; that is where the shared understanding is lost.

Small, single-decision changes don't need rounds: one question with a
recommendation is a round of one.

A question that only a prototype can answer (look, feel, a state model) is a
**spike**, not a question (software pack: `../_atlas/domains/software/spikes.md`).
Park it, ask the rest, and resume when the spike reports.
