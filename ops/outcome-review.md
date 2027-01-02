---
spec: SPEC-000
intake: INTAKE-000
owner:
launched_on:              # YYYY-MM-DD
outcome_period:           # From the intake
review_date:              # The launch date plus the outcome period
result:                   # met, not_met, not_measurable
---

# Outcome review: <title>

<!--
Starter template. Save a copy next to the spec as outcome-review.md.
Hold the review on the planned date, even if the result looks obvious. A review that is only held for successes proves nothing.
-->

## Result

<!-- Copy the metric, baseline and target from the intake, and add a row for each supporting measure. The result depends on the first row. Do not change the target after the fact. -->

| Success metric | Baseline | Target | Actual | Data source |
| --- | --- | --- | --- | --- |
| | | | | <!-- link to the dashboard or query --> |

<!-- "met" means that the actual number reached the target. Progress that falls short is "not_met", and you can describe it below. The outcome hit rate counts only "met". -->

## Guardrail metrics

| Metric | Alert threshold | Worst value in the period | Crossed? | Signal intent |
| --- | --- | --- | --- | --- |
| | | | | |

## What explains the result?

- **What the feature contributed:** <!-- and how you know -->
- **What else could explain it:** <!-- for example a season, a price change or another launch -->
- **What surprised us:**

## Decision

<!-- Choose one, and give the reason. -->

- [ ] Keep it as it is.
- [ ] Improve it with a follow-up intent: <!-- INTENT-000 -->
- [ ] Open a new intake for a different problem that this uncovered: <!-- INTAKE-000 -->
- [ ] Remove it.

**Decided by:** <!-- role and date -->

## What the next intake should learn from this

<!-- Was the business case right? Was the target realistic? One or two sentences are enough. -->
