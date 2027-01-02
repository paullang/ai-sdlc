# Intents

Each piece of work gets one folder here. The folder holds every approved artifact for that work, so the whole trail from request to plan is in one place.

## Folder layout

```
intents/
  012-invoice-reminders/        a single intent
    intake.md
    intent.md
    spec.md
    plan.md
  013-supplier-onboarding/      a parent intent
    intake.md
    intent.md                   the parent, which lists its children
    a-document-upload/          a child intent
      intent.md
      spec.md
      plan.md
    b-bank-verification/
      intent.md
      spec.md
      plan.md
```

If you have more than one product, add a folder for each one, and use the same layout inside it:

```
intents/
  payments/
    012-invoice-reminders/
  onboarding/
    013-supplier-onboarding/
```

All products share one number sequence, so that `SPEC-013` means one thing across the company. To give each product its own approver, add its folder to `.github/CODEOWNERS`.

Use a parent intent when the work needs more than one spec. The parent holds the shared problem and outcome. Each child covers one part that can ship on its own.

Engineering may keep `plan.md` in the code repo instead. In that case, link to it from the spec.

If a spec touches several code repos, write one plan for each and keep it in that repo. The plans share an ID, and the `repo` field tells them apart. In other files, add the repo name, for example `PLAN-013 (invoicing-api)`.

After a spec is built, its folder also holds `instrumentation.md` and `outcome-review.md`. Their templates are in `ops/`.

A production problem can open an intent too. Use `ops/signal-intent.md`, and give it the next free number. It refers to the intake of the feature that it affects, and does not need its own.

## IDs

One number follows the work through every stage.

| Artifact | Single or parent | Child |
| --- | --- | --- |
| Intake | `INTAKE-013` | Shares the parent intake |
| Intent | `INTENT-013` | `INTENT-013A` |
| Spec | `SPEC-013` | `SPEC-013A` |
| Plan | `PLAN-013` | `PLAN-013A` |

Acceptance criteria are numbered within a spec. Outside the spec, always write both IDs, for example `SPEC-013A AC-2`.

Take the next free number when you open the pull request. If two pull requests claim the same number, the second one to merge changes its number.

`python scripts/score.py` reports a number that is used twice, and the product checks run it on every pull request. To catch two pull requests that are open at the same time, turn on "Require branches to be up to date before merging" in the branch protection settings.

## Approval

A file is approved when the named approver has said yes, and the pull request that records it is merged. There are two ways to do that:

- **The approver merges the pull request.** Their merge is the approval.
- **Someone records the decision for them.** Many approvers decide in a meeting, an email or a chat, and never open this repo. The PM fills in the Decision section, with a link to where the approver decided, and can then merge. That merge confirms that the decision was made. It does not make the decision.

The link matters, because the person who records a decision is often the person who wrote the file. Without it, nobody can tell a real approval from someone approving their own work.

The author sets `status: approved` in the same pull request, so the merge makes the status true. The next stage starts only after the merge.

If your branch rules require a review from a code owner, choose people who work in this repo, such as product operations.

Intakes have one extra step. After the approver decides, run `python scripts/score.py --approve <path to intake.md>` in that pull request. It sets the status to approved, and records the score and the rubric version that applied on that day.

## Drafts

Keep unfinished work in `drafts/`, which git ignores, so that nobody shares a private document by accident. To back up a draft or let someone else continue it, `write-intake` can share that one file on its own branch, such as `draft/phone-payments`. Everyone with access to the repo can then read it. Drafts never go to `main`, and a check fails any pull request that contains one.

Keep sensitive data out of git entirely, and link to where it is stored.
