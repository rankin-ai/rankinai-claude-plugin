# Sections, metrics and the calls behind them

Pull only what the chosen sections need. Every call below takes the `brand_id` and the report's period; add the country when one is chosen. Tools not in the core list are reached with `find_tools` (one-word query) and `call_tool`.

## The light call list

| Section | Call | Use |
|---|---|---|
| Scope | `list_topics`, `list_prompts` | Question and topic counts, branded vs unbranded, answers per topic |
| A Mentions | `get_dashboard_visibility` | Mention count and total, per assistant, daily position score, trend |
| B Position | `get_dashboard_visibility` | `positionScore` in the daily trend |
| C Share of voice | `get_dashboard_share_of_voice` | Competitive share, brand voice share, 7-day rolling series, brands named but not tracked |
| D Topics | `list_topics` | Per topic: questions, answers, mentions, top rival |
| E Citations | `get_dashboard_citations` | Citation rate, top 15 cited sites with change |
| E totals | `list_sources` with `sort: urls`, `order: asc`, `limit: 1` | Read `stats` only: cited pages, sites, new sites, citations |
| E types | `get_sources_breakdown` | By site type and page type |
| Targets | `list_sources` filtered to editorial sites and list or comparison pages where the brand is not mentioned, small `limit` | Pages to get named on |
| Movers | `get_sources_trends` | Emerging and declining sites, Reddit and YouTube |
| F Sentiment | `get_semantic_aspects` (`limit` 3 or less), `get_semantic_attributes` (`limit` 5 or less) | Weakest and strongest aspects |
| F Accuracy | `get_dashboard_hallucinations`, `list_brand_facts` | Wrong statements, facts saved |
| G Site | `list_site_audits`, `get_dashboard_eeat` | Last audit date, scores |
| Actions | `get_quote_context` | The user's own quote allowance and what is used |
| Style | `get_white_label_settings`, `get_white_label_logo` | Saved report style |

Hazards (details in `rankin-rules.md`): never call `list_sources` or `get_semantic_gap` without filters; the site leaderboard is by domain (15 rows) and that is the default. A page-level leaderboard is heavy on the user's usage, so offer it only if asked and say so.

## Metric wording

Use these one-line explanations the first time a metric appears. Keep the count next to the number.

| Metric | Say |
|---|---|
| Mention rate | How often AI names you when it answers these questions. "X of Y answers." |
| Position score | 0 to 100: how prominently AI places you in the answers that name you. 100 means named first. |
| Competitive share of voice | Of every time AI named you or one of your tracked competitors, the share that was you. Lead with this one. |
| Brand voice share | Of every brand AI named in these answers, including ones you don't track, the share that was you. Show second. |
| Citation rate | Of all the pages AI linked as sources, the share that were yours. "X of Y citations." A few percent is normal: always add your rank among cited sites and the top site's share. |
| Brand presence, AI visibility score | Don't show. They blend several metrics and explain little; if the reader asks, say what they combine and show the parts. |
| Cited pages / sites | Different pages and different sites AI linked in the period. |
| Sentiment | How AI talks about you in answers that mention you, by aspect (price, support, features...). |
| Accuracy | Statements in AI answers that contradict the Brand Facts you saved. Facts only let Rankin AI find wrong statements; they do not change what AI says. |
| E-E-A-T and technical score | From Rankin AI's Site Audit: how trustworthy and how readable for AI your pages are. Give the audit date. |

Share of voice chart: use the 7-day rolling series (daily samples jump around; the rolling line shows direction). One line for the brand, up to three rivals, dashed for anything secondary. Caption: "7-day rolling average".

## Section notes

**Scope page.** Questions, assistants, days, answers as four number cards. Then three short cards: which questions are unbranded and why they are shown apart, what is tracked for branded, what is left out (an assistant with no answers, a country, days with no runs). If the last answers are older than a few days, say so.

**A Mentions.** Hero number is the unbranded mention rate with its count. Next to it: a small table by assistant, and bars of who AI names instead (tracked competitors, the brand's own bar highlighted, even at 0). One note for rivals named but not tracked.

**B and C.** If the brand has no mentions, do not give position and share of voice their own pages: one card each on the topics page saying "not scored yet" and what the metric means.

**D Topics.** One table: topic, questions, answers naming you, mention rate, top rival. Total row last.

**E Citations.** Four cards (rate, pages, sites, top site), two donuts (site type, page type; fold slices under 2% into "Other"). Then the top 15 sites table: rank, site, whose site (tracked competitor, publisher, forum, named in answers but not tracked; leave a dash when unsure), citations, share, change. Highlight rows the brand could get onto, or the brand's own row. A 15-row table fills the page: give that page a one-line title, no lede and no other block, and put any caveat in the page `scope`. If the leaderboard returns a domain called "unknown", show it as "Source not identified" and say so in the scope line; do not hide it.

**Tracing.** Never show a weak score without examples. A sentiment or accuracy section gets: one overview slide (a table of up to three statements: what AI says, which assistant, the source page, and a "Found / Likely / Wrong entity / No source" pill), then one slide per statement with two cards, "Where it comes from" and "Can it be fixed?", the second ending in a suggested action. Add a "wrong company" slide when an answer about the brand cites pages about a different business. Put how many answers were read and when in the scope line. Follow `gap-tracing.md` for the one to three statements shown, and print the verdict on the slide ("Source: Clutch profile, likely" or "Source not found"). If the trace was not done, say so on the slide.

**Accuracy, two kinds.** Brand Facts can hold plain facts and positions (what the brand wants AI to say, often labelled "Position:"). Report them on separate slides: "wrong facts" (what AI said, the correct fact, the source, the fix) and "where AI disagrees with your positions" (each position, how many answers disagreed, the main reasons with short excerpts, the pages behind them). Never call position alerts errors or false alarms.

**Coverage.** The scope line names the assistants and dates covered. If an assistant or some days have no answers, leave them out of the numbers and keep it to that neutral scope line; do not add a slide or callout about it.

**F and G.** With data: weakest three aspects with a short excerpt each (under 15 words, with the assistant named), strongest versus competitors, wrong statements with the fact they contradict, last audit scores and top fixes. Without data: one combined page, "what this report can't score yet, and what switches each one on". Each card ends with one action line (the card's `action` field), worded as a thing to do in Rankin AI: "Add branded prompts", "Add brand facts", "Run a new site audit". No links.

**Comparisons.** Show change as points ("+3 points"), with both counts. If tracking changed in the period (new questions, new competitors, an assistant added), say the comparison is not like for like.
