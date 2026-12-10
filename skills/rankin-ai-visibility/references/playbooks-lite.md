# Short playbooks for every specialist area

Use these when a narrow request comes in and the matching Rankin skill is not installed, or when the plan needs a first move in an area. Each is the minimum that produces a correct, useful result. The full skills go deeper.

## Tracking setup (full skill: rankin-setup)
Why it matters: assistants answer differently depending on how a question is asked, so the tracked prompts decide what you can see. Branded-only tracking shows near 100% and hides the real picture.
1. `get_brand`, `list_topics`, `list_prompts`. Split branded and unbranded.
2. Propose prompts as real buyer questions: recommendation ("best X for Y"), comparison ("X vs Y", "alternatives to Z"), problem ("how do I ..."), and a few branded ("X reviews", "is X worth it"). Aim for most of the set unbranded when the goal is category visibility.
3. Check `get_feature_limit` for `prompts_count`. Show the list, get a yes, then `add_prompts` grouped by topic.
4. Add missing competitors (`create_competitor`) and aliases (`update_brand` with the full list).
5. Add facts: `import_brand_facts` with a CSV of `fact_key,fact_value,category` for pricing, plans, founders, founding year, HQ and product names, taken from the brand's own site and confirmed by the user.

## Link building for AI search (full skill: rankin-get-mentioned)
Why it matters: for "best X" questions, assistants mostly cite pages the brand does not own; brands named there get recommended (evidence E1 to E4).
1. `get_sources_competitive_gaps` (`days: 30`, `limit: 10`) and filtered `list_sources` (`url_type` listicle, comparison, alternative; `mention_status: not_mentioned`; `limit: 10`).
2. Keep third-party editorial and list pages. Set aside competitor-owned pages (they will not add you), marketplaces and directories (a listing task, not a placement), and forums and video (community tasks).
3. Rank by citations, number of prompts fed, competitors present and `quote.eligible`.
4. `get_quote_context` for remaining requests. Offer: request quotes for the top eligible pages (`create_quote_request`, one domain per request, cannot be withdrawn, needs a yes), or draft outreach to the editor.
5. Log each target with a 30-day check (`get_source_url`).

## Owned content (full skill: rankin-content)
Why it matters: pages with clear facts, numbers, quotes and sources are more likely to be used in generated answers (evidence O1), and fresher pages are cited more (O2).
1. `list_content_recommendations`. Pick the ones tied to the plan's prompts.
2. `create_content_brief` → `generate_content_draft` (1 credit, ask) → user edits → `score_content_item`.
3. For an existing page: `create_content_item` with `source_url` → `optimize_content_item` (1 credit, ask).
4. After publishing: `update_content_item` with `published_url`, then track with `get_content_item_citations`.
5. Site: `start_site_audit` (1 credit, ask) → `get_site_audit` → top five fixes.

## Reputation and accuracy (full skill: rankin-reputation)
Why it matters: assistants repeat what their sources say. A wrong or negative claim usually traces back to a specific page.
1. Sentiment: `list_prompts` for low `avgSentiment` with 20+ answers; read the answers with `get_prompt_responses` (`limit: 3`).
2. Attributes: `get_semantic_gap` with `competitor` set to the main rival (never unfiltered; the full result is enormous) for attributes they lead; compare with what the brief says the brand wants to be known for.
3. Trace: filtered `list_sources` for the prompt (`prompts: [id]`, `limit: 10`) to find the pages behind the claim. Own page → fix it. Third-party → correction request or placement. Review site → respond and ask real customers for reviews.
4. Hallucinations: `list_hallucinations` (`severity: high`), confirm the fact is current, fix the source, then `update_hallucination` resolve or dismiss.

## Agency work (full skill: rankin-for-agencies)
1. Portfolio: run the Pulse pull per brand from `list_brands`; rank clients by drop in unbranded mention rate and by new high-severity hallucinations.
2. Pitch: `create_brand` with `kind: "pitch"` (7 days, uses the pitch allowance; ask first), add prompts, wait for daily runs, then run Snapshot and Diagnose for the prospect. Get a quote is not available in pitch projects.
3. Credits: `get_credit_allocation`; adjust with `set_execution_plan`.
4. Client report: `create_report` (`dashboard_summary`), white-label settings apply.
