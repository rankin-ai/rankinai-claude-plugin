# Kickoff: the briefing that makes the strategy fit

A plan is only as good as its fit with the user's goal and with what their team can actually do. Rankin AI holds the data; the user holds the context. Kickoff joins the two into the Visibility Brief.

## Principles

- **Prefill first.** Pull `get_brand`, `list_topics`, `get_license_summary` and the snapshot numbers, and show what you already know. Ask the user to confirm or correct, not to type it again.
- **Ask what changes the plan.** Each question below exists because a different answer leads to a different plan. If an answer would not change anything, skip the question.
- **Two short rounds, not a form.** Round 1 is the three essentials. Round 2 is asked only where the data leaves a real choice. If the assistant has a multiple-choice question tool, use it.
- **Make questions pointed with their data.** "<Competitor> is named in 99 of the 120 answers to your top category question and you in 3. Is that the competitor to beat, or is someone else the real rival?" beats "Who are your competitors?"
- **Accept "you decide".** Then choose the default, say which, and mark the brief "draft".

## Round 1: the three essentials

1. **Goal.** Offer the menu; allow one primary and one secondary.
   - Win category recommendations ("best X", "top tools for Y")
   - Defend how AI describes us (reviews, "is X good", comparisons)
   - Fix wrong facts AI states about us
   - Enter a new market or language
   - Launch or reposition a product
   - Report to a boss or client
2. **Buyer.** Who asks AI about this category, and what do they ask? Ask for the role, the company type and two or three real questions a buyer would type. Offer what the tracked prompts suggest and let them correct it.
3. **Capacity.** What can the team do in the next 30 days? Offer a quick pick list:
   - Outreach and digital PR: who can write to editors and publishers, and how many hours a month (or none)
   - Content: who writes, how many pieces a month
   - Website changes: who can edit pages, how fast
   - Community, video, customer reviews: what is realistic
   - Any limits: regulated claims, legal review, sites or tactics that are off the table

## Round 2: only where the data leaves a choice

Ask at most four of these.

| Ask when | Question | Changes |
|---|---|---|
| Several markets or languages tracked, or none besides the default | Which markets matter most this quarter? | Region of prompts and which cited pages to target |
| More than one product or topic | Which product or topic should win first? | Which topics the plan concentrates on |
| Tracked competitors differ from who appears in answers | I see X in your answers far more than your tracked competitors. Should we add them? | Competitor set, share of voice, gap list |
| Goal involves reputation or positioning | Which three things should AI say about you? Anything it must not say? | Attribute targets in the Semantic Hub |
| Goal involves facts | What does AI get wrong today, as far as you know? | First facts to add |
| Goal is reporting | Who reads it, how often, and what decision do they make from it? | Report format and cadence |
| Always, last | What result by what date would make this a success? | Success metric and check dates |

## What each answer changes in the plan

| Answer | Effect |
|---|---|
| Goal: win category recommendations | Weight unbranded prompts; link building for AI search leads; comparison and "best for" content second |
| Goal: defend reputation | Weight branded prompts ("reviews", "is it good", "vs"); trace negative claims to their source pages; review platforms and corrections on the pages behind the claims |
| Goal: fix facts | Brand Facts and hallucination triage lead; then fix the source pages |
| Goal: new market | Add the country, localized prompts, and target cited pages in that market |
| Goal: launch | New topic and prompts for the product; facts for the product; getting named on category pages before launch day content |
| Outreach capacity: yes | Start outreach to the top pages in week 1 |
| Outreach capacity: none | Keep the target list for later; lean on profiles the brand controls and on owned content |
| No writer | Use Content Hub drafts and optimization, fewer pieces, user reviews before publishing |
| No site access | Skip site audit fixes for now; note them for later |
| Regulated industry | Every claim checked against Brand Facts; no review solicitation without compliance sign-off |

## Finish

Write the brief with the template in `visibility-brief.md`, baseline included; you print it for the user at the end of the conversation. Show the user a five-line summary of what you understood and ask for one confirmation. Then go straight to Diagnose; do not make the user ask.
