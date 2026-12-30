# Pull request review checklist

<!-- Starter file. Engineering owns it. People and AI reviewers use the same list. -->

Review in this order, because a problem early in the list can make the rest irrelevant.

## 1. Does it do what was approved?

- The pull request names the spec and the acceptance criteria that it covers.
- The code meets each of those criteria, and a test proves it.
- The change matches the plan. If it differs, the plan was updated in the same pull request.
- Nothing was added that the plan does not cover.

## 2. Is it correct?

- Failure cases are handled, and not only the expected path.
- Empty, very large and unexpected input behaves sensibly.
- Two requests at the same time, or a repeated request, cannot corrupt data.

## 3. Is it safe?

- The server checks permission for every action.
- Input from outside is validated.
- There are no secrets or personal data in code, tests or logs.

## 4. Can we run it?

- The instrumentation events in the spec fire.
- The change can be turned off or rolled back.
- Someone on call could work out what went wrong from the logs and alerts.

## How to write findings

- Mark each finding as **important** (fix it before merging) or **minor** (the author decides).
- For each important finding, describe the input or the situation that causes the failure.
- List no more than five minor findings. Leave formatting to the linter.
- An AI review does not replace the approval of a code owner.
