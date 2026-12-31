---
name: review-architecture
description: Reviews a product spec for architecture concerns such as new services, data ownership, integrations and breaking changes. Use when a feature adds or changes a service, a data store or an integration, or when review-considerations selects the architecture review.
---

# Architecture review

## When this applies

Use this review when a feature adds or changes a service, a data store, an integration or an interface that other teams use.

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- Which systems does this create, change or retire?
- Which system owns each piece of data that the feature reads or writes?
- What should users see when a system that this depends on is slow or unavailable?
- Does something that already exists do part of this job?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. Reuse an existing service or pattern, or explain in the spec why none of them fits.
2. Give each piece of data one system of record.
3. Keep interfaces that others rely on backward compatible, or include a migration period.
4. Describe what happens when each dependency fails.
5. Record a decision in `decisions/` when it would be costly to reverse.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| A new service or data store | Architecture lead |
| A change that breaks an existing interface | Architecture lead, and the teams that use the interface |
| A dependency with no described failure behavior | Engineering lead |

## Ownership

- **Owner:** Architecture lead (placeholder role)
- **Source of truth:** `<link to the architecture principles>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
