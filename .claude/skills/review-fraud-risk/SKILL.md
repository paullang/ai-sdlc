---
name: review-fraud-risk
description: Reviews a product spec for ways that outsiders, customers or employees could misuse a feature for gain. Use when a feature moves money, changes payment or bank details, offers credits or incentives, or when review-considerations selects the fraud-risk review.
---

# Fraud risk review

## When this applies

Use this review when a feature moves money, changes where money goes, or gives away anything of value, such as credits or incentives.

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- How could someone profit from misusing this? Consider outsiders, customers and employees.
- How quickly does money leave, and can it be recovered?
- Who can change payment or bank details, and how is the change checked?
- Which signals would show that misuse has started?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. Name the three most likely kinds of misuse, and the control for each one.
2. Confirm a change to payment or bank details through a second, trusted channel.
3. Do not let one person both create and approve a payment.
4. Start new accounts with lower limits.
5. Track losses as a guardrail metric, together with the share of legitimate customers who are blocked.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| A new way to move money or to change where it goes | Fraud risk lead |
| One person who controls a payment from start to finish | Fraud risk lead and finance partner |
| A control that will block or delay legitimate customers | Fraud risk lead and design lead |

## Ownership

- **Owner:** Fraud risk lead (placeholder role)
- **Source of truth:** `<link to the fraud risk policy>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
