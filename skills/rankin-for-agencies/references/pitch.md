# Pitch projects and client onboarding

## A. Pitch project: walk in with the prospect's own data

A pitch project is a 7-day AI visibility snapshot for a prospect's domain. It runs daily from the shared credit pool, then archives.

### 1. Before creating
- Ask: prospect name and URL, their market and main product, two or three known competitors, the pitch date, and what the agency wants to sell (tracking, link building, content, all three).
- Check capacity: `get_license_summary` (pitch limits: `pitch_brands_active`, `pitch_brands_monthly`, `pitch_prompts_count`) and `get_credit_allocation` (free credits, `allowedProviders`).
- State the cost before asking for a yes: credits per day = prompts × assistants; for 7 days multiply by 7.

### 2. Create
1. `create_brand` with `kind: "pitch"`, `name`, `url`, `region`, `competitors` (name and url), `aliases`.
2. Design a compact prompt set for a pitch: 10 to 20 prompts, mostly unbranded recommendation and comparison questions a buyer in that category would ask, plus two branded checks ("<prospect> reviews", "is <prospect> worth it"). Keep branded and unbranded in separate topics. The rankin-setup skill has the full method.
3. `add_prompts` grouped by topic (or `bulk_create_topics`).
4. `set_execution_plan`: `promptCap` (at least the prompt count), `intervalDays: 1`, `modelSet` from `allowedProviders`, `isActive: true`.
5. `preview_prompt_run` to confirm what will run. Pitch projects run on the daily schedule; check `get_prompt_run_status` for `nextScheduledRunAt` and tell the user when the first data arrives.

### 3. Collect (after at least 3 daily runs)
Use a custom date range covering the run days.
- `get_dashboard_visibility`, `get_dashboard_share_of_voice`, `get_dashboard_citations`: check each assistant's `totalPrompts`; leave any with no answers out of the numbers and name only the assistants covered.
- `list_prompts`, and `get_prompt` on the weakest unbranded prompts for `allMentionedEntities`.
- `get_sources_breakdown`, `get_sources_competitive_gaps` (`limit: 10`), filtered `list_sources` for placement targets.
- `get_semantic_gap` with `competitor` set to the main rival (never unfiltered) and sentiment on the branded prompts.
- One or two real answers with `get_prompt_responses` (`limit: 2`) to show, briefly quoted.

With only a few days of data, counts are small. Give every rate with its count and say it is a snapshot.

### 4. Build the pitch narrative
Structure it as a story the prospect recognises:

1. **The moment:** "When a buyer asks <assistant> '<their real category question>', here is what it says." Show who is named. (One real answer.)
2. **The number:** the prospect is named in X of N answers to category questions; <competitor> in Y. Branded questions separately.
3. **The reason:** assistants build these answers from a small set of pages. Here are the pages they cited for this category, and who is on them. The prospect is on K of the top 10. (The target table.)
4. **The plan:** month 1, get named on these specific pages (link building for AI search); make these two pages on your site citable; fix what AI gets wrong about you. Month 2 to 3, measure and extend.
5. **The proof you will get:** the same prompts, tracked daily, before and after, in a monthly report.
6. **The ask.**

Keep it to what the data shows. Do not promise outcomes or timelines beyond "changes typically take around 30 to 60 days and are not guaranteed". One study from the evidence library, with its caveat, is enough.

Offer formats: a one-page summary, talking points, or slides if the assistant can make them. Offer a PDF from Rankin AI: `create_report` (`dashboard_summary`, with the custom dates) using the agency's white-label settings.

### 5. After the pitch
- Won: `convert_pitch_project`. `in_place` keeps the data and cannot be undone; `clone` copies the setup to a new client brand and leaves the pitch as is. Either uses a client brand slot. Ask which. Then run onboarding (below). Get a quote becomes available once it is a brand project.
- Not won or undecided: set the execution plan inactive (`set_execution_plan` with `isActive: false`) to stop spending credits. Do not delete without asking.

## B. Onboarding a new client (brand project)

1. `create_brand` (`kind: "client"`) or convert the pitch. Check `brands_count` first.
2. Run tracking setup properly: full prompt set weighted to the client's goal, competitors, aliases, countries, Brand Facts, alerts.
3. `set_execution_plan`: decide daily or weekly with the user. Daily gives readable rates sooner; weekly stretches the pool. State the monthly credit use (prompts × assistants × runs).
4. Kickoff with the client's goal, buyer and capacity; write the client's Visibility Brief. Record the baseline after the first week of data.
5. Access: only if the user asks, `invite_member` (guests are view-only and can use any email; members and admins need a work email) with `brandIds` limited to that client.
6. Deliver the first client-facing piece within two weeks: the diagnosis and the link-building proposal.
