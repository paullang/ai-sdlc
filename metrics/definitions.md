# Metric definitions

These are starter definitions. Change them to suit your team, then keep them stable so that results stay comparable.

## Process metrics

These show whether the framework itself is helping.

| Metric | Definition | Where the data comes from |
| --- | --- | --- |
| Intake to approved spec | Calendar days from the date the intake is submitted to the date the spec is merged. Report the median. | `submitted_on` in the intake, and the merge date of the spec |
| Requirements escape rate | Defects and change requests caused by a missing, wrong or unclear requirement and found after spec approval, divided by all defects and change requests found after spec approval. | The team's tracker, with a cause label on each item |
| Post-approval spec churn | Acceptance criteria added, changed or withdrawn after approval, divided by the number of criteria at approval. | The git history of `spec.md` |
| Outcome hit rate | Outcome reviews that met the intake target, divided by all outcome reviews completed in the period. | The `result` field in each `outcome-review.md` |

Some churn is healthy, because teams learn while they build. Look at the reasons for a change before you treat a high number as a problem.

## Outcome and guardrail metrics

Each intake names one **success metric**, with a baseline, a target and an outcome period, such as 90 days after launch. The spec carries them forward unchanged. The review date is set at launch, by adding the outcome period to the launch date.

A **guardrail metric** is something that must not get worse while the success metric improves. Choose two to four for each spec, and set the alert threshold before launch.

| If you are improving | Consider guarding |
| --- | --- |
| Speed or automation | Error rate, and the share of cases that a person has to correct |
| Conversion or adoption | Support contacts, refunds and early cancellations |
| Approval or acceptance rate | Loss rate, disputes and fraud |
| Cost | Response time, availability and customer satisfaction |

## Delivery metrics (DORA)

Engineering owns these. They describe how well software is delivered, and they do not show whether it was the right software. The current definitions are at [dora.dev](https://dora.dev/guides/dora-metrics/).

| Metric | Short definition |
| --- | --- |
| Change lead time | Time from a commit in version control to that change running in production |
| Deployment frequency | How often the team deploys to production |
| Failed deployment recovery time | Time to recover from a deployment that fails and needs immediate attention |
| Change fail rate | Share of deployments that need immediate attention afterward |
| Deployment rework rate | Share of deployments that are unplanned and caused by a production incident |

## How to take a baseline

Measure the current process before you adopt the framework. Without a baseline, you cannot show that anything improved.

1. Pick the last five to ten completed features. Include the ones that went badly.
2. Collect the process metrics from the tracker, documents and calendars. Record the source of each number.
3. Mark any number you had to estimate. Leave a gap where there is no evidence.
4. Save the results with the date and the sample size.
5. Compare after a similar number of features have gone through the new process. With a sample this small, report the numbers as a direction and not as proof.
