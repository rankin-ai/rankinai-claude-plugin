---
name: what-changed
description: Explain what changed in AI answers about a brand this week compared with last week, using RankinAI data. Use when the user asks what changed, what moved, why visibility went up or down, or wants a week-over-week comparison of AI search results, sources or competitors.
---

# What changed this week

Compare the last 7 days with the 7 days before and explain the changes that
matter, backed by RankinAI data.

## Rules

- Use only read tools from the RankinAI connector. Never create, update or
  delete anything.
- Every change you report must come from two tool results in this
  conversation: one for each period. If one period has no data, say the
  comparison is not possible for that metric.
- Do not explain a change with a cause the data does not show. When the cause
  is unclear, say so.
- Read the parameters of each tool from its schema; do not guess field names.

## Steps

1. **Pick the brand.** Call `list_brands`; if there are several and the user
   did not name one, ask which. Call `get_brand` for the chosen brand.
2. **Headline metrics.** Call `get_dashboard_visibility` and
   `get_dashboard_share_of_voice` for the last 7 days and for the previous 7
   days.
3. **Sources over time.** Call `get_sources_trends` to see which cited
   sources gained or lost citations.
4. **Citations.** Call `get_dashboard_citations` for both periods to find pages
   that started or stopped being cited.
5. **Prompt level.** For the metrics that moved most, call `list_prompts` and
   `get_prompt_responses` for up to 10 related prompts, and note where the
   brand appeared or disappeared in the answers.
6. **New hallucinations.** Call `get_dashboard_hallucinations` for both periods
   to see whether incorrect claims about the brand rose or fell.

## Output

1. **Summary**: up to three of the biggest changes, one sentence each.
2. **Metrics table**: metric, last week, this week, change.
3. **Sources**: gained and lost sources, up to 5 each.
4. **Prompts**: prompts where the brand appeared or disappeared, with the AI
   engine.
5. **Hallucinations**: count this week versus last week.
6. **Data notes**: the two date ranges and any tool that returned no data or an
   error.
