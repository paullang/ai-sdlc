---
name: review-operational-readiness
description: Reviews a product spec to confirm that the team can release, monitor, support and turn off a feature safely. Use for every spec, or when review-considerations selects the operational-readiness review.
---

# Operational readiness review

## When this applies

Use this review for every spec. It checks that the team can run the feature after launch, and not only build it.

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- How would we notice a problem before a customer reports it?
- Who responds, and at what hours?
- How do we turn the feature off, and what happens to work in progress?
- What does the support team need to know on the first day?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. Plan a way to turn off or roll back the feature without a new release.
2. Set alert thresholds and name the people who respond before launch.
3. Release to a small group first, or explain in the spec why that is not possible.
4. Write a runbook for the most likely failures.
5. Give the support team guidance before the first customer uses the feature.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| A feature that cannot be turned off or rolled back | Operations lead and engineering lead |
| An alert with no named responder | Operations lead |
| New questions or tasks for the support team | Support lead |

## Ownership

- **Owner:** Operations lead (placeholder role)
- **Source of truth:** `<link to the release and incident process>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
