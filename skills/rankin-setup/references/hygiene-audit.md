# Hygiene audit: is the tracking telling the truth?

Run this when numbers look odd, before a strategy, or every couple of months. Output is a short list of problems with evidence and a fix for each, then one change list to approve.

## Checks

| # | Check | How | Problem when | Fix |
|---|---|---|---|---|
| 1 | Branded share | `list_prompts`; flag prompts containing the brand name or an alias | More than half of prompts are branded and the goal is category visibility | Add unbranded prompts; move branded to their own topic |
| 1b | Branded coverage | Same | No branded prompts at all: nothing shows what assistants say about the brand by name, and sentiment and hallucination checks have little to work on | Add a small branded topic (reviews, pricing, "is it good", "what is <brand>") |
| 2 | Coverage of the buyer's questions | Compare prompt types with `prompt-design.md` and the brief | No recommendation or comparison prompts; a priority product has none | Add them |
| 3 | Empty or thin topics | `list_topics` | A topic with no prompts, or with one | Add prompts or delete the topic (prompts are kept and become uncategorized) |
| 4 | Uncategorized prompts | `list_topics` (`topicIds: uncategorized`) | Any | `move_prompts` |
| 5 | Near-duplicates | Compare prompt texts | Two prompts differ by a word or two | Pause one |
| 6 | Off-category prompts | `get_prompt` → `allMentionedEntities` (brand and tracked competitors only) | Neither the brand nor any tracked competitor appears over 30+ answers | Rewrite or pause |
| 7 | Sample size | `responseCount` per prompt | Under 30 in the window being reported | Wait, or widen the window; do not rank by it |
| 8 | Assistants | `get_dashboard_visibility` → `perProvider`; `get_license_summary` → `providers` | An assistant with no answers in the period | Leave it out of averages. If the plan offers an assistant the brand does not run on, mention once, neutrally, that it can be added if it matters to their buyers. Do not describe a gap as a fault |
| 9 | Competitors | `list_competitors`; `get_prompt` → `allMentionedEntities`; `get_dashboard_citations` → `citationLeaderboard`; entities in `get_prompt_responses` (`limit: 2`) | A tracked competitor never appears (often a misspelled name, especially if its domain is heavily cited); or a rival seen in answers or among the most cited domains is not tracked | Fix the spelling, add or replace (ask) |
| 10 | Aliases and entity variants | `get_brand` → `aliases`; entity lists and `competitorsCited` | Aliases are empty or miss common spellings (with and without a space, the domain); a 0% mention rate with empty aliases is not yet trustworthy. Or the brand or a competitor appears under several spellings or as product names | Add aliases (`update_brand`, full list); group variants when counting |
| 11 | Misclassified mentions | `get_prompt_responses` on a suspicious prompt | The brand is tagged as a competitor, or a common word is tagged as the brand | `edit_response_mention` (cannot be undone; ask, and do it only for clear cases) |
| 12 | Stale results | `get_sync_status` | `configChecksum` differs from `dataChecksum` | `rebuild_brand_data`, then poll `get_sync_status` |
| 13 | Region and language | `list_prompts` → `targetRegion`, `executionMode`; `list_countries` | Prompts run in a market the brand does not sell in, or in the wrong language | New prompts in the right region (region is set when adding) |
| 14 | Facts and alerts | `list_brand_facts`, `get_alert_config` | No facts; outdated facts; alerts off | Build the facts list; turn alerts on |
| 15 | Ignored sources | `list_ignored_sources` | A rule hides sources that matter | Review with the user |

## Output

```markdown
## Tracking audit: <brand>
Verdict: <reliable | usable with caveats | not reliable yet>, because <one line>.

| # | Problem | Evidence | Effect on your numbers | Fix |
|---|---|---|---|---|

Proposed changes (need your yes): <numbered list with what each uses from the plan>
```

Explain the effect in the user's terms: "Because 3 of your 4 prompts are about one city, the dashboard mostly describes that city." Then apply approved changes, verify with `preview_prompt_run`, and note in the brief that numbers before and after this date are not directly comparable.

## Other checks

- **Facts that read like opinions** ("<brand> is the best...", "<brand> is ethical"). Often deliberate: positions the brand wants AI to hold. Ask once whether they are meant that way; if yes, suggest the "Position:" label and leave them. Never "correct" them on your own.
- **A platform, parent company or partner AI keeps naming** (the software the product runs on, a marketplace, a group company). Ask the user whether to treat it as a rival, a partner or part of the brand (an alias or product), then set it up that way.
- **A rival whose name is an everyday word or a common phrase** ("Outreach", "Monday", "Luxury Serviced Apartments"). Its count can include every use of the words. Check two answers: if the product is not actually named, say neutrally that its count runs high, and ask whether to keep it.
- **Rivals from another category** with almost no mentions over 30 days, and **empty topics**: propose removing them.
- **Questions not in any topic**: propose topics and move them (`move_prompts`); their history stays.
- **A question an assistant keeps misreading** (it answers something else, such as designing an app, and names no one): its count is low for the wrong reason. Read one answer per assistant; if it is misread, propose a clearer wording as a new question and pausing the old one.
