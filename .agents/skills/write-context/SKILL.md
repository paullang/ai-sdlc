---
name: write-context
description: Drafts or updates the shared context files (product-context.md, systems.md, personas.md and glossary.md) by interviewing the PM and reading documents they share. Use when setting up a new product repo, when the context files are still stubs, or when the strategy, customers, systems or personas change. It does not change the prioritization rubric.
---

# Write the context

Record what the product is, who it serves, where it is going and which systems it runs on. The other skills read these files, so a mistake here spreads to every intake, intent and spec.

## Before you start

Open the four files in `context/`: `product-context.md`, `systems.md`, `personas.md` and `glossary.md`. If you cannot find them, ask where the team keeps them.

Then ask the PM these two questions, unless you already know the answers:

- **What already exists?** Strategy documents, research, a product page and a support glossary all save time.
- **Who can read this repo?** If it is public or widely shared, agree on what to leave out, such as revenue, unannounced plans, contract terms and the names of internal systems. If the PM is not sure about something, leave it out and list it when you finish.

Source documents often hold customer names and financial details. If the PM wants to put them in the repo folder, use `drafts/`, which git ignores. If they are anywhere else in the repo, tell the PM before anyone commits them.

## Rules

- Use only what the PM tells you or shares. Do not fill a gap with general knowledge about the company or its industry.
- Do not choose between sources that disagree. Show the PM both, and let them decide.
- Write "Open question:" where something is unknown, with the role of the person who can answer it. If nobody knows who that is, write "owner not known".
- Keep customer names and other personal data out of the files. Link to where they are stored.
- Link to regulations, contracts and policies. Do not copy or interpret them.
- Keep each file short. `product-context.md` should fit on about one page.

## Steps

Read the shared documents first, so that you ask only about what they leave out. Ask one or two questions at a time.

1. **Draft the product and customers sections.** Ask who pays for the product and who uses it, because they are often different people.
2. **Draft the strategy section.** This matters most, because every intake is scored against it. Ask for:
   - the current goals, how each one is measured and the period it covers
   - what the team has chosen not to do, and why. People often leave this out.

   If a goal is too broad to rule anything out, say so and ask for a sharper one.
3. **Draft the constraints section.** Ask which regulations, contracts, platforms or commitments limit what the team can build.
4. **Draft the systems list.** Ask which systems make up the product, which repo each one is in and which team owns it. Write one line for each. If the PM does not know, name the engineering lead as the person to ask. If there is no code yet, leave the table empty.
5. **Draft the personas.** Cover up to five people, and ask what evidence supports each one. If there is none, write "Assumption, not yet researched" on the evidence line. One persona based on research is worth more than several guesses.
6. **Draft the glossary.** Collect terms that came up in the interview and could be misread. Ask the PM to confirm each definition.
7. **Read it back.** Show the PM each draft, and correct it before you save.

If the PM has little time, finish `product-context.md` first. The team needs it before the first intake, the personas before the first intent, and the systems list before the first spec.

If the repo covers several products, give each one its own part in `product-context.md`, and share the other files.

## When the files already have content

Ask only about what is changing, and show the difference before you save. Leave the other files alone, even if they are still stubs.

- Point out any other text that the change makes doubtful, and let the PM decide.
- If the goals changed, list the open intakes in `backlog.csv` whose `strategic_alignment` may no longer be right. Do not change them yourself. Suggest that the PM reviews each one with its submitter.

## When you finish

1. Remove the paragraph that calls the file a stub, and the hints you have answered. Keep them in any section that is still empty.
2. Tell the PM which open questions remain, and which statements are assumptions.
3. Remind the PM to agree on the weights in `context/rubric.yaml` with the people who approve intakes.
4. Suggest a pull request, so that the people who own the strategy can review it.

## Ownership

- **Owner:** Product operations lead (placeholder role)
- **Source of truth:** `<link to the product strategy>`. Reference the strategy, and keep only a summary in `context/`.
- **Last reviewed:** Not yet reviewed by an owner
