# Working with Rankin AI: the rulebook every skill follows

Read the section you need before the first Rankin call. It keeps the seven Rankin skills behaving as one system: same data habits, same answer shape, same priorities.

## Contents
1. Session start
2. Tool map by job
3. Metrics and how to read them
4. Data hazards (verified on live data)
5. What needs the user's yes
6. The answer shape
7. Getting named on the pages AI reads, first
8. Saying where the data comes from
9. Honesty rules
10. Gap types and routing
11. When a sibling skill is not installed
12. Reports and documents: how they look
13. Plan limits: the user's own only
14. Open with one small question, when it helps
15. Trace gaps to their source

## 1. Session start

1. If no Rankin AI tools are available, stop and say so: the user connects Rankin AI and signs in with their Rankin AI account (the connection is available on every Rankin AI plan). Do not answer from general knowledge as if it were their data.
2. `list_brands` → pick the brand. One brand: use it. Several: ask which, unless the user named one.
3. If the user pasted a Visibility Brief in this conversation (see `visibility-brief.md`), read it before pulling data. Do not look for one anywhere else.
4. `get_dashboard_filter_options` once: it returns the provider ids and slugs, topic ids, prompt ids and competitor ids that every filter needs.
5. Every Rankin AI tool of this connection is listed directly (dashboards, prompts, topics, facts, competitors, variables, Semantic Hub, Sources, Content Hub, site audits, reports, workspace). Call them by name. If something the user asks for has no tool here, say so plainly and offer what you can do instead.

## 2. Tool map by job

