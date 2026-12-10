---
name: content-ideas
description: Suggest content ideas that close a brand's gaps in AI answers, based on RankinAI source gaps, prompts, content performance and recommendations. Use when the user asks what to write, what content to create or update to show up in AI search, or how to win prompts and sources where competitors appear.
---

# Content ideas from gaps

Turn RankinAI gap data into a short list of content ideas, each tied to a
prompt or source the brand is missing from.

## Rules

- Use only read tools from the RankinAI connector. Never create, update,
  generate or dismiss anything in RankinAI; if the user wants a brief or draft
  saved, tell them to do that in the RankinAI app.
- Base each idea on data a tool call in this conversation returned, and cite
  that data next to the idea. Do not invent search volumes, rankings or
  traffic figures.
- If a tool fails or returns nothing, say so and continue with what you have.
- Read the parameters of each tool from its schema; do not guess field names.
  Use the last 30 days unless the user asks for another range.

## Steps

1. **Pick the brand.** Call `list_brands`; if there are several and the user
   did not name one, ask which. Call `get_brand` for the chosen brand.
2. **Existing recommendations.** Call `list_content_recommendations` to see
   what RankinAI already recommends.
3. **Gaps.** Call `get_sources_competitive_gaps` and `get_sources_opportunities`
   to find sources and topics where competitors are cited and the brand is not.
4. **Prompts.** Call `list_prompts` and, for up to 10 prompts where the brand is
   missing, `get_prompt_responses` to see what the AI answers contain and which
   pages they cite.
5. **Current content.** Call `list_content_items` and `get_content_performance`
   to avoid suggesting pages that already exist and to spot pages worth
   updating instead.
6. **Sources breakdown.** If useful, call `get_sources_breakdown` to see which
   kinds of sources (for example reviews, listicles, forums) AI engines cite
   most for this brand's prompts.

## Output

1. **Summary**: the main content gap in two sentences.
2. **Ideas**: up to 7, each with:
   - a working title,
   - type (new page, update of an existing page, or outreach to a cited
     third-party source),
   - the prompts or sources it targets, as returned by the tools,
   - why: the gap data behind it.
3. **Already recommended in RankinAI**: recommendations the ideas overlap with.
4. **Data notes**: date range, number of prompts checked, and any tool that
   returned no data or an error.
