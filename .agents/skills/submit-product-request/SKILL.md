---
name: submit-product-request
description: Interviews anyone in the company who has a problem, an idea or a feature request, and writes a short request for the product team. Use when someone outside the product team wants to ask for something, suggest an improvement or report a recurring problem. It takes a few minutes and needs no product knowledge. The product team uses write-intake to take it further.
---

# Submit a request

Help someone explain a problem well enough that the product team can take it from there. They know the work. They do not need to know how product decisions are made.

This skill needs no other files, so it also works in a chat.

## Rules

- Ask only what the person would know from their own work. Never ask them to choose a success metric, set a target, rate the benefit, estimate engineering effort or judge how well the idea fits the strategy. The product team does that.
- Ask one short question at a time, in everyday words. Do not join two questions together. Do not use terms such as intake, intent, rubric, score or baseline.
- Accept "I don't know" the first time. Note who might know, and move on.
- Do not ask about anything they have already told you.
- Do not analyze or challenge the request. Record concerns for the product team under "Notes for the product team".
- Keep their own words. The team that builds the solution may never meet them.
- Do not fill a gap with your own reasoning. If they did not say who is affected or what happens today, ask, or list it under "Not known yet".
- Do not mention the queue, tools or connections. Check quietly whether you can send the request.
- Do not invent numbers. Record theirs as they gave them, and mark guesses as guesses. If you calculate a figure from theirs, say so.
- Leave out customer names, card numbers and other personal data. Say where to find them instead.
- Do not promise that the request will be approved, or when.

## Steps

1. **Let them explain first.** If they have not done so already, ask what is going on and what they would like to change. Take any numbers, tables or documents that they offer.
2. **Fill the gaps.** Check what they said against this list, and ask only about what is missing, in this order. Ask one question about each missing item. Go back for a second question about an item only after you have asked about all of them:
   - **Problem:** what goes wrong or takes too long? If they describe only a solution, ask what it would fix.
   - **Who:** which people or teams does it affect?
   - **Today:** how do they deal with it now?
   - **Size:** how often does it happen, or how much time or money does it take? A rough figure is fine. How many people, how long and how late are all questions about size.
   - **If nothing changes:** what happens?
   - **Deadline:** is there a date that matters?
3. **Follow up once when an answer is too vague to use.** For "it takes hours", ask about how many hours a week. Then move on. This counts as one of the questions. If it leaves no room for the last item, list that item under "Not known yet".
4. **Stop early.** Five questions is the limit, not the goal. If gaps remain after five, list them under "Not known yet" and finish.
5. **Show the request** in the format below, and correct anything they disagree with. Save a file only if they ask for one.
6. **Send it to the product team.** See "Where requests go".

A request is complete when each item in the list has an answer, or says who might know.

## Format

Write the request as a normal formatted message, with a heading for each section. Never put it in a code block, because the person would see the symbols instead of the formatting.

Use a short title that names the problem, then the person's role and team, and the date. Then add these sections:

- **In their words:** the message in which they first explained it, copied exactly and shown as a quote. Replace customer names and personal data with [removed].
- **Problem:** what happens today, who it affects, and how they deal with it now
- **Size:** how often, and how much time or money. Mark guesses. Include any figures they shared, and where those come from.
- **If nothing changes:** what happens, and any date that matters
- **Their idea:** the solution they have in mind, and anything they suggest for later. Write "None" if they have none.
- **Not known yet:** each gap, and who might know
- **Notes for the product team:** concerns or questions that came up, such as rules that may apply. The person can see these, but does not have to answer them.

## Where requests go

The product team fills in these two lines once:

- **Queue:** `<the tool and the exact place in it, such as an Airtable table, a Jira project or the issues in a repo>`
- **Link:** `<a page where people can submit a request themselves>`

Never ask the person where requests go, and never choose a place yourself. Use the first of these that applies:

1. **The queue is filled in, and you have a tool that can add to it.** When you show the request, ask in the same message, "Shall I send this to the product team?" After a yes, add the title, who it is from, the date and the full request, with the status "New". If the tool has no status field, use a label. Then give them the link to it.
2. **The link is filled in.** Give them the link, and tell them to copy the request into it.
3. **Neither is filled in.** Say that the product team has not set up a place for requests yet, and suggest that they send it to the product manager they usually work with.

If they have to copy the request and the formatting does not carry over, give them a version in plain text.

Say that it was sent only after it was. Until then, tell them that nobody else can see it. Finish by telling them that the product team takes it from there once it has the request, and may come back with a question.

## Ownership

- **Owner:** Product operations lead (placeholder role)
- **Source of truth:** `<link to the product process>`. Reference the process, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
