# Engineering kit

These are starter files for the repos that hold your code. Engineering owns every file here, and can change or drop any of them. The rest of the framework depends on only two of the conventions: pull requests name the spec and the acceptance criteria that they cover, and tests carry the acceptance criteria IDs in their names.

## What each file is for

| File | Purpose | Where it goes in a code repo |
| --- | --- | --- |
| `AGENTS.md` | Conventions that any AI coding agent reads before it starts | Repo root |
| `CLAUDE.md` | Points Claude Code to `AGENTS.md`, so there is one source of truth | Repo root |
| `REVIEW.md` | Checklist for people and agents who review pull requests | Repo root |
| `plan.md` | Template for the implementation plan | `docs/plan-template.md`, or wherever the team keeps templates |
| `PULL_REQUEST_TEMPLATE.md` | Links each pull request to its spec and acceptance criteria | `.github/` |
| `testing.md` | How tests refer to acceptance criteria | `docs/testing.md` |
| `ci-examples/` | Example checks | See below |

## How to adopt it

1. Copy the files you want into one code repo.
2. Fill in the commands and conventions in `AGENTS.md`, and delete the lines that do not apply. Keep it to about a page.
3. Add the checks, and make them required in the branch protection settings.
4. Use the kit for one feature. Then change what got in the way before you copy it to more repos.

The matching templates for monitoring, incidents and outcome reviews are in `ops/`.

## Example checks

Skills and checklists only give advice. A rule that must always hold needs a check that can block a merge.

| File | What it checks | Where to use it |
| --- | --- | --- |
| `secret-scan.yml` | No secrets in the git history, using [gitleaks](https://github.com/gitleaks/gitleaks) | Every repo |
| `pre-commit-config.yaml` | The same scan on each commit, before anything leaves the machine | Every repo |
| `product-checks.yml` | Runs the product repo checks below | The product repo that you created from this template |

`product-checks.yml` fails a pull request in these cases:

- A skill has an invalid name or description, or no owner. The script is `lint_skills.py`.
- `rubric.yaml` refers to a review skill that does not exist. The script is `lint_skills.py`.
- The copies in `.claude/skills/` and `.agents/skills/` do not match `skills/`.
- `backlog.csv` does not match the current intakes and rubric.
- Two pieces of work use the same number. The script is `scripts/score.py`.
- An approval record was changed or removed, or an approved intake has none. The script is `check_approvals.py`.
- The pull request contains a file in `drafts/`. The script is `check_approvals.py`.

Both workflows are already turned on in this repo, and in every repo that you create from it. To use one in another repo, copy the `.yml` file to `.github/workflows/`. To use the commit hook, copy `pre-commit-config.yaml` to the repo root as `.pre-commit-config.yaml`, install [pre-commit](https://pre-commit.com/#install) and run `pre-commit install`.

The workflows are written for GitHub Actions. On another platform, run the same commands in its pipeline. See [Using another git platform](../README.md#using-another-git-platform).
