# Diagnose: the full pull and the gap scorecard

The diagnosis answers one question: of everything that could be holding this brand back in AI answers, what actually is, and how do we know? It always runs the same pulls in the same order so results are comparable month to month.

## The pull (30-day window unless the brief says otherwise)

Run independent calls together. Save raw results to files if you can, and compute rates in code rather than by eye.

| # | Call | Take from it |
|---|---|---|
| 1 | `get_license_summary` | Plan, limits, what is unused |
| 2 | `get_dashboard_filter_options` | Provider, topic, prompt, competitor ids |
| 3 | `get_dashboard_visibility` | Mention rate (`brandPresence`: percentage, `promptsWithMention`, `totalPrompts`), `chosenOne`, `perProvider`, trend |
| 4 | `get_dashboard_share_of_voice` | Share of voice and who leads |
| 5 | `get_dashboard_citations` | Citation rate and the citation leaderboard |
| 6 | `list_topics`, `list_prompts` | Per-topic and per-prompt `mentionRate`, `citationRate`, `avgSentiment`, `responseCount` |
| 7 | `get_prompt` for the 3 weakest unbranded prompts | `allMentionedEntities` (full competitor list) and per-provider rates |
| 8 | `get_sources_breakdown` (`last_month`) | Which kinds of sites and pages AI cites for this brand |
| 9 | `get_sources_competitive_gaps` (`days: 30`, `limit: 10`) | `summary.totalGaps`, `topCompetitorInGaps`, top pages. Note how many of the top pages are competitors' own sites |
| 10 | `list_sources` filtered: `url_type` listicle, comparison, alternative; `domain_type` editorial; `mention_status: not_mentioned`; `date_range: last_month`; `limit: 10` | Placement targets, `stats.totalSources` and `stats.uniqueDomains` for how many exist, and `quote.eligible`. Plus `get_quote_context` |
| 11 | `get_sources_opportunities` (`limit: 10`, `days: 30`) | Scored opportunities with `stats.hasBrand`, `stats.totalCitations`, `recommendation`. Retry once if it errors, then skip and say so |
| 12 | `get_semantic_gap` with `competitor` set to the competitor to beat (`limit: 10`); never unfiltered | Attributes where that competitor leads (`table.rows`) |
| 13 | `get_dashboard_hallucinations`, `list_brand_facts` | Open hallucinations by severity; whether facts exist at all |
| 14 | `get_sync_status`, `get_dashboard_eeat` | Stale data; whether a site audit has ever run |

Before scoring, split prompts into branded and unbranded (rulebook section 3) and compute each group's mention rate weighted by `responseCount`.

## Scoring the six gaps

These thresholds are working rules of thumb for sorting, not industry standards. Say "by our working thresholds" if the user asks where they come from, and always show the evidence so they can judge.

| Gap | Present when | Severe when |
|---|---|---|
| G1 Measurement | Any of: no branded prompts at all (nothing shows what assistants say about the brand by name); a 0% mention rate with empty aliases; a tracked competitor that never appears while its domain is heavily cited (misspelled name); fewer than 10 unbranded prompts; more than half of prompts branded; a topic with no prompts; a provider with no answers; fewer than 30 answers per prompt in the window; no competitors; no brand facts; sync stale | No unbranded prompts at all, or the tracked competitors never appear in answers |
| G2 Category | Unbranded mention rate is under half the branded rate | Unbranded under 10% while branded is above 80% |
| G3 Source | Third-party list, comparison or alternative pages are cited for the prompts and do not name the brand | 5 or more such pages, or the brand is on none of the cited third-party pages |
| G4 Citation | The brand's own site is missing from the sources on questions that name it, or ranks far below rivals' sites | Brand's own pages are not cited on branded prompts. A low citation rate alone is not a gap: a few percent is normal |
| G5 Narrative | Any prompt with 20+ answers and clearly negative sentiment, or a wanted attribute (from the brief) led by a competitor | Negative sentiment on a branded "reviews" or "is it good" prompt |
| G6 Accuracy | Any open hallucination, or no facts so nothing can be detected | Any open high or critical hallucination |

## Reading the pattern (stage)

The stage frames the strategy. Use the unbranded mention rate and share of voice.

| Stage | Signal | What it usually means |
|---|---|---|
| Not on the map | Unbranded mention rate under 10% | AI does not connect the brand with the category. Source gaps dominate |
| Contender | 10% to 40%, a competitor clearly ahead | The brand is known but not preferred. Mix of source gaps and narrative |
| Leader | Above 40% and top share of voice | Defend: keep sources fresh, watch narrative and accuracy, widen prompts |
| Trust problem | Any stage, with G5 or G6 severe | Fix what AI says before amplifying it |

## The scorecard

Present this, then two or three sentences on the pattern. Keep evidence concrete: number, count, window, Rankin feature.

```markdown
## AI visibility diagnosis: <brand> (<window>, <providers>)
Stage: <stage>. Unbranded mention rate <x>% (<n> of <N> answers). Branded <y>%.

| Gap | Status | Evidence from Rankin AI | First fix |
|---|---|---|---|
| G3 Source | Severe | 84 cited pages name competitors, not you; top page cited 85 times (Sources, competitive gaps) | Get named on the top 3 eligible pages |
| G2 Category | Present | ... | ... |
| G1 Measurement | Present | Only 4 questions tracked, all naming the brand | Add 12 questions without the brand's name |
| G4 Citation | OK | ... | |
| G5 Narrative | OK | ... | |
| G6 Accuracy | Unknown | No brand facts yet, so nothing can be detected | Add facts |
```

Order rows by severity, with G3 first when it is present. Mark a gap "Unknown" rather than "OK" when the data to judge it does not exist.

## Then

- Teach one thing: the single mechanism that explains the main gap (see `how-ai-visibility-works.md`).
- Write the gaps and baseline into the brief.
- Move to Strategy, or, if the user only wanted the audit, end with the one first fix and offer to do it.
