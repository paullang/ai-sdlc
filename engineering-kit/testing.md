# Testing against acceptance criteria

This is a starter convention. Engineering owns it.

**Every test that proves an acceptance criterion has the spec ID and the criterion ID in its name.** Anyone can then search for an ID and see whether it is covered.

## How to write the name

| Style | Example |
| --- | --- |
| Function name | `test_spec_013a_ac_2_rejects_an_expired_document` |
| Text description | `"SPEC-013A AC-2: rejects an expired document"` |

Always include the spec ID. `AC-2` on its own exists in every spec.

## Rules

- Each criterion that the spec marks as "Automated test" has at least one test with its ID.
- One test can cover more than one criterion. Put every ID in its name.
- Unit tests that do not prove a criterion do not need an ID.
- When a criterion is withdrawn, remove its ID from the tests, or delete the tests.
- Test at least one failure case for each criterion that can fail.
- For a bug, write a failing test first. If the bug broke a criterion, use the ID of that criterion.

## UAT

Some criteria need a person to check them. Record who checked each one, when, and the result, with the same IDs. Link the record from the pull request or the release.

## Features that use an AI model

Give each eval case the ID of the criterion that it supports, in the same way as a test. State the pass rate that the criterion requires. Run the evals before launch, and again when the model, the prompt or a tool changes.

## Finding gaps

Search for `spec_013a_ac_` and `SPEC-013A AC-` in the test folder, and compare the results with the table in the spec. An ID with no match is either untested or needs UAT.
