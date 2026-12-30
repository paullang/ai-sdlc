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

- Describe behavior. Leave the design of the code to engineering.
- Trace every requirement to the intent. If a new idea comes up, ask the PM whether it belongs here or in a new intake.
- Copy the success metric, baseline, target and outcome period from the intake without changing them.
- Do not guess the answer to an open question. Carry it forward with an owner and a date.

## Rules for acceptance criteria IDs

- Number the criteria AC-1, AC-2 and so on within the spec. In other files, use the full reference, for example `SPEC-013A AC-2`.
- Once the spec is approved, never renumber or reuse an ID. Add new criteria at the end.
- If a criterion is dropped after approval, keep its row, mark it "Withdrawn" and give the reason.

## Steps

1. **Create the file.** Save `spec.md` next to the intent, with the same number and letter. Set `framework_version` to the latest release in the ai-sdlc changelog, or to `unreleased`.
2. **Write the summary and the requirements.** Number the requirements R-1, R-2 and so on.
3. **Write the acceptance criteria.** Cover every requirement at least once, and include failure cases. Each criterion should have one clear result: pass or fail.
4. **Write the measurement section.** Add two to four guardrail metrics from `metrics/definitions.md` or from the PM, each with a threshold and a person who responds. Leave the outcome review date blank until launch.
5. **Include the required instrumentation criterion.** At least one acceptance criterion must confirm that the instrumentation events fire. Use real event names.
6. **Run the `review-considerations` skill.** It completes the Considerations section. Add any requirements or criteria that come out of it.
7. **Answer or carry forward every open question** from the intent.

## Check before you hand over

- Every requirement has at least one acceptance criterion.
- Every ID is unique.
- At least one criterion covers instrumentation.
- The success metric, baseline, target and outcome period match the intake.
- Every review that applies has a row in the Considerations section.

Leave the status as `draft`. Tell the PM which reviews are still open, and which owners they need to talk to. The approver approves the spec by merging its pull request.

## Ownership

- **Owner:** Product operations lead (placeholder role)
- **Source of truth:** `<link to the product process>`. Reference the process, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
