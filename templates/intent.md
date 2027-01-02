---
id: INTENT-000            # Add a letter for a child, for example INTENT-012A
title:
status: draft             # draft, approved, rejected, superseded
requested_by:             # Copy from the intake
owner:                    # The PM who is accountable for the outcome
approver:                 # The person who decides
intake: INTAKE-000        # A child uses the parent's intake
parent_id:                # Children only
children: []              # Parents only, for example [INTENT-012A, INTENT-012B]
phase:                    # Children only: 1 ships first, then 2, and so on
---

# Intent: <title>

<!--
An intent says what should change and why. It does not say how to build it.
Keep it to one or two pages. Delete these comments as you fill in each section.
-->

## Problem

<!-- Start with a short quote from "In the requester's words" in the intake. Then explain who has the problem, how often it happens and what it costs them. Link to the evidence. -->

## Proposed outcome

<!-- What will be true when this is done? Restate the metric, baseline and target from the intake, and any supporting measures. A child states the part of the target that it contributes. -->

## Affected users and systems

<!-- Which personas, teams, products and integrations will notice the change? -->

## Constraints

<!-- Which dates, policies, contracts or technical limits must the solution respect? -->

## Customer validation

<!--
Show that customers reacted to a prototype before the spec is written. A child may point to the parent's validation if it covers the child's scope.
Keep names, recordings and other personal data outside git, and link to them.
-->

- **Prototype:** <!-- link -->
- **Who saw it:** <!-- number of people and their roles or segments -->
- **What they did and said:** <!-- the findings that matter, including the unfavorable ones -->
- **What changed as a result:** <!-- or why nothing changed -->

## Out of scope

<!-- What did the requester ask for, or what might a reader expect, that this intent leaves out or reduces? Give the reason for each. -->

## Child intents

<!-- Parents only. Delete this section otherwise. Each child should be able to ship on its own. -->

| Phase | ID | Scope | Depends on |
| --- | --- | --- | --- |
| 1 | INTENT-000A | | |

## Open questions

<!-- The spec must answer each question or carry it forward. -->

| # | Question | Who can answer it |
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
