---
name: review-privacy
description: Reviews a product spec for how personal data is collected, used, shared, stored and deleted. Use when a feature handles personal data or uses existing data for a new purpose, or when review-considerations selects the privacy review.
---

# Privacy review

## When this applies

Use this review when a feature collects, uses, stores or shares data about a person. In a business product, that includes the names and contact details of people at customers and suppliers.

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- Which personal data does this use, and why is each item needed?
- Who can see it, inside and outside the company?
- Where is it stored, and when is it deleted?
- Is existing data being used for a new purpose?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. Use only the personal data that the feature needs.
2. State the purpose and the retention period for each type of data.
3. Keep personal data out of logs, analytics events and test data.
4. Include new data in the existing process for access and deletion requests.
5. Get a privacy review before using existing data for a new purpose.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| Health, biometric, financial or government ID data, or data about children | Privacy lead |
| Personal data sent to another country or a new vendor | Privacy lead and legal counsel |
| Data with no retention period | Privacy lead |

## Ownership

- **Owner:** Privacy lead (placeholder role)
- **Source of truth:** `<link to the privacy policy and data retention schedule>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
