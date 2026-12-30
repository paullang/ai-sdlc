---
name: review-credit-risk
description: Reviews a product spec for credit and settlement exposure. Use whenever a feature involves cards, loans, BNPL, trade credit, long payment terms such as NET 90, paying out before funds settle, prefunding or chargebacks, or when review-considerations selects the credit-risk review.
---

# Credit risk review

## When this applies

Use this review whenever a feature creates credit or settlement exposure. That includes cards, loans, BNPL, trade credit or long terms such as NET 90, paying out before funds settle, prefunding, and chargeback exposure.

The core question is: **who is out of pocket if this doesn't settle?**

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- Who is out of pocket if this doesn't settle?
- How much could be outstanding at one time, for one customer and in total?
- How long is the gap between paying out and receiving final funds?
- What happens when a customer pays late, disputes a charge or does not pay?
- Who sets the limits, and who can raise them?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. State who carries the loss, and the largest amount that could be lost.
2. Set a limit for each customer before any exposure starts.
3. Compare exposure with the limits, and set a threshold that pauses new activity.
4. Do not treat funds as received until settlement is final, unless credit risk has approved the gap.
5. Describe what happens after a missed payment, a returned payment and a chargeback.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| Any payout before funds are final | Credit risk lead and treasury lead |
| Exposure with no limit, or with no named party who carries the loss | Credit risk lead |
| New or longer payment terms | Credit risk lead, finance partner and legal counsel |

## Ownership

- **Owner:** Credit risk lead (placeholder role)
- **Source of truth:** `<link to the credit risk policy>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
