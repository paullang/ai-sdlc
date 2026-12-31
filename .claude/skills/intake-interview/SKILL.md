---
name: intake-interview
description: Interviews the person submitting a product idea or request, and fills in the intake template. Use when someone wants to submit, propose or log a new feature, idea or request, or wants to finish an incomplete intake. It does not finish without a business case and a measurable outcome.
---

# Intake interview

Turn a request into a complete intake that an approver can compare with other work.

## Before you start

Open these files in the product repo:

- `templates/intake.md`, for the structure
- `context/rubric.yaml`, for the questions and the allowed values
- `context/product-context.md`, for the current strategy

If you cannot find them, ask where the team keeps them, or ask the submitter to share them. Do not recreate them from memory.

If the Strategy section of `product-context.md` is still empty, say that strategic alignment cannot be judged yet, and suggest that the PM runs `write-context` first.

## Rules

- **Do not finish without a business case and a measurable outcome.** Save a draft instead, as described under "If something is missing".
- Do not invent numbers, evidence or customer quotes. If you help to work out an estimate, show the calculation and label it as an estimate.
- Do not write the current score in the intake. Leave `score_at_approval` and `rubric_version_at_approval` blank.
- Do not approve the intake. The approver does that.
- Keep customer names and other personal data out of the file. Link to where they are stored.

## Steps

1. **Understand the problem.** Ask one or two questions at a time. If the submitter describes a solution, ask what problem it solves and who has that problem.
2. **Build the business case.** Ask what solving the problem is worth, how they know, and what happens if nobody does anything.
3. **Define the measurable outcome.** Fill in all four fields:
   - `outcome_metric`: the number that should change
   - `outcome_baseline`: the number today. For something new, use 0.
   - `outcome_target`: the number the submitter commits to
   - `outcome_period`: how long after launch to compare the result, for example 90 days
4. **Set the scored attributes.** Ask each question from the rubric and offer the allowed values. Do not mention the points or weights, because they can influence the answers. If the submitter cannot answer, leave the attribute blank. If `effort` did not come from engineering, say so in the Evidence section.
5. **Set the unscored attributes.** Ask each question from the rubric, and record yes, no or unknown. Choose unknown instead of guessing. For `credit_or_settlement_exposure`, ask who is out of pocket if a payment does not settle.
6. **Read it back.** Summarize the problem, the business case and the outcome in a few sentences, and correct anything the submitter disagrees with.

## Save and check

1. Work in `drafts/<short-name>/intake.md`. Keep the template's `id` and `status` for now. The folder shows that it is a draft.
2. Check it with `python scripts/score.py <path to the file>`, and settle each problem with the submitter. If you cannot run scripts, check each field against the rubric yourself, and say that the script has not been run.
3. When the check passes, take the next free number, set the `id`, and move the file to `intents/<number>-<short-name>/intake.md`. If `intents/` has a folder for each product, put it in the folder for this product. All products share one number sequence.
4. Run `python scripts/score.py` to update `backlog.csv`, and include it in the same pull request.
5. Tell the submitter the score, and explain that it is a recommendation. The approver makes the decision.

## If something is missing

Leave the file in `drafts/`, and do not submit it or give a score. Never fill a gap just to make the check pass. Tell the submitter:

- what is missing, and who could provide it
- that nothing has been submitted, and the team cannot see the draft because git ignores that folder
- how to continue later: run this skill again on the same file

## Ownership

- **Owner:** Product operations lead (placeholder role)
- **Source of truth:** `<link to the product process>`. Reference the process, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
