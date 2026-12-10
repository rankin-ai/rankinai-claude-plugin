---
name: competitor-gap
description: Find where competitors appear in AI answers and the user's brand does not, using RankinAI data. Use when the user asks about competitor gaps, which sources or prompts mention competitors but not them, why a competitor is recommended instead of them, or where they are missing in AI search.
---

# Competitor gap analysis

Show the sources and prompts where competitors are present in AI answers and
the user's brand is missing, so the user knows where to focus.

## Rules

- Use only read tools from the RankinAI connector. Never create, update or
  delete anything.
- Name a gap only when a tool call in this conversation returned it. Do not
  infer gaps from general knowledge about the competitors.
- If a tool fails or returns nothing, say which one and continue with the rest.
- Read the parameters of each tool from its schema; do not guess field names.
  Use the last 30 days unless the user asks for another range.

## Steps

1. **Pick the brand.** Call `list_brands`; if there are several and the user
   did not name one, ask which. Call `get_brand` for the chosen brand.
2. **Competitors.** Call `list_competitors` for the brand. If the user named a
   specific competitor, focus on it; otherwise use the tracked list.
3. **Source gaps.** Call `get_sources_competitive_gaps` to get the domains and
   pages that AI answers cite for competitors but not for the brand.
4. **Source share of voice.** Call `get_sources_share_of_voice` to see which
   cited sources favour which competitor.
5. **Opportunities.** Call `get_sources_opportunities` to get sources RankinAI
   marks as worth pursuing.
6. **Prompt gaps.** Call `list_prompts`, then `get_prompt_responses` for the
   prompts where competitors are mentioned and the brand is not. Check a
   handful of prompts (up to 10) rather than all of them, and say how many you
   checked.

## Output

1. **Summary**: the biggest gap in two or three sentences.
2. **Source gaps**: a table of up to 10 sources with the competitors cited
   there and how often, as returned.
3. **Prompt gaps**: up to 10 prompts where a competitor appears and the brand
   does not, with the AI engine and the competitor named in the answer.
4. **Priorities**: up to 5 actions, each linked to a specific source or prompt
   above.
5. **Data notes**: date range, competitors covered, number of prompts checked,
   and any tool that returned no data or an error.
