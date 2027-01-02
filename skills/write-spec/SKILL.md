---
name: write-spec
description: Drafts a product spec (spec.md) from an approved intent, with requirements, permanent acceptance criteria IDs, a measurement section and the reviews that apply. Use when an intent has been approved and the PM wants to write or update its spec. It does not write an implementation plan or code.
---

# Write a spec

Turn an approved intent into requirements that engineering can plan and that anyone can test.

## Before you start

Open `templates/spec.md`, the intent, the intake, and the files in `context/`. A child intent uses its parent's intake. If a file is missing, ask where it is. Do not recreate it from memory.

Check that the intent has `status: approved`, that its approval has been merged, and that its customer validation section is complete. If not, stop and tell the PM what is missing. A parent intent that has children does not get its own spec, so ask which child to work on.

A signal intent has an `affected_spec` field, because a production signal opened it. Its `intake` is the one behind the affected spec. Take the metric, baseline, target and outcome period from the signal intent wherever this skill says to take them from the intake.

## Rules

- Describe behavior. Leave the design of the code to engineering, and keep file names, classes and database tables out of the requirements.
- Read code, but never change it.
- Trace every requirement to the intent. If a new idea comes up, ask the PM whether it belongs here or in a new intake.
- Copy the success metric, baseline, target, outcome period and any supporting measures from the intake without changing them.
- Do not guess the answer to an open question. Carry it forward with an owner and a date. If nobody has agreed on a date, write "Date not set" and tell the PM.

## Rules for acceptance criteria IDs

- Number the criteria AC-1, AC-2 and so on within the spec. In other files, use the full reference, for example `SPEC-013A AC-2`.
- Once the spec is approved, never renumber or reuse an ID. Add new criteria at the end.
- If a criterion is dropped after approval, keep its row, mark it "Withdrawn" and give the reason.

## Steps

1. **Create the file.** Save `spec.md` next to the intent, with the same number and letter. Set `framework_version` to the latest release in the ai-sdlc changelog, or to `unreleased`.
2. **Find the systems that the feature touches.** Use `context/systems.md`, and ask the PM to confirm the list. For each system, open its repo and read enough to learn what exists today: the current behavior, the interfaces that others use, and any limits. Record it in the Systems affected section, with the commit that you read.
   - If you cannot open a repo, ask the PM to add it to the session. If that is not possible, write "Not read", and add an open question for the team that owns it.
   - If the code already does part of the job, or conflicts with the intent, tell the PM and ask what should happen. If they cannot decide yet, keep today's behavior in the draft and add an open question.
   - If the feature needs a system that is not on the list, add an open question, and suggest an update to `context/systems.md`.
   - If there is no code yet, write "No existing systems".
3. **Write the summary and the requirements.** Number the requirements R-1, R-2 and so on.
4. **Write the acceptance criteria.** Cover every requirement at least once, and include failure cases. Each criterion should have one clear result: pass or fail.
5. **Write the measurement section.** Add two to four guardrail metrics from `metrics/definitions.md` or from the PM, each with a threshold and a person who responds. If either is not agreed yet, add an open question. Leave the outcome review date blank until launch.
6. **Include the required instrumentation criterion.** At least one acceptance criterion must confirm that the instrumentation events fire. Use real event names. If you do not know the naming convention, propose names and add an open question.
7. **Run the `review-considerations` skill.** It completes the Considerations section. If another team owns an affected system, include the `review-dependent-teams` review even if the intake says that no other team is needed. Add each proposal that the PM accepts as a requirement or a criterion.
8. **Answer or carry forward every open question** from the intent.

## Check before you hand over

- Every requirement has at least one acceptance criterion.
- Every ID is unique.
- At least one criterion covers instrumentation.
- The success metric, baseline, target, outcome period and supporting measures match the intake.
- Every review that applies has a row in the Considerations section.
- Every affected system names the commit that was read, or has an open question.

Leave the status as `draft`. Tell the PM which reviews are still open, and which owners they need to talk to. When the approver decides, fill in the Decision section and set the status. If the PM records the decision for them, ask for a link to where they decided. The decision takes effect when the pull request is merged.

## Ownership

- **Owner:** Product operations lead (placeholder role)
- **Source of truth:** `<link to the product process>`. Reference the process, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
