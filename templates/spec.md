---
id: SPEC-000              # Same number and letter as the intent
title:
status: draft             # draft, approved, superseded
owner:
approver:
intent: INTENT-000
framework_version:        # The ai-sdlc release whose skills helped to draft this spec
---

# Spec: <title>

<!--
A spec says what the solution must do, in enough detail that engineering can plan it and anyone can test it.
Write one spec for each intent that will be built. A parent intent does not need its own spec.
-->

## Summary

<!-- Two or three sentences that a new reader can follow without opening the intent. -->

## Requirements

<!-- Describe behavior, not implementation. Number each requirement so the acceptance criteria can refer to it. -->

- **R-1:**
- **R-2:**

## Acceptance criteria

<!--
Rules for IDs:
- IDs are permanent. Never renumber or reuse one after the spec is approved.
- If a criterion is dropped, keep its row and write "Withdrawn" with the reason.
- Outside this file, write the full reference: SPEC-000 AC-1.

At least one criterion must confirm that the instrumentation events fire. The row marked "Required" below covers this. Give it real event names.
-->

| ID | Criterion (given, when, then) | Covers | How it is checked |
| --- | --- | --- | --- |
| AC-1 | Given , when , then . | R-1 | Automated test |
| AC-2 | Given , when , then . | R-2 | UAT |
| AC-3 | Required: given a user completes `<action>`, when the action succeeds, then the event `<event_name>` is recorded once with `<properties>`. | Measurement | Automated test |

## Systems affected

<!--
Which existing systems does this touch? Take them from context/systems.md.
Describe what each one does today, and leave the design to the plan. If there is no code yet, write "No existing systems".
Engineering adds a link to each plan once it exists.
-->

| System | Owner | What exists today that this must fit into | Code read at | Plan |
| --- | --- | --- | --- | --- |
| | | | <!-- repo and commit SHA, or "Not read" --> | |

## Considerations

<!--
The review-considerations skill fills in this section from the intake attributes. Include a row for each review that applies.
A skill gives advice. The named owner makes the decision.
-->

| Review | Finding | What the spec does about it | Owner consulted | Status |
| --- | --- | --- | --- | --- |
| | | <!-- an R or AC ID, or the reason no change is needed --> | | <!-- open, resolved, accepted risk --> |

**Reviews that do not apply, and why:**

## Measurement

<!-- Copy the success metric from the intake without changing it, and add a row for each supporting measure. If the target has to change, change the intake first and get it approved. -->

**Success metric**

| Metric | Baseline | Target | Data source |
| --- | --- | --- | --- |
| | | | |

**Guardrail metrics**

<!-- What must not get worse while the success metric improves? Set each threshold before launch. Crossing one opens a signal intent. -->

| Metric | Normal range | Alert threshold | Who responds |
| --- | --- | --- | --- |
| | | | |

**Outcome period:** <!-- From the intake, for example 90 days after launch -->

**Outcome review date:** <!-- Leave blank until launch. Then add the outcome period to the launch date, and write it as YYYY-MM-DD. -->

**Outcome review owner:**

## Out of scope

<!-- What will this spec not deliver? -->

## Open questions

<!-- List every question from the intent. Answer it here, or carry it forward with an owner and a date. -->

| # | Question | Answer, or owner and due date |
| --- | --- | --- |
| Q-1 | | |

## Decision

<!--
Fill this in when the approver decides. They can merge the pull request themselves, or someone can record the decision for them.
If someone else records it, the link is required.
-->

- **Decision:**
- **Decided by:** <!-- the approver's role -->
- **Date:** <!-- YYYY-MM-DD -->
- **Reason:**
- **Conditions:** <!-- What must be true before the next stage, and any limit, such as "discovery only". Name who can answer each one. Write "None" if there are none. -->
- **Recorded by:** <!-- "The approver", or the role of the person who recorded it -->
- **Where they decided:** <!-- Link to the email, message or meeting notes -->
