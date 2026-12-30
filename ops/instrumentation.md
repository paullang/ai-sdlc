---
spec: SPEC-000
intake: INTAKE-000
owner:                    # The engineer or analyst who is accountable for the data
status: draft             # draft, live
---

# Instrumentation: <title>

<!--
Starter template. Engineering or SRE owns it. Save a copy next to the spec as instrumentation.md, and finish it before launch.

Monitoring has two jobs, and this file covers both:
1. Prove the outcome.
2. Catch problems early.
-->

## Events

<!-- Every event here must be covered by an acceptance criterion. Keep personal data out of the properties. -->

| Event | Fires when | Properties | Acceptance criterion |
| --- | --- | --- | --- |
| `<event_name>` | | | SPEC-000 AC-3 |

## Job 1: Prove the outcome

<!-- Copy the metric, baseline, target and outcome period from the Measurement section of the spec, without changing them. -->

| Success metric | Baseline | Target | Outcome period | How it is calculated | Dashboard |
| --- | --- | --- | --- | --- | --- |
| | | | | <!-- the events or the query --> | <!-- link --> |

- **The baseline was measured in the same way:** <!-- yes, or explain the difference -->
- **Launch date:** <!-- YYYY-MM-DD, filled in at launch -->
- **Outcome review date:** <!-- The launch date plus the outcome period. Put it in the team's calendar or tracker, with a named owner. -->

## Job 2: Catch problems early

<!-- Set these before launch. The metrics and thresholds must match the guardrail metrics in the spec. -->

| Guardrail metric | Normal range | Alert threshold | Measured over | Who responds | Runbook |
| --- | --- | --- | --- | --- | --- |
| | | | <!-- for example, 1 hour --> | | <!-- link --> |

**When a threshold is crossed:**

1. The person who responds follows the runbook. Stopping the harm comes first.
2. If customers are affected, they open an incident record from `ops/incident.md`.
3. They open a signal intent from `ops/signal-intent.md`, so that the lasting fix goes through the same process as a planned feature. If it was a false alarm, they adjust the threshold here and give the reason.

## Before launch

- [ ] Every event fires in a test environment, with the right properties.
- [ ] The dashboard shows test data correctly.
- [ ] Each alert was triggered once on purpose, and it reached the person who responds.
- [ ] The outcome review has an owner.
