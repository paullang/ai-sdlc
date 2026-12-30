---
name: review-analytics-instrumentation
description: Reviews a product spec to confirm that the success metric and guardrail metrics can be measured from launch. Use for every spec, or when review-considerations selects the analytics-instrumentation review.
---

# Analytics and instrumentation review

## When this applies

Use this review for every spec. It checks that the outcome promised in the intake can be measured.

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- Which events or records show that the success metric has moved?
- Will the result be measured in the same way as the baseline?
- Which guardrail metrics could get worse, and where does their data come from?
- Who will look at the numbers, and how often?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. Include at least one acceptance criterion confirming that the instrumentation events fire.
2. Use the same definition for the success metric as the baseline used.
3. Give each guardrail metric a data source and an alert threshold before launch.
4. Follow the naming convention for events, and keep personal data out of them.
5. Test the events outside production before launch.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| A success metric that nobody can measure today | Analytics lead, and the intake approver |
| A baseline and a target that use different definitions | Analytics lead |
| A guardrail metric with no threshold or no responder | Analytics lead and operations lead |

## Ownership

- **Owner:** Analytics lead (placeholder role)
- **Source of truth:** `<link to the event naming convention and tracking plan>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
