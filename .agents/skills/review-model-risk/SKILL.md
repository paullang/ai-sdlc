---
name: review-model-risk
description: Reviews a product spec for features that use an AI model, covering approved providers, data in prompts, autonomy, evals and model versions. Use when a feature uses an AI model to decide, recommend or draft anything, or when review-considerations selects the model-risk review.
---

# Model risk review

## When this applies

Use this review when a feature uses an AI model to decide, recommend or draft anything. Product owns the guardrails, and engineering picks the model within them.

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- Does the model decide, recommend or draft? Who checks the result before it takes effect?
- Which data goes into the prompt, and does any of it identify a person or a card?
- Does the model need web access, code execution or the ability to act outside the product?
- What does a wrong answer cost, and how would anyone notice it?
- Which examples show good and bad results, so that they can become evals?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. Use a provider on the approved list. The placeholder list is Anthropic and Google.
2. Keep card numbers and personal data out of prompts, unless the provider's contract covers them.
3. Keep web access, code execution and outbound actions off by default. Each one needs explicit sign-off in the spec.
4. State the autonomy level in the spec: decide, recommend or draft.
5. Run the acceptance criteria as evals before launch, and again after any model change.
6. Pin the model version, and stay on a version that the provider supports. Upgrade within the agreed window (`<number of days>`), after the evals pass on the new version.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| A model that decides without a person checking | Model risk lead, and the owner of the affected policy |
| Web access, code execution or outbound actions | Model risk lead and security lead |
| Card numbers or personal data in prompts | Privacy lead and legal counsel |
| A provider that is not on the approved list | Model risk lead and vendor manager |

## Ownership

- **Owner:** Model risk lead (placeholder role)
- **Source of truth:** `<link to the AI use policy>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