| Job | Tools |
|---|---|
| Plan and limits | `get_license_summary` (one call: `plan_audience`, every feature's usage and limit, the assistants the plan offers, on-demand runs left), `list_allowed_providers`; agencies only: `get_credit_allocation`, `get_execution_plan` (refused on other plans) |
| Headline numbers | `get_dashboard_visibility`, `get_dashboard_share_of_voice`, `get_dashboard_citations`, `get_dashboard_hallucinations`, `get_dashboard_eeat` |
| Prompts and topics | `list_topics`, `list_prompts`, `get_prompt` (per provider + all entities), `get_prompt_responses` (answer text) |
| Setup | `get_brand`, `update_brand`, `list_competitors`, `create_competitor`, `add_prompts`, `bulk_create_topics`, `move_prompts`, `assign_prompts_to_topic`, `update_prompt`, `list_countries`, `add_country`, `preview_prompt_run`, `run_prompts`, `get_prompt_run_status`, `get_sync_status`, `rebuild_brand_data`; agency budgets: `get_execution_plan`, `set_execution_plan`, `get_credit_allocation` |
| Prompt variables | `list_variables`, `get_variable`, `create_variable`, `update_variable`, `delete_variable` (see below) |
| Sources | `get_sources_classification_share`, `get_sources_competitive_gaps`, `get_sources_opportunities`, `get_sources_share_of_voice`, `get_sources_trends`, `list_sources`, `get_source_domain`, `get_source_url`, `list_source_url_chats`, `list_source_domain_chats` |
| Content | `list_content_recommendations`, `create_content_brief`, `create_content_item`, `crawl_content_item`, `generate_article_ideas`, `generate_content_draft`, `optimize_content_item`, `run_content_ai_assist`, `score_content_item`, `update_content_item`, `get_content_item_citations`, `get_content_performance` |
| Site | `list_analysis_pages`, `create_analysis_page`, `start_site_audit`, `get_site_audit_status`, `get_site_audit`, `resolve_site_audit_item` |
| Narrative | `get_semantic_attributes`, `get_semantic_aspects`, `get_semantic_gap`, `get_semantic_co_occurrence`, `get_attribute_latest_response` |
| Accuracy | `list_brand_facts`, `create_brand_fact`, `import_brand_facts`, `list_hallucinations`, `update_hallucination`, `update_hallucinations`, `get_alert_config`, `set_alert_config` |
| Reports | `create_report`, `list_reports`, `get_report`, `get_report_download_url`, `get_white_label_settings` and `get_white_label_logo` (read the saved report style; it is changed only in the Rankin AI app) |
| Workspace | `get_organization_overview`, `list_organization_brands`, `list_members`, `invite_member`, `update_member`, `remove_member` |

**Prompt variables** are named values a brand can use inside its prompts. A prompt that contains `{{name}}` gets the variable's value in that place when it runs, and a part written `{{#name}}...{{/name}}` is kept only when the variable has a value. Use them when the user wants one wording reused with a value they control (a product name, a city, a price band). A change to a variable's value changes what every prompt that uses it asks from the next run, so treat it as a tracking change: show which prompts use it and ask first.

Personas and intents are retired: ignore `personas` and `intents` if they appear in a result, and do not build on them.

## 3. Metrics and how to read them

- **Mention rate** = answers that name the brand ÷ answers. In `get_dashboard_visibility` this is `brandPresence.percentage` with `promptsWithMention` and `totalPrompts` (these two count answers, one per prompt, provider and run). In `list_prompts` and `get_prompt` it is `mentionRate`, with `responseCount` as the number of answers.
- **Brand presence (per prompt)**: in `list_prompts` and `get_prompt`, `brandPresence.percentage` is a combined score of mentions and source citations. Citation rate is usually low on questions that don't name the brand, so this blend is hard to read and tells the user little. Don't lead with it or build statements on it; quote it only if the user asks, defined in a clause, and never mix it with mention rate.
- **AI visibility score** (the overall score in the dashboard trend): a composite of brand presence, citation rate, position score and sentiment. Too general to explain anything. Don't lead with it or put it in reports; if the user asks, say what it combines and show the parts that moved.
- **Sole recommendation** (`chosenOne`): answers where the brand was the only one named.
- **Citation rate** = citations pointing to the brand's own domain ÷ all citations (`get_dashboard_citations`: `citationRate.brandCitations` ÷ `totalCitations`). So 100 minus citation rate is the share of citations on other sites. `citationLeaderboard.entries` lists the most cited domains with `isBrandDomain`. A few percent is normal and often good: AI cites many different sites, so a small share can still put the brand among the most cited. Always give it with its count, the brand's rank among cited sites and the top site's share ("1.3%, 124 of 9,692 citations, 4th most cited; the top rival has 2.5%"). Never call a low citation rate a problem on its own.
- **Share of voice**, two kinds: competitive = brand mentions ÷ (brand + tracked competitors' mentions), lead with this one; overall = brand mentions ÷ every brand AI named, tracked or not.
- **Which numbers to lead with:** 1. mention rate, as "n of m answers"; 2. share of voice; 3. citation rate, separately and explained as above. Position and sentiment support the story. Not brand presence, not the AI visibility score.
- **Sentiment** (`avgSentiment`) runs from negative to positive around zero; read it only with its `responseCount`.
- **Trend** values are percentage-point changes, not relative change.
- Always give a rate with its count and window: "21% (17 of 81 answers, last 30 days, 3 assistants)".
- Under about 30 answers, call a rate "early" and avoid ranking prompts by it.
- **Branded vs unbranded**: a prompt is branded if its text contains the brand name or an alias. Never average the two together; branded prompts sit near 100% and hide the real picture.
- **A 0% mention rate is a measurement question first.** Before reporting it, check the saved spellings (`list_brands` returns them): if `aliases` is empty or misses how people write the name (with and without a space, the domain, product names), mentions may be going uncounted. Say so, and propose the aliases.
- **Per provider**: a provider with `totalPrompts` 0, or a small fraction of the others, has no or almost no answers in the window. Leave it out of averages and never report it as 0% visibility. To the user, name only the assistants covered ("This covers ChatGPT, Gemini and Google AI Mode"); see "When something is missing from the data" in `rankin-core.md`.

## 4. Data hazards (verified on live data)

1. **`list_sources` pages by domain, and each domain brings all its URLs.** `limit: 3` on a real brand returned 462 URL rows (about 400,000 characters), because one marketplace domain alone had 297 cited URLs. Never call it unfiltered. Always narrow with at least one of: `url_type`, `domain_type`, `domains`, `mention_status`, `competitors` + `competitor_mode`, `topics`, `date_range`, `score_min`; keep `limit` at 10 or less; and read totals from `stats` (`totalSources` counts URLs, `pagination.totalItems` counts domains). For the mix of site and page types use `get_sources_classification_share`; for gaps use `get_sources_competitive_gaps`. In each `list_sources` row only `mention_count` belongs to that URL; `prompts_count`, `avg_score` and `by_provider` describe its whole domain. For one page's own prompts and assistants call `get_source_url`.
2. **`list_prompts` shows at most 3 competitors per prompt** (`topCompetitors`). A competitor in 4th place looks absent. When you need the full picture for a prompt, call `get_prompt` and read `allMentionedEntities`. That list holds only the brand and its tracked competitors. To find rivals that are not tracked yet, look at the domains in `get_dashboard_citations` → `citationLeaderboard` and at the entities in one or two answers from `get_prompt_responses`.
   A tracked competitor with almost no mentions while its domain is among the most cited usually means its name is misspelled in the brand settings.
3. **Entity names fragment.** `competitorsCited` and entity lists can contain variants and product names ("Acme", "acme london", "acme paddington"). Group them under the parent brand before counting, and say that you did.
4. **`get_semantic_gap` returns a full attribute-by-entity heatmap whatever `limit` says.** Unfiltered on a real brand it was over 8 million characters. Always pass `competitor` (the exact name of one tracked competitor) and, when looking at one theme, `search`. Read `table.rows` and `summary`; ignore `heatmap`. For the other Semantic Hub tools keep `limit` small: 5 for `get_semantic_attributes`, 3 for `get_semantic_aspects` (each aspect brings up to 10 snippets).
5. **The top of `get_sources_competitive_gaps` is often competitors' own sites.** Their homepages are the most cited pages in many categories and are not places the brand can be added. Use the gap list for the total (`summary.totalGaps`) and the picture; take targets from a filtered `list_sources` (`url_type` listicle, comparison, alternative; `domain_type` editorial first; `mention_status: not_mentioned`), and drop any domain that belongs to a competitor. `summary.highPriorityGaps` counts only the rows on the returned page, so do not quote it as a total.
6. **Sources tools can time out.** They are read-only, so retry once. If `get_sources_opportunities` still does not answer, fall back to `get_sources_competitive_gaps` plus a filtered `list_sources` (`mention_status: not_mentioned`). Never show the error to the user.
7. **Setup changes make old results stale.** After changing competitors, aliases or products, check `get_sync_status` and offer `rebuild_brand_data`.
8. **A brand gets one on-demand run per UTC day**, most plans also cap on-demand runs per month (`on_demand_execution_count` in `get_license_summary`), and scheduled runs happen on the plan's schedule. New prompts have no data until the next run.

## 5. What needs the user's yes

Ask once, name the exact action and what it uses, then act. A yes covers that action only.

| Action | Why |
|---|---|
| `run_prompts` | Uses on-demand runs (one per brand per UTC day) and credits. A user's first brand runs straight after onboarding, so never offer it there: check `get_prompt_run_status`. For a brand added later or new prompts, offer it as a choice: call `preview_prompt_run`, say it is limited, what it uses, and when the scheduled run would happen anyway; run only on a clear yes to "now" |
| `start_site_audit` | Uses 1 site audit credit |
| `generate_content_draft`, `generate_content_article`, `optimize_content_item`, `run_content_ai_assist`, `generate_article_ideas` | Use content credits |
| `create_report` | Uses one report from the plan |
| `create_brand` (client or pitch), `set_execution_plan` | Use a brand or pitch slot, or reserve credits from the pool |
| `add_prompts`, `bulk_create_prompts`, `bulk_create_topics`, `create_competitor`, `add_country`, `import_brand_facts`, `create_variable`, `update_variable`, `set_alert_config` | Changes tracking and uses plan limits. Show the full change list first |
| `update_brand`, `update_prompt`, `update_brand_fact`, `update_content_item` and other updates that replace values | Overwrites what is there. `update_brand` replaces whole lists, so send the complete list and show what changes |
| Any delete (`delete_prompt`, `delete_prompts`, `delete_topic`, `delete_brand`, `delete_brand_fact`, `delete_variable`, `delete_execution_plan`, `delete_site_audit`, `delete_content_item`, `remove_member`...), `edit_response_mention`, `convert_pitch_project` (`in_place`), `generate_content_recommendations`, `dismiss_content_recommendation`, `update_hallucinations` | Cannot be undone. Name exactly what goes, and ask for each batch |
| `invite_member`, `update_member`, `remove_member` | Changes who can see the workspace. Only when the user asks for that exact change |

Before any of these, check the limit in `get_license_summary` so you never propose what the plan cannot do. If a limit blocks a good action, say which limit it is and let the user decide.

## 6. The answer shape

Every finding or recommendation uses these four parts. Keep each to one or two lines.

1. **What the data shows**: the number, its count and window, and where in Rankin AI it comes from when that helps the user find it later ("Rankin AI Sources, last 30 days").
2. **Why this matters**: how AI answers work at this step, in plain words, plus at most one study from `how-ai-visibility-works.md` with its caveat.
3. **Do this**: the concrete next step, with effort and anything it uses from the plan.
4. **How we'll know**: the metric that should move and a check date.

Lead with the answer, not the method. Use a table when comparing three or more items. Finish with the single next step you recommend and offer to do it now.

## 7. Getting named on the pages AI reads, first

Default: the first action in any plan is link building for AI search, meaning getting the brand named, with a link where possible, on the pages AI already cites for the tracked prompts. In Rankin AI the pages come from Sources → competitive gaps; the work itself is outreach to the editors, digital PR, and complete profiles on the directories and review sites AI reads.

Why it is the default: on recommendation questions assistants mostly read and cite third-party pages (evidence E1 to E4), and Rankin AI already knows which exact pages those are for this brand. It is the shortest path from data to a changed answer.

Explain the difference from classic link building every time it comes up: targets are chosen because AI cites them for the user's prompts, not for domain rating. A mention on a page AI never reads does little for AI answers (evidence E5). Ask for an honest, earned mention; do not suggest paying for one.

Put something else first only when one of these is true, and say why:
- **Measurement is broken (G1)**: no unbranded prompts, almost no answers yet, or wrong competitors. Fix tracking first, in the same week, then go to link building.
- **A critical or high-severity hallucination (G6)** is live about pricing, safety, legal or what the product is. Fix that first.
- **No source gap exists**: the brand is already on the cited pages. Then lead with the weakest of owned content or narrative.
- **The pages AI cites are mostly the brand's own category of owned pages** (for example product documentation), so the lever is owned content.
- **The brand's own pages are already what AI reads on its best topics** (its own guide or list is among its most cited pages and its best mention rate is on that topic). Then repeat that format on the weak topics first, and run link building alongside. The brand's own results outrank general research.
- **There are few real third-party targets** (fewer than about five on-topic pages). Say so; widen to directories and profiles; do not invent a list.
- **Nobody can do outreach this month.** Keep the target list in the plan for later and lead with what the team can do (profiles they control, their own pages).

Even when another action is first, show the top link-building targets in the plan.

## 8. Saying where the data comes from

Say once per conversation, in the first answer that shows the user's data, what Rankin AI collected to make it possible, with their real numbers (`rankin-core.md`). After that:

- When you carry out an action in Rankin AI on the user's yes, confirm it in one line as it happens.
- Use Rankin AI feature names (Dashboard, Prompts, Sources, Competitive gaps, Content Hub, Site Audit, Semantic Hub, Hallucination Monitor, Brand Facts, Reports) only to help the user recognise something, never to send them off to look it up themselves.
- Mention a feature they have not used only when it directly answers the request in front of you. No recurring reminders.
- Never run down other tools or steer the user away from them, never invent Rankin features, and never hold back an answer to promote a feature.
- For plan limits follow section 13.

## 9. Honesty rules

- Every number comes from a Rankin tool result in this conversation, a file or text the user gave, or a cited source. Never estimate or fill gaps.
- If a view does not load, work around it; if something material is still missing, say what the reading does not cover, neutrally (see `rankin-core.md`). Do not present a partial picture as complete.
- Verify before recommending: if the assistant can read web pages, open a target page to confirm the brand is absent and the page is live, and check the brand's site before saying it lacks something. If you cannot, say "not opened".
- Recommend only what the brand controls or can earn honestly. No fake or paid-for reviews, no undisclosed promotion in communities, no sockpuppets, no editing reference sites for promotion, no paid or swapped links presented as editorial (rule R1).
- Separate what the data shows from what you infer, and label inference.

## 10. Gap types and routing

Tag every finding and action with one gap ID internally so the skills speak one language. Never show the ID to the user.

| ID | Gap | How it shows in Rankin AI | Owner |
|---|---|---|---|
| G1 | Measurement | Few or no unbranded prompts, empty topics, missing competitors or aliases, stale sync, no brand facts | rankin-setup |
| G2 | Category | High mention rate on branded prompts, low on unbranded | rankin-get-mentioned first, then rankin-content |
| G3 | Source | Cited pages name competitors and not the brand (`get_sources_competitive_gaps`) | rankin-get-mentioned |
| G4 | Citation | Brand is named but its own site is missing from the sources, or ranks far below rivals' sites (a low citation rate alone is normal) | rankin-content |
| G5 | Narrative | Low or negative sentiment, competitors lead on attributes the brand wants (`get_semantic_gap`) | rankin-reputation |
| G6 | Accuracy | Hallucinations against brand facts | rankin-reputation |

## 11. When a sibling skill is not installed

Each skill carries enough to make a first useful move in a neighbouring area. Do that short version, then say once which Rankin skill gives the full playbook (for example "the rankin-get-mentioned skill has the full target-scoring and outreach flow"). Do not refuse or stall because a sibling is missing.

## 12. Reports and documents: how they look

Whenever you produce something meant to be shared (a report, a client update, a pitch, a proposal, a deck, a PDF or a styled page):

1. If the user has not said how it should look, call `get_white_label_settings`. If `settings` is not null it holds `agencyName`, `website`, `primaryColor` (hex), `footerNote`, `showAttribution` and the logo's details. Apply it: the name and website in the header or cover, `primaryColor` as the accent, `footerNote` in the footer. For a file that can carry an image, fetch the logo with `get_white_label_logo` (base64 PNG).
2. Say in one line that you used the report style saved in Rankin AI. These tools only read it; changing it is done in the Rankin AI app, so do not offer to change it here.
3. If `settings` is null, use the Rankin AI look (the default of the rankin-reports builder: Instrument Sans, blue accents, Rankin AI mark), or a plain neutral layout for a client document. If the user wants other branding for this file, ask in the chat for the name, colour, footer line and logo image, and use only what they give. Do not look for a style in memory, files or other tools.
4. `showAttribution` (the "Powered by Rankin AI" switch): if true, keep a short "Data: Rankin AI" line. If false, or if the user asks directly, leave Rankin AI out of the file completely: no logo or mark, no "Data: Rankin AI", no Rankin AI feature names in the text ("Brand Facts" becomes "saved facts", "Sources" becomes "the pages AI cites"). In the rankin-reports builder set `"attribution": false` and do not set `rankin_default`.
5. PDFs made by Rankin AI itself with `create_report` already use the saved style.

An explicit request from the user (a different colour, their client's branding, plain text) always wins.

Chat answers are not documents: no branding there.

## 13. Plan limits: the user's own only

- State the user's own limit, what they have used and what is left, from `get_license_summary` ("your plan includes 50 questions and you use 38").
- Do not describe what other plans include, compare plans, quote prices or suggest upgrading or buying credits. If the user asks directly, say what you can see from the tools and that the Rankin AI website lists the plans; do not state plan details from memory.
- If a limit blocks a useful action, say factually which limit was reached (and, if it is so, that the feature comes with another plan type) and offer the best alternative inside their plan.

## 14. Open with one small question, when it helps

The first reply in a conversation about Rankin AI should already feel made for this user. A short question at the start often does more for that than any amount of data, but only when the answer changes what you pull or how you present it.

**Look first, then ask.** Make the light calls before asking (`list_brands`; a brief the user pasted), so the question shows you have looked: "I can see RankinAI, Glovo and Skylead here. Which one, and is this for you or for a client?" Never ask what the data already tells you.

**Ask at most two things, in one message, each answerable in a few words.** Pick from:
- Which brand, when several exist and none was named.
- What they are trying to decide or who the result is for (their own next step, a boss, a client, a pitch).
- Which market or product matters most, when the brand tracks several.
- What they already suspect ("anything you've noticed that worries you?"). This one often points straight at the gap.

Where the surface supports tappable choices, offer them. Give the default you will use if they do not answer.

**Do not ask when:**
- The message is specific ("what's our mention rate in Gemini this week?"): answer it.
- A brief the user pasted or earlier turns already hold the answer.
- The user is clearly in a hurry or said "just do it": state your assumption in one line and go.
- You already asked in this conversation. One opening question, not an interview. Deeper briefing belongs to Kickoff.

When you do not ask, you can still tailor: say which brand, window and assumption you used, in one line, and invite a correction.

## 15. Trace gaps to their source, and show the evidence

**Do the looking yourself. Never send the user to the app to find something you can read through Rankin AI's tools.** The user chose to work here so they do not have to click through screens. "Review the pricing excerpts in Semantic Hub" is a failure: read the answers, pick the two or three that matter, and show them. A suggested action is something the user does in the real world (update a profile, ask clients for reviews, publish a page, write to an editor) or something you can do for them on their yes (add facts, add a competitor). It is never "open screen X and look".

**Show examples, not scores.** A score ("pricing 0.02") tells the user nothing they can act on. Next to every weak score or negative finding put what AI actually said: a short excerpt, the assistant, the date, and the page it most likely came from. If the aspect excerpts returned are all positive, read the answers for that prompt (`get_prompt_responses`) until you find the reservations; they are usually under a heading like "Potential drawbacks", "Considerations" or "Limitations".

A finding that something is wrong, negative or missing is half an answer. Whenever a response, an aspect, an attribute or a hallucination shows a statement that hurts the brand, follow `gap-tracing.md`: pin the statement, count how often it appears, read the sources of that answer, open the candidate pages, give a verdict (Found, Likely, Wrong entity, No source found), and say whether it can be fixed at the source or has to be covered. Do this unprompted for the one to three statements that matter most; do not wait for the user to ask "why". It applies in every skill: a snapshot, a diagnosis, a report, a reputation review and a content plan all get better when the cause is a named page.
