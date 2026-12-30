# Changelog

This file lists the changes that matter to teams using the template. Versions follow [Semantic Versioning](https://semver.org/).

## Unreleased

### Added

- The secret scan and the product checks now run on every pull request in this repo.
- A full README with the process at a glance, setup steps, storage tiers, tracker linking and metrics.
- `AGENTS.md` with instructions for any AI assistant, and a `CLAUDE.md` that imports it.
- A pull request template, and a `CODEOWNERS` file with a placeholder owner for each skill.
- `ops/`: templates for instrumentation, outcome reviews, signal intents, incidents and runbooks.
- `engineering-kit/`: starter files that engineering can copy into a code repo, including agent instructions, a review checklist, a pull request template and a testing convention.
- Example CI checks for secrets, valid skills, an up-to-date `backlog.csv` and unchanged approval records.
- Four workflow skills: `intake-interview`, `write-intent`, `write-spec` and `review-considerations`.
- Sixteen review skills, all named with the prefix `review-`, each with a short set of starter rules for a policy owner to maintain.
- `context/rubric.yaml` maps each unscored attribute to the review skills it triggers, and `score.py <intake.md>` lists the reviews that a spec needs.
- `score.py` with no arguments scores every open intake against the current rubric, and writes the ranking to `backlog.csv`.
- `score.py --approve` sets an intake to approved, and records `score_at_approval` and `rubric_version_at_approval`. It refuses to change them once they are set.
- The README explains that a pull request changing `context/rubric.yaml` must include the regenerated `backlog.csv`.

### Changed

- `write-spec` accepts a signal intent, and takes the success metric from it instead of from the intake.
- `context/rubric.yaml` must have a `version` that is a whole number. Increase it with every change to the scoring.
- The intake status `accepted` is now `approved`, to match intents and specs.
- `score.py` always uses `context/rubric.yaml`. The `--rubric` option is gone, so that every recorded score comes from the shared rubric.
