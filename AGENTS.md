# Instructions for AI assistants

This repo holds a product team's intakes, intents, specs and decisions, and the skills that help to write them. These instructions apply to every AI tool. Read them before you create or change a file here.

## Where things are

| Path | Contents |
| --- | --- |
| `context/` | Product, systems, personas, glossary and the prioritization rubric. Read it before you draft anything. |
| `templates/` | The structure of every document |
| `skills/` | The canonical skills. Edit them here, and never in `.claude/skills/` or `.agents/skills/`, which are copies. |
| `intents/` | One folder for each piece of work, grouped by product if there are several. `intents/README.md` explains the layout and the IDs. |
| `decisions/` | Decision records |
| `backlog.csv` | The ranked list of open intakes, written by `scripts/score.py` |
| `metrics/` | Metric definitions |
| `ops/` | Templates for monitoring, incidents and outcome reviews |
| `engineering-kit/` | Starter files to copy into code repos. The instructions in that folder are for those repos, not for this one. |
| `drafts/` | Unfinished work, which git ignores. Share a draft only when the PM asks, and never add the whole folder. |

## How work moves

Intake, then intent, then spec, then plan. Each stage starts only after the file from the previous stage has `status: approved` and its pull request is merged.

| To do this | Use this skill |
| --- | --- |
| Fill in or update the files in `context/` | `write-context` |
| Capture a request from anyone in the company | `submit-product-request` |
| Turn a request into an intake, as a PM | `write-intake` |
| Draft an intent from an approved intake | `write-intent` |
| Draft a spec from an approved intent | `write-spec` |
| Run the reviews that a spec needs | `review-considerations` |

If your tool does not load skills on its own, open `skills/<name>/SKILL.md` and follow it.

## Rules

- Do not approve anything, and do not say that a person approved, reviewed or decided something unless they told you so. When someone records a decision for an approver, ask who decided, when, and for a link to where they decided.
- Do not invent numbers, evidence, customer quotes or policy. Record a gap as an open question.
- Never renumber or reuse an ID after approval.
- Do not write scores by hand, and never edit `score_at_approval` or `rubric_version_at_approval`.
- Keep customer names, personal data, card numbers and secrets out of this repo. Link to where they are stored.
- Review skills give advice. The named policy owner makes the decision.
- Ask before you commit, push or open a pull request.

## Commands

| Task | Command |
| --- | --- |
| Install what the scripts need | `python -m pip install -r requirements.txt` |
| Check and score one intake | `python scripts/score.py <intake.md>` |
| Update `backlog.csv` | `python scripts/score.py` |
| Record the approval of an intake, after the approver decides | `python scripts/score.py --approve <intake.md>` |
| Copy the skills to where AI tools look for them | `python scripts/sync_skills.py` |

After any change to `skills/`, run `python scripts/sync_skills.py` and commit the updated copies in the same pull request.

Update `backlog.csv` in the same pull request as any change to an intake or to `context/rubric.yaml`.

## Writing style

- Use US English, and plain, full sentences.
- Do not use em dashes. Use commas, colons, periods or parentheses.
- Start with the point. Leave out filler.
