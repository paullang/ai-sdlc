# ai-sdlc

A starting point for product teams that build with AI: shared skills, templates for each stage, and versioned storage for product decisions. It extends Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) with a business case at the start and a measured outcome at the end, and it works with any AI tool.

## The process at a glance

The playbook moves work through `intent.md`, `spec.md` and `plan.md`, and each one is approved before the next begins. This repo adds what a product team needs around those files.

| Stage | Playbook baseline | Extension in this repo | Claude | Other tools |
| --- | --- | --- | --- | --- |
| **Intake** | An idea, a ticket or an alert starts an intent | A short interview for anyone with a request, then a [gate](templates/intake.md) that requires a business case and a measurable outcome | `submit-product-request`, `write-intake` | Same skills |
| **Prioritization** | Not a separate step | A [rubric](context/rubric.yaml) scored in code, and a ranked [backlog](backlog.csv) | `score.py` | Same script |
| **Discovery** | AI synthesizes pain points from the sources | Personas and context that every skill reads | PM skills you install | Same skills |
| **Design** | Combined with requirements in one session | A prototype before the spec | Prototype with Claude | Any design tool |
| **Customer validation** | Not a separate step | Evidence from customers, required in the intent | Summarize the findings | Any assistant |
| **Intent** | `intent.md`, approved by the product owner | [Parent and child intents](templates/intent.md) for large work | `write-intent` | Same skill |
| **Spec** | `spec.md`, written with policies as skills | [Permanent IDs](templates/spec.md) for acceptance criteria, and 16 [review skills](skills/) with named owners | `write-spec`, `review-considerations` | Same skills |
| **Plan and build** | `plan.md`, approved before any code is written | An [engineering kit](engineering-kit/README.md) that links the code to the spec | Claude Code in plan mode | Any agent that reads `AGENTS.md` |
| **Test and review** | Continuous evals, and layers of AI and human review | Tests [named after acceptance criteria](engineering-kit/testing.md) | Code review with `REVIEW.md` | Any reviewer, same checklist |
| **Agile tool** | One source of truth, or links in both directions | Stories that carry the spec ID and the criteria IDs | A tracker connector | The tracker's own integration |
| **UAT** | Not a separate step | Sign-off for each acceptance criterion | Draft the test script | Any assistant |
| **GTM** | Not covered | Your own launch process, starting from the approved spec | Draft launch material | Any assistant |
| **Production signals** | A breached threshold writes the next intent | A [signal intent](ops/signal-intent.md) that is traced to the original spec | Draft it from the alert | Any monitoring agent |
| **Measure** | Process measures for each practice | An [outcome review](ops/outcome-review.md) against the intake target | Draft the review | Any assistant |

