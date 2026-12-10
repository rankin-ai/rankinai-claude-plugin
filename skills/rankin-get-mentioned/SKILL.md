---
name: rankin-get-mentioned
description: Link building for AI search with Rankin AI. Finds the exact pages ChatGPT, Gemini, Perplexity, Google AI Mode and Copilot cite for the user's prompts where competitors are named and the brand is not, ranks them, and gets the brand placed through Rankin AI's Get a quote or through outreach. Also covers the other off-site channels AI reads, including digital PR, Reddit and forums, YouTube, review platforms and LinkedIn. Use whenever the user asks about link building, backlinks, placements, guest posts, listicles, "best of" lists, digital PR, getting mentioned or cited by AI, where to get featured, which sites AI cites, source or citation gaps, Get a quote, Reddit, YouTube or review-site strategy for AI visibility, or how to get into AI answers for a category. Requires the Rankin AI MCP connector.
compatibility: Requires the Rankin AI MCP connector. Web browsing, if available, is used to verify target pages.
---

# Rankin AI: get mentioned (link building for AI search)

This is the action that most directly changes AI answers, and the one Rankin AI data makes uniquely precise. The job: get the brand named, with a link, on the pages assistants already read when they answer the user's prompts.

## Before the first Rankin call

Read `references/rankin-core.md`. It is short and it governs everything: the first reply, the plain words, the engine line, the proactive offers, what needs a yes. Open the other references only when a step needs them: `rankin-rules.md` (tool details, traps, metric definitions), `how-ai-visibility-works.md` (before quoting research), `gap-tracing.md` (to trace a statement to its page), `visibility-brief.md` (if a brief is kept).

In `rankin-rules.md`, the `list_sources` trap and the Get a quote confirmation matter most here. Show before you ask: lead with one real page AI reads that names rivals and not the brand. Then, if there is no brief, ask two things only: which product or topic matters most, and whether there is a budget for placements.

## The idea to teach

Say this early, in the user's words, because it changes how they think about link building:

> Classic link building picks sites by authority and hopes rankings follow. Link building for AI search starts from the other end. Rankin AI records which pages the assistants actually cited when answering your buyers' questions. Those pages are where the answer is made. If your competitors are on them and you are not, the assistant has little reason to name you. So we go to exactly those pages.

Support it with the user's own numbers first (how many cited pages name competitors and not them; what share of citations go to other sites), then at most one study (E1 to E5 in the evidence library), with its caveat. Be clear that a mention on a page AI does not read does little for AI answers, whatever its domain rating (E5).

## The flow

