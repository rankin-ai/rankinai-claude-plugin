# Pulse and Report

## Pulse: what changed, why, and what next

Run weekly or monthly. The point is to explain movement with evidence and to close the loop on actions, so the user sees which work paid off.

### Pull
1. Read the brief: baseline, plan, action log.
2. `get_dashboard_visibility`, `get_dashboard_share_of_voice`, `get_dashboard_citations` for the period (7d weekly, 30d monthly). The `trend` fields are percentage-point changes versus the previous period.
3. `list_prompts` for the period: biggest risers and fallers among unbranded prompts with 20+ answers.
4. `get_sources_trends` (`days` to match): emerging, declining and new domains.
5. `get_dashboard_hallucinations`: anything new.
6. `get_content_performance` if content has been published through Content Hub.
7. For each action log row whose check date has passed:
   - Outreach: `get_source_url` for the page (use a 30d or 90d range; it errors if the page was not cited in the range) and `get_prompt` for the prompts it feeds.
   - Content: `get_content_item_citations`.
   - Facts or narrative: `list_hallucinations` or the relevant Semantic Hub call.

### Explain a change before reporting it
A move of a few points on a small number of answers is noise. Before calling something a change:
- Check the count. Under about 30 answers per prompt, describe it as "too early to call".
- Check whether tracking changed (new prompts, new competitors, a provider with no answers). If so, say the comparison is not like for like.
- For a real move, find the cause in the data: open two or three recent answers with `get_prompt_responses` (keep `limit` at 3) and look at which sources they cite now. Report what you saw, and label anything else as a hypothesis.

### Output
```markdown
## AI visibility pulse: <brand>, <period>
**Headline:** <one sentence: up, down or flat, with the unbranded mention rate, count and change in points>

| Metric | Now | Change | Count |
|---|---|---|---|

**What moved and why**
- <riser or faller>: <evidence>. <Why this matters, one line.>

**Actions due for a check**
| Action | Expected | Result | Verdict |
|---|---|---|---|

**New this period:** <new cited domains, new competitor, new hallucination>

**Do this next:** <one action, in Rankin AI>
```
Update the action log results and the baseline date in the brief.

## Report: for someone who was not in the room

Ask who reads it and what they decide from it, unless the brief says. If the user has not said how it should look, use the report style saved in Rankin AI (`get_white_label_settings`; rulebook section 12): name, colour, footer, logo, and whether Rankin AI is named. Then:

- **Executive version (default):** half a page. Where we stand, what changed, what we did, what it produced, what we do next and what we need. Plain words, no tool names, every number with its window.
- **Working version:** the pulse plus the plan status table.
- **PDF from Rankin AI:** offer `create_report` with `reportType: dashboard_summary` (spends one report; ask first), then `get_report` until completed and `get_report_download_url` (the link lasts 5 minutes, so fetch it when the user is ready). These PDFs already use the report style saved in the Rankin AI app.

Rules for reports:
- State the measurement basis once: how many prompts, which assistants, which window, tracked by Rankin AI.
- Include one short "how AI answers work" paragraph for readers new to the topic. It makes the numbers meaningful.
- Never present a correlation as a result of the work. Say "after the mention went live, the mention rate on that prompt went from A to B (counts)", and note other changes in the period.
- If results are flat, say so, say what was learned, and say what changes.
