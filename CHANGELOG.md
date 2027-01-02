# Changelog

This file lists the changes that matter to teams using the template. Versions follow [Semantic Versioning](https://semver.org/):

- **Patch:** wording fixes.
- **Minor:** new or changed skills or templates.
- **Major:** changes to the template structure or the IDs that existing documents would have to follow.

## v0.7.0 (2027-01-01)

### Added

- The intake, intent and spec templates have a Decision section. A PM can record a decision for an approver who never opens the repo, with a link to where they decided.
- The intake template has a table for supporting measures, which the intent and the spec carry forward.
- `write-intake` can share one draft on its own branch. A check fails any pull request that contains a file in `drafts/`.
- The README explains how to share the request skill with coworkers.

### Changed

- `write-intake` marks a request as "In review" and assigns it when the PM picks it up. It asks the PM only what a PM would know, tests a metric before it recommends one, and asks other people only for what blocks the intake.
- `write-intake` writes a short message for the approver, and records the decision afterward, with an owner for each condition.
- `submit-product-request` asks about every topic before it asks more about size, and does not fill gaps with its own reasoning.
- `write-intent` checks the conditions that came with the intake's approval.

## v0.6.0 (2027-01-01)

### Added

- A README guide for Azure DevOps, GitLab, Bitbucket and GitHub Enterprise Server.

### Changed

- `submit-product-request` shows the request as a formatted message, and no longer asks people where to send it.
- The product team sets a queue once, such as an Airtable table or the issues in their git platform. `submit-product-request` adds the request to it after the person says yes, and `write-intake` lists the new requests for the PM.

### Fixed

- `sync_skills.py` no longer causes a false change on Windows when git does not convert line endings.

## v0.5.0 (2026-12-31)

### Added

- `submit-product-request` interviews anyone in the company and writes a short request for the product team. It asks only what the person would know, and needs no files from the repo.
- The intake template has `requested_by` and `source` fields, so that an intake links back to the request.
- The requester's own words are kept in the intake and quoted in the intent. `write-intent` also lists anything from the request that the intent leaves out.
- The README explains how the start of the process differs from the playbook.

### Changed

- `intake-interview` is now `write-intake`, and is for the PM. It starts from a request, suggests answers that the facts support, and groups open questions by the person who can answer them.
- `write-intent` points a new idea to `submit-product-request` or `write-intake`.

## v0.4.1 (2026-12-31)

- The README explains how to bring a new version of the template into a repo that was made from it.
- The README recommends that teams get their skills from their own repo, and warns that `--user` copies replace a repo's own skills.

## v0.4.0 (2026-12-31)

### Added

- `write-context` interviews the PM, reads the documents they share, and fills in or updates the files in `context/`.
- `context/systems.md` lists the systems that make up the product, with the repo and the owner of each one.
- The spec template has a "Systems affected" section, and the plan templates have a `repo` field.
- The README explains how this repo differs from the playbook.

### Changed

- `write-spec` reads the existing code that a feature touches, and records what it has to fit into.
- A spec that touches several code repos has one plan in each.
- `review-dependent-teams` starts from the owners of the affected systems.
- `intake-interview` suggests `write-context` when the strategy is still empty.

## v0.3.1 (2026-12-31)

- The README explains that the product repo is separate from the source code, and suggests how to name the two.

## v0.3.0 (2026-12-30)

### Added

- `intents/` can have a folder for each product. The README suggests a setup for one product, for several products and for plans that must stay private.
- `scripts/score.py` reports a number that two pieces of work use, and does not update `backlog.csv` until it is fixed. The product checks therefore fail too.
- The README warns that installing the plugin in Claude Code copies the whole repo, including intents and specs.

### Changed

- `intake-interview` saves an intake in the product's folder, if there is one.

## v0.2.0 (2026-12-30)

### Added

- The repo is now a Claude plugin, so people can use the skills in a Claude chat.
- Product checks fail a pull request when the copies of the skills do not match `skills/`.

### Changed

- The copies of the skills in `.claude/skills/` and `.agents/skills/` are now committed, so that tools which work from a clone of the repo can find them. After you change a skill, run `python scripts/sync_skills.py` and commit the copies.

## v0.1.0 (2026-12-30)

This is the first release.

### Templates and records

- Templates for intakes, intents, specs, plans, decision records and retrospectives, in `templates/`.
- One ID number that follows each piece of work from intake to plan, with permanent numbers for acceptance criteria.
- Starter files for product context, personas and a glossary, in `context/`.
- Metric definitions, in `metrics/`.
- Templates for instrumentation, outcome reviews, signal intents, incidents and runbooks, in `ops/`.

### Skills

- Four workflow skills: `intake-interview`, `write-intent`, `write-spec` and `review-considerations`.
- Sixteen review skills, all named with the prefix `review-`. Each has a short set of starter rules for a policy owner to maintain.
- `scripts/sync_skills.py` copies the skills to where AI tools look for them, in a repo or in your user account.

### Prioritization

- `context/rubric.yaml` holds the scoring weights and a version number. It also maps each unscored attribute to the reviews that it triggers.
- `scripts/score.py` checks and scores one intake and lists the reviews that its spec needs. With no arguments, it ranks every open intake in `backlog.csv`.
- `scripts/score.py --approve` approves an intake, and records its score and the rubric version. It refuses to change them once they are set.

### Checks and starter files

- Two GitHub Actions workflows run on every pull request. One searches the git history for secrets. The other checks that the skills are valid, that approval records are unchanged and that `backlog.csv` is up to date.
- `engineering-kit/` has starter files to copy into a code repo: agent instructions, a review checklist, a pull request template, a testing convention and example checks.
- `AGENTS.md` and `CLAUDE.md` give instructions to AI assistants that work in this repo.
- A pull request template, and a `CODEOWNERS` file with a placeholder owner for each skill.
