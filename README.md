# ai-sdlc

A provider-neutral starting point for product teams that build with AI. The full README is in progress.

## Prioritization

Intakes store attribute values, and the script calculates the scores. Changing the rubric therefore re-ranks every open intake at once.

| Command | What it does |
| --- | --- |
| `python scripts/score.py` | Scores every open intake (submitted or parked) and writes the ranking to `backlog.csv` |
| `python scripts/score.py <intake.md>` | Checks and scores one intake, and does not change any file |
| `python scripts/score.py --approve <intake.md>` | Sets the status to approved, and records the score and the rubric version. The script never changes that record afterward. |

**Any pull request that changes `context/rubric.yaml` must include the regenerated `backlog.csv`.** Increase the `version` in the rubric, run `python scripts/score.py`, and commit both files. Reviewers can then see how the change affects the ranking, and not only the weights.

Regenerate `backlog.csv` when you add, change or approve an intake too. If two pull requests conflict in that file, run the script again and do not merge it by hand.