**Skills advise, and checks enforce.** A skill makes the right result likely, and cannot guarantee it. Put every requirement that is not negotiable in a CI check or a hook. There are [examples](engineering-kit/README.md#example-checks) to start from.

## How it differs from the playbook

| Topic | The playbook | This repo | Why |
| --- | --- | --- | --- |
| **Who starts an intent** | The person with the idea writes it with Claude | They submit a request, and the PM writes the intake and then the intent. Their original words are kept in the intake and quoted in the intent. | A team with many requests has to compare them before it spends time on discovery. |
| **Where intents live** | Next to the code. A separate repo is for intents that span several code repos. | Always in a separate product repo | One spec can cover several code repos, and people can approve it without access to the code. Approvers who never open this repo can [decide elsewhere](intents/README.md#approval), and the PM records it. |
| **Product knowledge** | Not covered | [`context/`](context/) holds the strategy, customers, personas and systems | Code shows what a product does. It does not show who it is for, or what you chose not to build. |
| **Existing code** | Assumes one codebase that Claude can read | [`context/systems.md`](context/systems.md) lists the repos, and each spec records which ones it touches | Large products span many repos. |

These choices have costs. The intake adds a document and an approval before the intent, which a small team may not need. Claude also needs the product repo and the code repos open together when it drafts a spec. In Claude Code, start in the product repo and add each code repo with `/add-dir`. If one small team works in one code repo, the playbook's layout is simpler.

## Getting started

You need [Python](https://www.python.org/downloads/) 3.10 or later. On a Mac, type `python3` instead of `python`.

1. **Create your product repo.** Select **Use this template** on GitHub, then clone your new repo. Keep it separate from your source code, and give it a name that shows the difference. If you do not use GitHub.com, see [Using another git platform](#using-another-git-platform). For example, `sdlc-invoicing` holds the intakes, intents and specs, and `invoicing` holds the code.
2. **Describe your product.** Ask your AI assistant: "Help me write the context for this product." The `write-context` skill interviews you, reads any documents you share and fills in the files in [`context/`](context/). Then agree on the weights in `rubric.yaml` with the people who approve intakes.
3. **Set up the tools.** Your repo already includes the skills for coding tools. The scripts need one Python package:

   ```
   python -m pip install -r requirements.txt
   ```

   If anyone will work in a Claude chat, [add the plugin](#using-it-with-claude) too.

4. **Add general PM skills.** The skills here cover this workflow and its reviews. For discovery, PRDs and similar work, install a library that you like:
   - [pm-skills](https://github.com/product-on-purpose/pm-skills) (Apache 2.0) is a broad set of product management skills.
   - [OpenSpec](https://github.com/Fission-AI/OpenSpec) (MIT) is optional, for teams that want a living library of specs.
5. **Assign owners.** Put real teams in [`.github/CODEOWNERS`](.github/CODEOWNERS), and ask each policy owner to replace the starter rules in their review skill.
6. **Choose where requests go.** Coworkers can then send you requests without access to this repo. See [Taking requests](#taking-requests-from-the-rest-of-the-company).
7. **Make the checks required.** Two [checks](engineering-kit/README.md#example-checks) run on every pull request: a scan for secrets, and a check of the skills, their copies, the approvals and the backlog. They block a merge only after you require them in the branch protection settings.
8. **Try it.** Ask your AI assistant: "I have a request for the product team." Then ask it to turn the request into an intake.

## Using it with Claude

Claude finds the skills in a different place for each way of working.

| Where you work | How to get the skills |
| --- | --- |
| **Claude Code in this repo**, on your computer or at claude.ai/code | Open the repo. The skills are in `.claude/skills/`, and you get changes when you pull. |
| **Claude Code in your other projects**, on your computer | Run `python scripts/sync_skills.py --user`, and run it again after the skills change |
| **Chat**, on the web or in the desktop app | Add your own repo as a [plugin](https://support.claude.com/en/articles/13837440) |

**Use your own repo, not `ai-sdlc`,** so that people get the rules that your policy owners wrote. If you use `--user`, those personal copies [replace a repo's own skills](https://code.claude.com/docs/en/skills) with the same names in every project, and they do not update themselves. Skip it if people work mostly in the product repo.

**To add the plugin to your own account,** open **Customize > Plugins > Add > Add marketplace**, choose to add from a repository, and enter `<owner>/<repo>`. Then add the `ai-sdlc` plugin. Updates can take a while to arrive, so check for them there if a change matters right away.

**On Team and Enterprise plans,** an organization owner can [sync the plugin from GitHub](https://support.claude.com/en/articles/13837433) for everyone. Your repo must be private or internal.

**Check who can install the plugin.** Installing it in Claude Code copies the whole repo, including your intents and specs. If some people should not read those, give them a plugin from a separate repo that holds only the skills.

A plugin brings only the skills to a chat. Connect the repo through a GitHub connector or a project too, so that Claude can read the templates, the rubric and the approved documents. Someone also has to save the finished file in the repo, so Claude Code is the simpler choice for people who write intents and specs often.

## Taking requests from the rest of the company

Intake has two steps, because the people who have a problem are often not the people who can build a business case.

| | `submit-product-request` | `write-intake` |
| --- | --- | --- |
| **For** | Anyone with a problem or an idea | The PM |
| **Covers** | The problem, its size, today's workaround and any deadline | The business case, the target, the rubric answers and the reviews that apply |
| **Result** | A one-page request in the tool your team uses, such as a form, a ticket queue or a channel | An intake in this repo that links back to the request |

`submit-product-request` needs no files from this repo, so people can use it in a Claude chat. They never need access to git.

**Choose where requests go,** and fill it in once under "Where requests go" in the skill. People are not asked.

| Setup | What the person does | What you need |
| --- | --- | --- |
| **A queue that Claude can write to** | Says yes, and the request is in your queue | A tool that Claude can connect to, such as Airtable, Asana, Linear, Notion or Slack, or the issues or work items in your git platform. Each person connects their own account. |
| **A link** | Opens your form or ticket page, and pastes the request | Any form or ticket tool |

**Check who can see the queue.** Anyone can read the issues in a public repo.

In a table, these columns are enough: title, from, date, request, status, assigned to and a link to the intake. Create these statuses when you set up the queue, or ask your AI assistant to do it. Use labels if your tool has no status field.

| Status | When it is set | What it tells the requester |
| --- | --- | --- |
| **New** | The request is sent | Nobody has looked at it yet |
| **In review** | A PM picks it up in `write-intake`, which also assigns it to them | Someone has it |
| **Approved, Parked or Declined** | The decision is recorded and merged | The decision, with a short reason |

### Sharing the request skill with coworkers

Set up the queue first, and send one request yourself to check that it arrives. Then choose how each group gets the skill:

| What they use | How to share it |
| --- | --- |
| **Claude** | Put only `submit-product-request` in a small plugin, and have an organization owner [add it for everyone](https://support.claude.com/en/articles/13837433). A plugin made from this repo would give them a copy of your intents and specs too. |
| **Another AI tool** | Paste the text of [`SKILL.md`](skills/submit-product-request/SKILL.md), without the block between the `---` lines, into the instructions of a shared assistant. We have tried it only with Claude, so test it first. |
| **No AI tool** | Make a form with the questions listed in the skill, and send its entries to the same queue. We have not tried this yet, so send a test entry first. |

- **Keep one source.** This repo holds the real version of the questions. Name someone who updates the other copies when it changes.
- **Plan for people who cannot reach the queue.** Everyone who sends a request from an AI tool needs access to the queue. Without it, the skill gives them your link, so fill in both lines.
- **Keep the announcement short.** For example: "Do you have a problem or an idea for the product team? Ask Claude: 'I have a request for the product team.' It takes about five minutes, and you do not need a solution."
- **Close the loop.** People stop sending requests when nothing comes back, so update the status and give the reason when a request is parked or declined.

A clear request is not a proven one. The PM still checks the facts in `write-intake`.

## Changing a skill

Edit the skill in `skills/`, run `python scripts/sync_skills.py`, and commit the updated copies with your change. A check fails the pull request if you forget.

## Getting updates from ai-sdlc

A repo made from a template is not connected to it. Link yours once, and each later update becomes an ordinary merge that keeps your own changes. You can also ask your AI assistant to follow these steps.

**Link it once,** before your first update. Replace `v0.4.0` with the version at the top of the `CHANGELOG.md` in your repo. This step changes no files.

```
git remote add template https://github.com/paullang/ai-sdlc.git
git fetch template --tags
git switch -c update-template
git merge -s ours --allow-unrelated-histories -m "Link to ai-sdlc" v0.4.0
```

**For each update,** fetch the new version and merge it. For the first one, stay on the branch from the step above. After that, start a new branch from `main`.

```
git fetch template --tags
git merge v0.5.0
python scripts/sync_skills.py
python scripts/score.py
```

- **If git reports a conflict,** you and the template changed the same lines. Keep your version in `context/`, and keep your policy owners' rules in `skills/`. Then run the two scripts, and commit.
- **If the conflict is in `.claude/skills/` or `.agents/skills/`,** do not fix it by hand, because those are copies. Settle any conflict in `skills/` first, then rebuild them:

  ```
  git checkout --ours -- .claude/skills .agents/skills
  python scripts/sync_skills.py --force
  ```

- **Merge the pull request with "Create a merge commit".** Squashing or rebasing removes the link.

## Using it with other tools

- **Codex, Cursor and GitHub Copilot** read the skills from `.agents/skills/`.
- **Any tool that supports it** reads [`AGENTS.md`](AGENTS.md) for the rules of this repo. `CLAUDE.md` only imports that file, so there is one source of truth.
- **If a tool does not support skills,** ask it to open `skills/<name>/SKILL.md` and follow it. The skills are plain Markdown.

## Using another git platform

The documents, the skills and the Python scripts work with any git host. The checks, the code owners and the template button are set up for GitHub.com. This table shows what to use instead. It comes from each platform's documentation in January 2027, and has not been tested on these platforms.

| | Azure DevOps | GitLab | Bitbucket Cloud |
| --- | --- | --- | --- |
| **Create your repo from this one** | [Import repository](https://learn.microsoft.com/en-us/azure/devops/repos/git/import-git-repository) | [Repository by URL](https://docs.gitlab.com/user/project/import/repo_by_url/) | [Import repository](https://support.atlassian.com/bitbucket-cloud/docs/import-a-repository/) |
| **Approvers for each folder** | The [Automatically included reviewers](https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies) policy, set to Required | [`.gitlab/CODEOWNERS`](https://docs.gitlab.com/user/project/codeowners/), on Premium or Ultimate | [`.bitbucket/CODEOWNERS`](https://support.atlassian.com/bitbucket-cloud/docs/set-up-and-use-code-owners/), which suggests reviewers |
| **Make the checks required** | The Build validation policy, set to Required | The "Pipelines must succeed" setting | [Merge checks](https://support.atlassian.com/bitbucket-cloud/docs/suggest-or-require-checks-before-a-merge/), which block a merge only on Premium |
| **Pull request template** | [`.azuredevops/pull_request_template.md`](https://learn.microsoft.com/en-us/azure/devops/repos/git/pull-request-templates) | A file in [`.gitlab/merge_request_templates/`](https://docs.gitlab.com/user/project/description_templates/) | The default description, in the repository settings |
| **Keep the link to this template** | Basic merge (no fast-forward) | [Merge commit](https://docs.gitlab.com/user/project/merge_requests/methods/), without squashing | [Merge commit](https://support.atlassian.com/bitbucket-cloud/docs/merge-a-pull-request/) |
| **Queue for requests** | Azure Boards work items | GitLab issues | Your tracker, such as Jira |

**Make your copy private** when you import it. An imported repo keeps this repo's history, so skip "Link it once" when you [get updates](#getting-updates-from-ai-sdlc).

**To run the product checks,** use these commands in your pipeline for each pull request. Fetch the full git history first, and stop at the first command that fails.

```
python -m pip install -r requirements.txt
python engineering-kit/ci-examples/lint_skills.py
python engineering-kit/ci-examples/check_approvals.py --base origin/main
python scripts/sync_skills.py
python scripts/score.py
git add --intent-to-add -- .claude/skills .agents/skills
git diff --exit-code -- .claude/skills .agents/skills backlog.csv
```

Add a secret scan too, with [gitleaks](https://github.com/gitleaks/gitleaks) or the scanner that your platform provides.

**On GitHub Enterprise Server,** the setup is the same as on GitHub.com. Ask your administrator whether workflows can use [`actions/setup-python`](https://docs.github.com/en/enterprise-server@latest/admin/managing-github-actions-for-your-enterprise/managing-access-to-actions-from-githubcom/about-using-actions-in-your-enterprise) and the gitleaks container image.

**Claude supports some hosts more than others.** Claude Code on your computer works with a clone from any host. Claude.ai/code opens repos [on GitHub.com](https://code.claude.com/docs/en/claude-code-on-the-web), and on GitHub Enterprise Server with a Team or Enterprise plan. An organization owner can sync the plugin [from GitHub or GitLab](https://support.claude.com/en/articles/13837433), or upload it as a ZIP file.

## Prioritization

Intakes store attribute values, and the script calculates the scores. Changing the rubric therefore re-ranks every open intake at once.

| Command | What it does |
| --- | --- |
| `python scripts/score.py` | Scores every open intake (submitted or parked) and writes the ranking to `backlog.csv` |
| `python scripts/score.py <intake.md>` | Checks and scores one intake, lists the reviews that its spec will need, and does not change any file |
| `python scripts/score.py --approve <intake.md>` | After the approver decides, sets the status to approved, and records the score and the rubric version. The script never changes that record afterward. |

**Any pull request that changes `context/rubric.yaml` must include the regenerated `backlog.csv`.** Increase the `version` in the rubric when the scoring changes, run `python scripts/score.py`, and commit both files. Reviewers can then see how the change affects the ranking, and not only the weights.

Regenerate `backlog.csv` when you add, change or approve an intake too. If two pull requests conflict in that file, run the script again and do not merge it by hand.

## One product or many

Start with one repo. Split it only when you have a reason to.

| Your situation | Suggested setup |
| --- | --- |
| **One product or team** | Use this repo as it is. |
| **Several products** | Add [a folder for each product](intents/README.md#folder-layout) in `intents/`. Everyone shares the skills, the rubric and one number sequence, so leadership can compare work across products. |
| **Some plans must stay private from the rest of the company, or business units need different rubrics** | Give each group its own repo, because GitHub controls who can read a repo but not a single folder. Keep one repo as the source of the skills, and copy its `skills/` folder to the others when it changes. Then run `python scripts/sync_skills.py` in each one. |

In every setup, give the skills one overall owner who keeps them consistent, and give each review skill to the team that owns the policy. [`.github/CODEOWNERS`](.github/CODEOWNERS) is laid out this way.

## Where to keep things

| Tier | What belongs there | Where |
| --- | --- | --- |
| **Drafts** | Unfinished work and rough notes | `drafts/`, which git ignores. You can [share one draft](intents/README.md#drafts) on its own branch. |
| **Product artifacts** | Intakes, intents, specs, plans and decisions | This repo |
| **Sensitive data** | Customer names, recordings, contracts and personal data | Your approved system. Keep only a link here. |

Git keeps everything that was ever committed, even after you delete the file. Use a secret scanner that runs before each commit, such as gitleaks. The engineering kit has a [ready-made configuration](engineering-kit/ci-examples/pre-commit-config.yaml).

## Linking to your tracker

Your tracker stays the system of record for the delivery of work. This repo holds what was decided and why.

- **The epic** links to the spec at a commit SHA, so that everyone can see the exact version that was approved.
- **Each story** carries the spec ID and the acceptance criteria that it covers, for example `SPEC-013A AC-2`.
- **Pull requests and tests** in the [code repo](engineering-kit/README.md) use the same IDs, so you can follow a requirement from the intake to the test that proves it.

## Metrics

Measure your current process first. Without a baseline, you cannot show that anything improved.

| Metric | What it tells you |
| --- | --- |
| **Intake to approved spec** (days) | How quickly an idea becomes something that engineering can plan |
| **Requirements escape rate** | How many problems come from a missing or unclear requirement |
| **Post-approval spec churn** | How much changes after everyone agreed |
| **Outcome hit rate** | How often a feature reaches the target set at intake |

The [metric definitions](metrics/definitions.md) explain how to calculate each one and how to take a baseline. They also cover guardrail and DORA metrics.

## What is in the repo

| Folder | Contents |
| --- | --- |
| [`context/`](context/) | Product, systems, personas, glossary and the rubric |
| [`templates/`](templates/) | Intake, intent, spec, plan, decision record and retro |
| [`skills/`](skills/) | 6 workflow skills and 16 review skills |
| [`intents/`](intents/README.md) | One folder for each piece of work, and the rules for IDs |
| [`decisions/`](decisions/README.md) | Decision records |
| [`metrics/`](metrics/definitions.md) | Metric definitions |
| [`engineering-kit/`](engineering-kit/README.md) | Starter files that engineering copies into code repos and owns |
| [`ops/`](ops/) | Templates for instrumentation, outcome reviews, incidents and runbooks |

Changes are listed in the [changelog](CHANGELOG.md). The license is [MIT](LICENSE).
