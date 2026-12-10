---
name: rankin-get-mentioned
description: Link building for AI search with Rankin AI data. Finds the exact pages ChatGPT, Gemini, Perplexity, Google AI Mode and Copilot cite for the user's tracked prompts where competitors are named and the brand is not, ranks them, checks them, and plans how to get the brand named there honestly through outreach to editors, digital PR, profiles and communities. Also covers the other off-site channels AI reads (Reddit and forums, YouTube, review platforms, LinkedIn) when Rankin AI shows them cited. Use when the user wants their brand mentioned or cited in AI answers; asks which pages or sites AI assistants cite for their category or competitors; asks about source or citation gaps, competitive gaps or top opportunities in Rankin AI; or asks about link building, digital PR, listicles, Reddit, YouTube or review sites specifically for AI visibility. Requires the Rankin AI connector.
compatibility: Requires the Rankin AI connector. Reading web pages, where the assistant can, is used to verify target pages.
---

# Rankin AI: get mentioned (link building for AI search)

This is the action that most directly changes AI answers, and Rankin AI data makes it precise. The job: get the brand named, with a link where possible, on the pages assistants already read when they answer the user's prompts.

## Before the first Rankin call

Read `references/rankin-core.md`. It is short and it governs everything: the first reply, the plain words, saying once where the data comes from, the next move, what needs a yes. Open the other references only when a step needs them: `rankin-rules.md` (tool details, traps, metric definitions), `how-ai-visibility-works.md` (before quoting research), `gap-tracing.md` (to trace a statement to its page), `visibility-brief.md` (when the user pasted a brief, or a plan should carry over to the next conversation).

In `rankin-rules.md`, the `list_sources` trap matters most here. Show before you ask: lead with one real page AI reads that names rivals and not the brand. Then, if there is no brief, ask two things only: which product or topic matters most, and who on their side can write to editors and publishers.

## The idea to teach

Say this early, in the user's words, because it changes how they think about link building:

> Classic link building picks sites by authority and hopes rankings follow. Link building for AI search starts from the other end. Rankin AI records which pages the assistants actually cited when answering your buyers' questions. Those pages are where the answer is made. If your competitors are on them and you are not, the assistant has little reason to name you. So we go to exactly those pages.

Support it with the user's own numbers first (how many cited pages name competitors and not them; what share of citations go to other sites), then at most one study (E1 to E5 in the evidence library), with its caveat. Be clear that a mention on a page AI does not read does little for AI answers, whatever its domain rating (E5).

## The flow

1. **Map the brand's citation mix.** `get_sources_classification_share` (`date_range: last_month`) shows which kinds of sites and pages AI cites for this brand; `get_dashboard_citations` gives the citation rate (100 minus it is the share on other sites). This decides which channels are worth any time. A channel that is absent from this brand's cited sources does not go in the plan.
2. **Find the gaps.** `get_sources_competitive_gaps` (`days: 30`, `limit: 10`, add `topics` for the priority topic) for the total (`summary.totalGaps`), `topCompetitorInGaps` and the overall picture; expect competitors' own sites at the top. Then a filtered `list_sources` (`url_type`: listicle, comparison, alternative; `domain_type`: editorial first, then corporate; `mention_status: not_mentioned`; `date_range: last_month`; `limit: 10`) for candidates; read `stats.totalSources` and `stats.uniqueDomains` to say how many such pages exist. Try `get_sources_opportunities` (`limit: 10`) for the domain-level view; if it errors twice, continue without it and say so.
   **If there are few real targets** (fewer than about five on-topic editorial pages, which is common in service and B2B categories), say so and do not pad the list. Widen in this order: directories and review sites where the brand controls its own profile; list pages on sites that are not competitors (other companies' blogs, associations, communities); then check whether the brand's own pages are what AI reads on its best topics (`list_sources` with `domains: [brand domain]`, `limit: 1`). If they are, the stronger move is a page of the brand's own for the weak topics: hand over to rankin-content and say why.
3. **Sort every target by what kind of action it needs**, then rank the editorial targets. Rules: `references/target-selection.md`.
4. **Verify the top targets.** If the assistant can read web pages, open each top page: is it live, is the brand really absent, which competitors are listed and in what order, when was it updated, is there an editor or contact. Drop pages that fail. If you cannot open them, say the targets are unverified and ask the user to open the top three.
5. **Present the target list and recommend the first move.** Lead with the editorial pages. Use the table format in `references/target-selection.md`.
6. **Act.** Outreach to editors: `references/outreach.md`. For communities, video, review sites and LinkedIn: `references/community-video-reviews.md`. You draft; the user sends.
7. **Measure.** Give each target a 30-day check and add it to the action log of the brief you print for the user. Measurement, below.

## Link types, in plain words

Use plain words the first time: a normal link passes search value to the user's site ("dofollow"); a link marked sponsored or "nofollow" does not, but the mention is still read by AI. For AI answers the mention in the text is what the assistant reads, so a mention is worth having even without a followed link (evidence E5). A followed link adds classic SEO value on top.

Ask for an honest, editorial mention: the brand belongs on the page because it helps that page's readers. If a publisher asks for a fee, say so plainly to the user and leave the decision to them; do not suggest paying, and remind them that paid mentions must be disclosed as the publisher's rules and the law require.

## Measurement

Set this up when the action is taken, not afterwards.

| Stage | What to check | Tool | When |
|---|---|---|---|
| Mention is live | The page names the brand | Read the page, or ask the user | When the editor confirms |
| Page still matters | The page is still cited for the prompts | `get_source_url` (30d or 90d; it errors if the page was not cited in the range) | 30 days |
| Answers changed | Mention rate on the prompts that page feeds | `get_prompt` (per provider), compare with the baseline in the brief | 30 and 60 days |
| Wider effect | Unbranded mention rate, share of voice | `get_dashboard_visibility`, `get_dashboard_share_of_voice` | 60 days |

Report results with counts and note anything else that changed in the period. One mention rarely moves a category alone; several mentions on the pages feeding the same prompts is the pattern to aim for. Set the expectation that changes typically take around 30 to 60 days and are not guaranteed.

## Rules specific to this skill

- Targets come from Rankin AI's cited-page data, never from generic "sites that accept guest posts" lists.
- Prefer being added to an existing cited page over a new article on the same site: the existing page is the one AI already reads.
- Ask for an honest mention in the article text, placed where the brand truly fits, with accurate facts. A brand-new sponsored article elsewhere is a weak substitute: paid and advertorial pages are a tiny share of what assistants cite (evidence E4).
- Never propose fake reviews, undisclosed promotion, sockpuppet accounts, link swaps, paid links presented as editorial, or edits to reference sites for promotion.
- Respect no-go sites and claims limits from the brief.
- Do not chase one channel. Citation habits shift when assistants update (evidence C3, C4); spread targets across several cited domains.
- Draft only. The user sends every message from their own address.
