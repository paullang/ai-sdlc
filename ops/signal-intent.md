---
id: INTENT-000            # Take the next free number in intents/
title:
status: draft             # draft, approved, rejected, superseded
owner:
approver:
intake: INTAKE-000        # The intake behind the affected spec. A signal intent does not need its own.
parent_id:
children: []
phase:
affected_spec: SPEC-000
signal_metric:            # The guardrail metric that crossed its threshold
signal_threshold:
signal_observed:          # The value that triggered the alert
signal_detected_at:       # YYYY-MM-DD HH:MM UTC
incident:                 # INC-000, if there was one
---

# Intent: <title>

<!--
Starter template for an intent opened from a production signal. A person or a monitoring agent can draft it.
Save it as intents/<number>-<short-name>/intent.md, inside the product's folder if there is one. From here on, it follows the same process as any other intent.
Do not wait for this file to stop the harm. Follow the runbook first, and use this for the lasting fix.
-->

## Problem

<!-- What did the signal show, who was affected, and for how long? Separate what you measured from what you think caused it. -->

- **Evidence:** <!-- links to the dashboard, the query or the logs -->
- **Likely cause:** <!-- and how sure you are -->
- **Already done:** <!-- for example a rollback or a feature turned off -->

## Proposed outcome

<!-- Usually, the metric returns to its normal range and stays there. The spec for this intent uses this table for its success metric. -->

| Metric | Now | Target | Outcome period |
| --- | --- | --- | --- |
| | | | |

## Affected users and systems

## Constraints

<!-- Include any temporary workaround that has to stay in place until the fix ships. -->

## Customer validation

<!-- Write "Not needed: this restores behavior that customers already had" if that is true. If the fix changes what customers see or do, validate it as usual. -->

## Out of scope

## Open questions

| # | Question | Who can answer it |
| --- | --- | --- |
| Q-1 | Which acceptance criterion or guardrail would have caught this sooner? | |
