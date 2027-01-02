---
id: INTAKE-000
title:
status: submitted         # submitted, parked, approved, declined. Submitted and parked are open.
requested_by:             # The role or team that has the problem
source:                   # Link to the request, if there is one
submitter:                # The PM who writes this intake and answers for it
approver:
submitted_on:             # YYYY-MM-DD

# Measurable outcome. All four are required.
outcome_metric:           # For example: median days to approve an invoice
outcome_baseline:         # Today's number, with its unit. Use 0 for something new.
outcome_target:           # The number you commit to, with its unit
outcome_period:           # How long after launch to compare the result with the target, for example: 90 days

# Scored attributes. context/rubric.yaml lists the questions and the allowed values.
strategic_alignment:
business_value:
customer_reach:
evidence:
urgency:
effort:

# Unscored attributes. Answer yes, no or unknown. They decide which reviews the spec needs.
customer_facing:
personal_data:
moves_money:
credit_or_settlement_exposure:
regulated_activity:
changes_terms_or_pricing:
uses_ai_model:
new_third_party:
architecture_change:
high_volume_or_low_latency:
needs_other_teams:

# Written once by "score.py --approve". Leave both blank, and never edit them afterward.
score_at_approval:
rubric_version_at_approval:
---

# Intake: <title>

<!--
Run "python scripts/score.py <path to this file>" to check and score the intake.
It will not produce a score until the business case and the measurable outcome are filled in.
Do not write the score in this file. Current scores are in backlog.csv.
-->

## In the requester's words

<!-- Copy the original message from the request without rewriting it. Replace customer names and personal data with [removed]. Write "None" if the idea is the PM's own. -->

## Problem

<!-- Who has the problem, and what happens today? Describe the problem, not a solution. -->

## Business case

<!-- Required. What is it worth to solve this, and how did you work that out? Show the numbers and the assumptions. Include what happens if you do nothing. -->

## Measurable outcome

<!-- Explain the numbers in the frontmatter. How is the metric measured, where does the baseline come from, and why is the target realistic? -->

**Supporting measures**

<!-- One or two other numbers that matter, such as speed or quality. The intent and the spec carry them forward. Delete this table if there are none. -->

| Measure | Today | Target | Where the numbers come from |
| --- | --- | --- | --- |
| | | | |

## Evidence

<!-- Link to research, data, support cases or requests. Keep customer names and personal data outside git. -->

## Known constraints and deadlines

<!-- Which dates, contracts or policies apply? Write "None known" if there are none. -->

## Decision

<!--
Fill this in when the approver decides. They can merge the pull request themselves, or someone can record the decision for them.
If someone else records it, the link is required.
Write approved, parked or declined. Explain any decision that differs from the score.
-->

- **Decision:**
- **Decided by:** <!-- the approver's role -->
- **Date:** <!-- YYYY-MM-DD -->
- **Reason:**
- **Conditions:** <!-- What must be true before the next stage, and any limit, such as "discovery only". Name who can answer each one. Write "None" if there are none. -->
- **Recorded by:** <!-- "The approver", or the role of the person who recorded it -->
- **Where they decided:** <!-- Link to the email, message or meeting notes -->
