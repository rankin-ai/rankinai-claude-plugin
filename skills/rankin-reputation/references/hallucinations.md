# Hallucination triage

A hallucination in Rankin AI is a claim in an AI answer that contradicts one of the brand's stored facts. The Hallucination Monitor can only catch what it has a fact for, so triage starts by checking the facts.

## 0. Is detection even possible?
`get_feature_limit` (`hallucinations_access`), `list_brand_facts`. If there are no facts, say plainly that nothing can be detected yet, and build the list first (the rankin-setup skill has the full method; the short version: pricing, plans, what the product does and does not do, founders and CEO, founding year, HQ, taken from the brand's own site, confirmed by the user, imported with `import_brand_facts`). Also make sure a few branded factual prompts are tracked so there are answers to check.

## 1. Pull
- `get_dashboard_hallucinations` (30d): totals by severity and category, recent alerts.
- `list_hallucinations` (`status: new`, `sort: severity`, `pageSize: 20`); page through if needed. Filter by `severity`, `category` or `providerId` for focus.

## 2. Triage each one

| Step | Question | If yes |
|---|---|---|
| a0 | Is the stored fact a **position** (what the brand wants AI to say: quality, ranking, values) rather than something checkable? | Not an error in AI and not a false alarm: AI disagrees with the brand's position. Set these alerts apart, count them per position, read the answers for the reasons AI gives, trace the pages behind them (`gap-tracing.md`), and feed the narrative fix plan. Keep them open unless the user decides otherwise: over time they show whether AI moves towards the position |
| a | Is the stored fact itself outdated or imprecise? | Fix the fact (`update_brand_fact`), then dismiss the alert. Tell the user: the monitor was right to ask, the fact was stale |
| b | Is the AI statement actually compatible with the fact (wording difference, rounding)? | Dismiss. Consider rewording the fact to be less ambiguous |
| b2 | Is the statement about a different product, location or plan than the fact covers? (Common when a `fact_key` is generic, like "Location" or "Price".) | Not an error. Rename the fact so its key names its subject, add the missing facts for the other products, and dismiss the batch. Many low-severity alerts on one generic fact is the tell |
| c | Is it a real error? | Classify it (below) and trace the source |

Classify real errors:
- **Outdated**: was true once (old price, former CEO, discontinued product).
- **Confused**: mixed up with another company or product of a similar name.
- **Invented**: no basis found.
- **Wrong detail**: right topic, wrong number or feature.

Rank by harm, not only by Rankin's severity: errors about price, what the product does, safety, legal or compliance status and who to contact cost the most. An error repeated across several assistants or many answers outranks a one-off.

## 2b. Report the two kinds apart

- **Wrong facts:** what AI said, the correct fact, where it came from, the fix.
- **Where AI disagrees with your positions:** each position, in how many answers AI disagreed, the main reasons it gave (short excerpts), and the pages behind them. Present it as what it is, the brand's message versus what AI repeats, not as AI making mistakes.

## 3. Trace the source
1. Read the answer and which prompt and assistant produced it.
2. `list_sources` filtered by that prompt (`prompts: [id]`, `limit: 10`). If you can browse, open the likely pages and look for the wrong statement.
3. Check the brand's own site for the outdated statement: old pricing pages, PDFs, blog posts, help articles, press releases. Own pages are the most common fixable source of outdated answers.
4. If no source is found, the assistant is likely answering from training data. Say so.

## 4. Fix

| Source | Fix |
|---|---|
| Own page | Correct or remove it; redirect old pages; state the current fact clearly with a date on the page assistants cite. Content Hub optimization can produce the corrected page |
| Third-party page | Send a short correction with the source of truth and the exact replacement text. For cited lists, this is also the moment to be listed correctly (link building for AI search) |
| Profile or directory | Update the listing |
| Confusion with another entity | Make the brand's identity unmistakable: consistent name, a clear "about" statement, the distinguishing fact (industry, location) near the name on key pages and profiles; add the confusable name to the brief |
| No source (training data) | Publish the correct fact prominently and consistently across own pages, profiles and the placements you earn; keep the fact in Brand Facts so the monitor shows when answers change |

Some assistants offer a feedback control on answers; the user can use it, but it is not a dependable fix. Changing the sources is.

## 5. Record
- With the user's agreement: `update_hallucination` or `update_hallucinations` with `resolve` (the cause is fixed) or `dismiss` (not a real error). Do not resolve something whose source is still live; leave it open and log the fix.
- Add fixes to the brief's action log with a check date. On the check date, re-run `list_hallucinations` for the same fact (`search`) and see whether new ones still appear.
- Make sure the alert is on: `set_alert_config` (type `hallucination`, minimum severity high).

## Output
```markdown
## Hallucination triage: <brand> (<window>)
<n> open: <critical> critical, <high> high, <medium> medium, <low> low. <k> were stale facts on our side.

| # | AI said | Truth | Type | Assistants / answers | Likely source | Fix | Status |
|---|---|---|---|---|---|---|---|

Fix first: <the one with the most harm × reach>, because <reason>.
```
Add the "Why this matters" line: assistants repeat what their sources say, so one outdated page can keep producing the same wrong answer for many buyers until it is fixed.
