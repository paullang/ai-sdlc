---
name: review-cost
description: Reviews a product spec for running costs such as cloud usage, vendor fees, AI model usage and manual work. Use when a product feature adds infrastructure, a vendor or an AI model, or when review-considerations selects the cost review. This is not for reporting on an AI assistant's own usage.
---

# Cost review

## When this applies

Use this review when a feature adds a cost that continues after launch, such as infrastructure, vendor fees, AI model usage or manual handling.

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- What new costs start at launch, and which of them grow with usage?
- What does one transaction, document or user cost to serve?
- How much manual work does the feature create?
- Whose budget pays for it?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. Estimate the monthly cost at launch and at the target volume, and show the assumptions.
2. Set a limit or an alert on every cost that grows with usage.
3. Compare the cost per unit with the value in the business case.
4. Name a budget owner for each new cost.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| Usage-based cost with no limit or alert | Finance partner and engineering lead |
| Running costs that the business case left out | Finance partner, and the intake approver |
| A cost with no budget owner | Finance partner |

## Ownership

- **Owner:** Finance partner (placeholder role)
- **Source of truth:** `<link to the budget and spending policy>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
