# The Content Hub pipeline

Rankin AI's Content Hub moves an item through stages: opportunity → brief → draft → review → published → tracking. Use the stages so the user can see the work in Rankin AI and so citations are tracked at the end.

## A. From a recommendation (new content)

1. `list_content_recommendations`. If the list is old or empty, `generate_content_recommendations` rebuilds it from current analytics (no credits, once per 24 hours, replaces the active list; ask first).
2. `create_content_brief` (`recommendation_id`): creates the item at brief stage with AI strategies in `brief_content.ai_strategies`. No credits; uses one content item from the plan.
3. Shape the brief with the user. A good brief has: the buyer question it answers, the prompts it targets, the format, the main points, the facts and numbers to include and their sources, the competitor comparison if any, and the page it will live on. Add what the brand knows that nobody else does (own data, customer examples).
4. Draft, one of:
   - `generate_content_draft` (`item_id`): an 800 to 1,500 word draft from the title and brief, saved as `source_markdown`, moves the item to draft. 1 content generation credit.
   - `generate_article_ideas` (pass the chosen strategies; skip entries starting with `#`, which are headings; 1 assist credit), then `generate_content_article` with the chosen idea as `talking_points` (600 to 900 words, 1 generation credit, returns text without saving), then save with `update_content_item` as `optimized_markdown`.
   - Or write the draft yourself from the brief and save it with `update_content_item`.
5. Improve against `page-checklist.md`. For targeted edits use `run_content_ai_assist` (`rewrite`, `expand`, `simplify`, `custom`; send `full_markdown`, it is not read from the item; 1 assist credit; returns text without saving).
6. `score_content_item` (rule-based, no credits). Use the score as a check, not a target.
7. `update_content_item` with `status: review`. Give the user the text and a short list of what to verify (facts, numbers, claims) and what to add (their own data, quotes, screenshots).

## B. From an existing page (optimization)

1. `create_content_item` with `title`, `item_type: optimize` and `source_url` (Rankin AI fetches the page into `source_markdown`). If the fetch fails, `crawl_content_item`.
2. Review the page against `page-checklist.md` and tell the user what is missing, concretely.
3. `optimize_content_item` rewrites `source_markdown` for AI search and saves `optimized_markdown` with a summary of changes. 1 generation credit; can take a few minutes.
4. Compare before and after for the user: what changed and why each change helps. Check every fact against Brand Facts. `score_content_item`.
5. Hand over the text for review and publishing.

## C. Publish and track

1. When the page is live: `update_content_item` with `published_url`, `published_at` (ISO date-time in UTC) and `status: published`. Citation tracking matches on this URL, so it must be exact.
2. Log in the brief: page, target prompts, date, check dates.
3. Check at 30 and 60 days:
   - `get_content_item_citations` (`item_id`): citations over time and per assistant.
   - `get_content_performance`: totals across published items and the top cited item.
   - `get_prompt` for the target prompts: `citationRate` and `mentionRate` versus baseline.
4. Read the result honestly:
   - Cited and mention rate up: say so with counts, and repeat the format.
   - Cited, mention rate flat: the page informs answers but does not change the shortlist. That points to a source gap; lead with link building for AI search.
   - Not cited after 60 days: check that the page is indexed and reachable (site audit), that it answers the prompt's actual question, and what assistants cite instead (`list_sources` filtered by the prompt). Revise or redirect effort.
5. Refresh on a schedule: pages with prices, comparisons or dated claims at least every quarter (evidence O2). Update `published_at` only when the content truly changed.

## Planning a month

For a small team: one optimization of an existing high-intent page, one new comparison or "best for" page, and one refresh. Tie each to prompts in the plan, and note which will be the page to point to in outreach.
