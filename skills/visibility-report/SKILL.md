---
name: visibility-report
description: Build a weekly AI visibility report for a brand tracked in RankinAI. Use when the user asks how visible their brand is in AI answers (such as ChatGPT, Gemini or Google AI Mode), wants a weekly or periodic visibility summary, share of voice, or citation overview, or asks "how are we doing in AI search".
---

# Weekly AI visibility report

Produce a short, factual report of how a brand appears in AI answers over the
last 7 days, compared with the 7 days before, using only the RankinAI connector.

## Rules

- Use only read tools from the RankinAI connector. Never create, update or
  delete anything.
- Report only numbers and facts that a tool call in this conversation returned.
  If a tool fails, returns nothing, or a metric is missing, say so plainly
  ("No citation data for this period") instead of estimating or filling the gap.
- State the exact date range of every figure, as the tools returned it.
- Read the parameters of each tool from its schema; do not guess field names.

## Steps

1. **Pick the brand.** Call `list_brands`. If the user named a brand, match it.
   If there are several brands and none was named, ask which one. Then call
   `get_brand` for the chosen brand to get its name, domain and tracked
   competitors.
2. **Visibility.** Call `get_dashboard_visibility` for the last 7 days, then for
   the previous 7 days, so the two periods can be compared.
3. **Share of voice.** Call `get_dashboard_share_of_voice` for the same two
   periods to see the brand against its competitors.
4. **Citations.** Call `get_dashboard_citations` for the last 7 days to find
   which of the brand's pages and which third-party sources AI answers cite.
5. **Optional detail.** If the user asks why a number moved, call
   `list_prompts` and `get_prompt_responses` for the prompts that changed most,
   and quote only what those responses contain.

## Output

Use this structure, in the user's language:

1. **Summary**: three sentences at most, with the main change of the week.
2. **Visibility**: current value, previous value, change, per AI engine when
   the tool returns a per-engine split.
3. **Share of voice**: the brand and its top competitors, current period and
   change.
4. **Top cited pages and sources**: up to 5 of each, with citation counts.
5. **What to look at next**: up to 3 suggestions, each tied to a number above.
6. **Data notes**: date ranges used, and any tool that returned no data or an
   error.

Keep tables small. Do not paste raw tool output.
