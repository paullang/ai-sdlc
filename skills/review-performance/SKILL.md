---
name: review-performance
description: Reviews a product spec for response time, volume and scaling concerns. Use when a feature has demanding volume or latency needs, processes large files or batches, or when review-considerations selects the performance review.
---

# Performance review

## When this applies

Use this review when a feature serves many users or records, has a busy period, or must respond quickly for people to finish their task.

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- How many users, requests or records do you expect on a normal day and at the busiest time?
- How quickly must it respond for people to stay on task?
- How large is the largest customer, file or batch?
- What should happen when demand is higher than expected?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. State response time as a percentile target, for example 95% of requests within two seconds.
2. State the expected volume and the peak volume, and where the numbers come from.
3. Run long tasks in the background and show their progress.
4. Set a limit on every list, export and upload.
5. Run a load test before launch when the expected peak is higher than today's.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| No volume estimate, or an estimate with no source | Engineering lead and the data owner |
| A target that current systems do not meet today | Engineering lead |
| A shared system that will receive much more traffic | The team that runs that system |

## Ownership

- **Owner:** Engineering lead (placeholder role)
- **Source of truth:** `<link to the performance standards>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
