# Portfolio triage, credits and client reports

## A. Portfolio triage: where to spend this week

Goal: one ranked list of clients with the reason each needs attention, in a few minutes.

1. `list_brands`. Separate client brands from pitch projects (`kind`), and note pitch expiry (`expires_at`).
2. For each client brand (run calls together; keep them light): `get_dashboard_visibility` (7d) for mention rate, its `trend` in points and per-assistant counts; `get_dashboard_hallucinations` (7d) for new high or critical items. For brands that moved, add `list_prompts` (7d) to find which prompts and `get_sources_trends` (`days: 7`).
3. With many brands, do the two light calls for all, then go deeper only on the top movers. Say how many brands were checked.
4. Flag, in this order:
   - New high or critical hallucination.
   - Mention rate down by a meaningful margin on enough answers (as a working rule, 5 points or more with 100+ answers in the period). Smaller moves on fewer answers are noise; say so.
   - An assistant with no answers in the period: leave it out of the comparison so it does not read as a drop; mention it to the agency neutrally, never to the client as a fault.
   - Actions in the client's brief whose check date has passed.
   - Pitch projects expiring within two days.
   - Clients with unused quote opportunities: eligible cited pages and no requests yet.
5. Output:
```markdown
## Portfolio review: <date>, <n> clients checked
| Client | Mention rate (7d) | Change | Answers | Flag | Do this week |
|---|---|---|---|---|---|

Needs you today: <1 to 3 clients, why>
Steady: <the rest, one line>
Wins to share: <client, what improved, counts>
```
6. Offer to open the top client's detail (pulse, sentiment trace or target list).

## B. Credits and schedules

- `get_credit_allocation`: capacity, credits allocated, `allowedProviders`, each brand's execution plan. `get_execution_plan` for one brand.
- One credit = one prompt run on one assistant. Monthly use for a brand = prompts × assistants × runs per month (`intervalDays` 1 is daily, 7 is weekly).
- Show a table: client, prompts, assistants, interval, monthly credits, share of pool. Then free capacity.
- To rebalance, propose changes before applying: weekly instead of daily for stable clients, fewer assistants for low-priority brands, pausing off-category prompts (see the tracking audit). Apply with `set_execution_plan` (send `promptCap`, `intervalDays`, `modelSet`, `isActive`); it fails if the credits do not fit. `delete_execution_plan` releases a brand's credits and stops its runs; ask first.
- Before adding a client or pitch, check that the pool has room and say what would need to change if not.

## C. Client reports

Ask once per client and store in their brief: who reads it, how often, what they care about, how much detail.

### Monthly report structure
1. **Summary in three lines**: where the client stands, what changed, what happens next.
2. **The numbers**: unbranded mention rate, share of voice, citation rate, each with change in points, counts, window and the assistants covered. Branded separately.
3. **What we did**: actions from the brief's log this month (placements requested and live, pages published or optimized, facts and fixes).
4. **What it produced**: per action whose check date passed, before and after on the prompts it targeted, with counts. Flat results stated as flat.
5. **What AI says**: one line on narrative; any hallucination found and fixed.
6. **Next month**: up to three priorities, led by the next link-building targets, and what is needed from the client (approvals, budget, access).
7. **How this is measured**: prompts tracked, assistants, daily or weekly runs. One short paragraph on how AI answers are built, for readers new to it.

### Producing it
- Pull with the Pulse sequence (30d): dashboard visibility, share of voice, citations; `list_prompts`; `get_sources_trends`; hallucinations; `get_content_performance`; action checks with `get_source_url`, `get_prompt`, `get_content_item_citations`.
- Style: by default every report uses the saved report style. `get_white_label_settings` gives the agency name, website, colour, footer and whether attribution is shown; `get_white_label_logo` gives the logo. If nothing is saved, use a neutral layout and suggest saving a style once. Change the saved settings only if asked (`update_white_label_settings` needs all five fields and the `expected` object exactly as returned; owners and admins only).
- PDF: `create_report` with `reportType: dashboard_summary` and `parameters` (for example `timeRange: "30d"`; all values are strings), `sendEmail` optional. It spends one report (check `reports_generation_count`); poll `get_report`; fetch `get_report_download_url` when the user is ready, since the link lasts 5 minutes. `prompt_execution` reports cover specific prompts or topics; `site_audit` reports need a completed audit id.
- Write the cover note to the client in the agency's voice: three sentences, one number, one next step. Draft only; the user sends it.

### Rules
- Never claim a result the data does not show, and never present a correlation as caused by the work. "After the placement went live on <date>, the mention rate on '<prompt>' went from A (n) to B (n)" is the form.
- If tracking changed during the month, say which comparisons are not like for like.
- Keep each client's report strictly to that client's data.