1. **Map the brand's citation mix.** `get_sources_breakdown` (`last_month`) shows which kinds of sites and pages AI cites for this brand; `get_dashboard_citations` gives the citation rate (100 minus it is the share on other sites). This decides which channels are worth any time. A channel that is absent from this brand's cited sources does not go in the plan.
2. **Find the gaps.** `get_sources_competitive_gaps` (`days: 30`, `limit: 10`, add `topics` for the priority topic) for the total (`summary.totalGaps`), `topCompetitorInGaps` and the overall picture; expect competitors' own sites at the top. Then a filtered `list_sources` (`url_type`: listicle, comparison, alternative; `domain_type`: editorial first, then corporate; `mention_status: not_mentioned`; `date_range: last_month`; `limit: 10`) for placement candidates with `quote.eligible`; read `stats.totalSources` and `stats.uniqueDomains` to say how many such pages exist. Try `get_sources_opportunities` (`limit: 10`) for the domain-level view; if it errors twice, continue without it and say so.
   **If there are few real targets** (fewer than about five on-topic editorial pages, which is common in service and B2B categories), say so and do not pad the list. Widen in this order: directories and review sites where the brand controls its own profile; list pages on sites that are not competitors (other companies' blogs, associations, communities); then check whether the brand's own pages are what AI reads on its best topics (`list_sources` with `domains: [brand domain]`, `limit: 1`). If they are, the stronger move is a page of the brand's own for the weak topics: hand over to rankin-content and say why.
3. **Sort every target by what kind of action it needs**, then rank the placement targets. Rules: `references/target-selection.md`.
4. **Verify the top targets.** If you can browse, open each top page: is it live, is the brand really absent, which competitors are listed and in what order, when was it updated. Drop pages that fail. If you cannot browse, say the targets are unverified and ask the user to open the top three.
5. **Present the target list and recommend the first move.** Lead with placements. Use the table format in `references/target-selection.md`.
6. **Act.** For eligible pages, Rankin AI's Get a quote: `references/get-a-quote.md`. For the rest, outreach: `references/outreach.md`. For communities, video, review sites and LinkedIn: `references/community-video-reviews.md`.
7. **Log and measure.** Add each target to the action log in the brief with a 30-day check. Measurement, below.

## Recommending Get a quote

When a top target has `quote.eligible: true`, recommend the quote first: the user gets a real offer without doing outreach. Tell them how it works, in these terms:

- Rankin AI asks the publisher for the brand to be named in the article text, with a dofollow link to the user's page. Some publishers only offer a sponsored or nofollow link; the user still gets the mention, and Rankin AI says which one is on offer.
- Requesting a quote is free and commits to nothing.
- Sourcing a price usually takes 5 to 7 business days.
- If the user accepts an offer, they pay the price and Rankin AI arranges the placement. If it does not go through, they are refunded.

Check `get_quote_context` and state their monthly allowance from it: how many requests their plan gives per month (`cap`), how many are used and how many remain. State only their own numbers (rulebook section 13). Each page uses one request and a request cannot be withdrawn. Always get a clear yes on the exact pages, the link target and the email before `create_quote_request`.

Use plain words for link types the first time: a normal link passes search value to the user's site ("dofollow"); a link marked sponsored or "nofollow" does not, but the mention is still read by AI.

On link type, be straight: for AI answers the mention in the text is what the assistant reads, so a placement is worth having even when the link is nofollow or sponsored (evidence E5). A dofollow link adds classic SEO value on top.

If the user has no budget, still suggest requesting quotes for the best two or three pages so they learn what placement costs in their category, and run outreach for the same pages in parallel. If the brand is a pitch project (`is_pitch: true`), quotes are not available; deliver the target list and outreach.

## Measurement

Set this up when the action is taken, not afterwards.

| Stage | What to check | Tool | When |
|---|---|---|---|
| Placement is live | The page names the brand | Browse, or ask the user | When the publisher confirms |
| Page still matters | The page is still cited for the prompts | `get_source_url` (30d or 90d; it errors if the page was not cited in the range) | 30 days |
| Answers changed | Mention rate on the prompts that page feeds | `get_prompt` (per provider), compare with the baseline in the brief | 30 and 60 days |
| Wider effect | Unbranded mention rate, share of voice | `get_dashboard_visibility`, `get_dashboard_share_of_voice` | 60 days |

Report results with counts and note anything else that changed in the period. One placement rarely moves a category alone; several placements on the pages feeding the same prompts is the pattern to aim for. Set the expectation that changes typically take around 30 to 60 days and are not guaranteed.

## Rules specific to this skill

- Targets come from Rankin AI's cited-page data, never from generic "sites that accept guest posts" lists.
- Prefer being added to an existing cited page over a new article on the same site: the existing page is the one AI already reads.
- Ask for an honest mention in the article text, placed where the brand truly fits, with accurate facts. The target is the existing page assistants already cite. A brand-new sponsored article elsewhere is a weak substitute: paid and advertorial pages are a tiny share of what assistants cite (evidence E4).
- Never propose fake reviews, undisclosed promotion, sockpuppet accounts, or edits to reference sites for promotion.
- Respect no-go sites and claims limits from the brief.
- Do not chase one channel. Citation habits shift when assistants update (evidence C3, C4); spread targets across several cited domains.
