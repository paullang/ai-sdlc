---
name: review-considerations
description: Selects the review skills that apply to a product spec, runs them, and writes the Considerations section. Use when a spec draft needs its reviews, when intake attributes change, or when write-spec asks for it. It covers areas such as security, privacy, compliance and credit risk.
---

# Review considerations

Find the concerns that a policy owner would raise, while they are still cheap to fix.

## Rules

- **The skills advise, and the owners decide.** Never mark a finding as resolved or as an accepted risk until the PM tells you which owner decided it.
- Do not claim that someone was consulted. Record it only when the PM confirms it.
- Do not drop a review because the feature looks simple. Run it, and record that there is no finding.
- If two policies contradict each other, record both and name both owners. Do not choose between them.

## Step 1: Select the reviews

Use the intake for this work. A child intent uses its parent's intake.

Run `python scripts/score.py <path to intake.md>`. The end of the output lists the reviews that apply, with the reason for each one.

If you cannot run the script, or it reports a problem with an older intake, work it out from `context/rubric.yaml`:

1. Include every review under `always_review`.
2. For each attribute under `considerations` that the intake answers with yes, unknown or nothing at all, include the reviews it lists.

Then compare the list with the draft spec. If the spec shows something that the intake missed, such as personal data, add that review and ask the PM to correct the intake. If the intake is already approved, its approver approves the correction, and the approval fields stay as they are. If an attribute is still unknown, or was marked yes only because it was likely, ask the PM to settle it now that the solution is known.

## Step 2: Run each review

Each review skill is a folder next to this one. Open `../<review name>/SKILL.md` and follow it. If a review skill is missing, tell the PM, and record the review as open.

1. Answer its questions from the intake, the intent and the draft spec. Ask the PM about the rest, and group the questions so that nobody is asked the same thing twice. Add any question that stays unanswered to the spec's Open questions.
2. Compare the spec with the starter rules.
3. Look for the items that the skill says to flag.
4. Check the skill's Ownership section. If the source of truth is still a placeholder, tell the PM that the review used starter rules only, and not company policy.

## Step 3: Write the Considerations section

Add at least one row to the spec's table for each review:

| Column | What to write |
| --- | --- |
| Review | The name of the review skill |
| Finding | The specific concern, or "No finding" with a short reason |
| What the spec does about it | The ID of the requirement or acceptance criterion that covers it. Otherwise, "Proposed:" and the wording you suggest. |
| Owner consulted | The role to consult. Add "pending" until the PM confirms that it happened. |
| Status | `open`, `resolved` or `accepted risk` |

"No finding" can be marked as resolved without an owner's decision.

Ask the PM to accept or change each proposal. Once accepted, add it to the spec with its own ID, and put that ID in the table. Under the table, list the reviews that do not apply, with the reason for each one.

## When you finish

Give the PM the open findings, with the most serious first, and the owners to talk to. If a rule must hold every time, remind the PM that it also needs an automated check, because a skill only gives advice.

## Ownership

- **Owner:** Product operations lead (placeholder role)
- **Source of truth:** `<link to the product process>`. Reference the process, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
