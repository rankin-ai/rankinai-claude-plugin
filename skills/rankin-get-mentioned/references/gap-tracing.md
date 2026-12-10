# Gap tracing: from what AI says to the page behind it

Shared by every Rankin skill. Use it whenever an answer, an aspect, an attribute or a hallucination alert shows something that hurts the brand. A list of problems is not the deliverable. The deliverable is: **what AI says, where it most likely comes from, whether that can be fixed, and what to do if it can't.**

Why it works: assistants that search the web build each answer from a handful of pages. Rankin AI stores those pages with every answer. So a harmful statement can often be walked back to a page, and a page is something a brand can act on.

## 1. What is worth tracing

| Signal | Where it shows in Rankin AI |
|---|---|
| A negative or hedged statement ("potential drawbacks", "however", "some clients note") | The answer text in `get_prompt_responses`; negative attributes in `get_semantic_attributes` (`sentimentCategory: negative`); low aspects in `get_semantic_aspects` (`sortBy: brandAvgScore`, `sortOrder: asc`) |
| A wrong or outdated fact | `list_hallucinations`; or two answers that give different numbers for the same thing |
| The wrong company (a similarly named business mixed in) | Sources in the answer that belong to another entity; attributes that don't fit the brand |
| A strength AI gives a competitor and not the brand | `get_semantic_gap` with `competitor`; competitor-leading attributes |
| The brand missing where rivals are named | `list_sources` with `mention_status: not_mentioned` (this one routes to rankin-get-mentioned) |

Low aspect scores need care: the aspect tool returns the most positive excerpts first, so a low average with positive excerpts means the negative ones are further down. Read the answers for that prompt instead of guessing.

## 2. The trace, step by step

1. **Pin the statement.** Quote it in under 15 words, with the prompt, the assistant and the date.
2. **Count it.** How many answers, on how many days, in which assistants? One answer is an anecdote; say so. Three or more across days is a pattern worth acting on.
3. **Get the sources of that answer.** `get_prompt_responses` (`prompt_id`, `provider_id`, `limit: 1` to `3`) returns each answer with its `sources` (domain, URL, title). Keep `limit` low: answers are long.
4. **Shortlist the pages** that could carry the statement: review platforms for opinions, the brand's own pages for facts, directories for company data, articles for comparisons. Skip pages that are plainly about something else, but note them (see wrong entity below).
5. **Open the candidates** (up to five per statement) and look for the statement or the fact behind it.
6. **Give a verdict with a confidence level:**

| Verdict | Meaning |
|---|---|
| **Found** | The page says it. Give the page, the date on it, and a short excerpt |
| **Likely** | The page covers the topic and is cited by the answer, but the exact statement is not visible (hidden reviews, paywall, page changed) |
| **Wrong entity** | The cited page is about a different company with a similar name |
| **No source found** | None of the cited pages carries it. The assistant may be answering from memory or stitching it together |

When you show a verdict to the user, use plain words: "confirmed on the page" (Found), "probably from this page" (Likely), "a different company" (Wrong entity), "no page found" (No source found).

Never present "Likely" or "No source found" as "Found". If a page could not be opened, say "not opened".

## 3. Can it be fixed? Decide by where it lives

| Source | Can the brand change it? | What to do |
|---|---|---|
| The brand's own page | Yes | Correct or update it, date the change, state the right fact plainly near the top. Content Hub can produce the corrected page |
| The brand's profile on a directory or review site | Yes | Update the profile (services, pricing model, locations, year). Complete it if thin |
| A customer review | No, and never try to remove an honest one | Reply publicly and specifically. Fix the cause if it is real. Ask recent, relevant clients for reviews that speak to the same point. Never write or buy reviews |
| An editorial article, factually wrong | Sometimes | Ask the editor for a correction with evidence. Short, polite, one ask |
| An editorial article, opinion or old comparison | Rarely | Cover it: get the current picture onto other pages AI cites for the same questions (Get a quote or outreach), and publish the brand's own answer |
| A forum or Reddit thread | No | A named team member answers honestly in the thread, saying who they work for. Answer the concern first |
| A competitor's page | No | Cover it: an honest comparison page on the brand's site, plus independent pages that give the other side |
| Wrong entity | Indirectly | Make the brand unmistakable: one consistent name, a clear "who we are" line with industry and location on key pages and profiles, claim the brand's own profile on the platform where the other company appears. Add the confusable names to the brief and check the brand's aliases do not include them |
| No source found | No page to fix | Cover it: state the correct, current fact clearly on the brand's own pages and profiles, and on the placements it earns |

**"Cover" means giving assistants a better page to read on the same point, not hiding the old one.** If the negative statement is true and fair (for example, "expensive for very small teams"), do not try to bury it. Address it: say who the product is for, show the cheaper option if there is one, and let the context stand next to the criticism.

Brand Facts belong in every case as the tracking step, not the fix: a saved fact lets Rankin AI flag the statement when it appears again and shows when it stops. It does not change what AI says.

## 4. How to present each gap

Keep it to the three gaps that matter most. For each:

```markdown
### <The statement in plain words>
**AI says:** "<excerpt under 15 words>" (<assistant>, <date>; seen in <n> of <m> answers to "<prompt>")
**Where it comes from:** <page and site>: **Found / Likely / Wrong entity / No source found**. <one line of what the page shows, or what could not be checked>
**Can it be fixed?** <Yes: how. / Not directly: why.>
**Do this:** <one or two concrete steps, the first one doable this week>
**In Rankin AI:** <the feature that helps: Brand Facts to track it, Get a quote for a covering placement, Content Hub for the page, Sources to watch the page>
**How we'll know:** <the statement stops appearing in answers to this prompt; check in 30 days>
```

End with what was not checked and why.

## 5. Limits and honesty

- Tracing costs reads. Do three statements well, not ten badly. Offer to continue.
- An answer's source list shows what the assistant looked at, not which sentence came from which page. The page-level verdict is yours; label it.
- Assistants change answers day to day. A statement seen once on one day may never repeat.
- Do not quote more than a short excerpt from any page, and never reproduce a review in full.
- Nothing here removes a statement from AI answers on a schedule. Changes usually take weeks to show. No guarantees.
