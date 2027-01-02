---
name: write-intent
description: Drafts a product intent (intent.md) from an approved intake and the discovery notes, either as a single intent or as a parent with child intents. Use when an intake has been approved and the PM wants to write, split or update the intent. It does not write requirements or a spec.
---

# Write an intent

Describe what should change and why, so that people can agree on the direction before anyone writes requirements.

## Before you start

Open `templates/intent.md`, the intake, and the files in `context/`. Ask the PM for the discovery notes and the results of customer validation. If a file is missing, ask where it is. Do not recreate it from memory.

If there is no intake because the idea is new, do not start here. Use `submit-product-request` for someone outside the product team, or `write-intake` for a PM.

Check that the intake has `status: approved` and that its approval has been merged. If not, stop and tell the PM what is missing. If its Decision section has conditions, check that each one is met, and tell the PM about any that are not.

## Rules

- Use only facts from the intake, the discovery notes and the PM. Mark every gap as an open question.
- Copy the metric, baseline, target, outcome period and any supporting measures from the intake without changing them. If discovery shows that the target is wrong, tell the PM to change the intake first.
- Describe the outcome, and leave requirements and implementation to the spec and the plan. You may name the approach that discovery tested, as an assumption and not as a requirement.
- Include findings that count against the idea. The approver needs them.
- Keep customer names, recordings and other personal data out of the file. Link to where they are stored.

## Steps

1. **Choose a single intent or a parent.** Use a parent with children when the work needs more than one spec, or when parts of it can ship and prove value separately. Explain your recommendation, and let the PM decide.
2. **Create the file.** Use the number from the intake. For a single or parent intent, save it as `intent.md` next to the intake. For a child, create a folder that starts with its letter, for example `a-document-upload/intent.md`.
3. **Draft each section of the template.** Read "In the requester's words" in the intake first. Copy `requested_by`, and start the Problem section with the sentence or two that best state the problem, quoted exactly. If there are no such words, leave the quote out.
4. **Compare the draft with what the requester asked for.** List anything that the intent leaves out or changes under "Out of scope", with the reason, so that nothing is dropped without notice.
5. **Link parents and children.** List the child IDs in the parent's `children` field and in its table. Set `parent_id`, `phase` and the parent's `intake` in each child. Give each child the part of the target that it contributes.
6. **Complete the customer validation section.** State what was shown, how many people saw it, their roles, what they did and what changed as a result. If nobody has validated the prototype, write "Not done yet" and tell the PM that the intent is not ready for approval. If only part of the idea was tested, or the prototype changed afterward, say what is still untested.
7. **List the open questions**, with the person who can answer each one. Put those that could change the decision first.

## When you finish

Leave the status as `draft`. Give the PM a short list of the assumptions you made and the gaps that remain. When the approver decides, fill in the Decision section and set the status. If the PM records the decision for them, ask for a link to where they decided. The decision takes effect when the pull request is merged.

## Ownership

- **Owner:** Product operations lead (placeholder role)
- **Source of truth:** `<link to the product process>`. Reference the process, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
