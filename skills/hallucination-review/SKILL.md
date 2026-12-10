---
name: hallucination-review
description: Review incorrect or unsupported claims that AI engines make about a brand, using RankinAI hallucination data. Use when the user asks what AI gets wrong about their brand, asks about hallucinations, false or outdated facts, wrong pricing or features in AI answers, or wants to fact-check AI responses about their company.
---

# Hallucination review

List what AI answers say about the brand that RankinAI has flagged as
incorrect, grouped so the user can decide what to fix first.

## Rules

- Use only read tools from the RankinAI connector. Never create, update,
  resolve or dismiss anything, even if the user asks; tell them to do that in
  the RankinAI app.
- Quote a claim only as the tool returned it. Do not add claims you did not
  fetch, and do not judge a claim true or false yourself beyond what RankinAI
  reports.
- If a tool fails or returns nothing, say so. An empty list means RankinAI
  found no flagged claims in that range, not that AI answers are correct.
- Read the parameters of each tool from its schema; do not guess field names.
  Use the last 30 days unless the user asks for another range.

## Steps

1. **Pick the brand.** Call `list_brands`; if there are several and the user
   did not name one, ask which. Call `get_brand` for the chosen brand.
2. **Overview.** Call `get_dashboard_hallucinations` for the totals and the
   trend in the date range.
3. **Details.** Call `list_hallucinations` to get the individual flagged
   claims, with the AI engine, the prompt and the status when returned.
4. **Context.** For up to 5 of the most frequent or most serious claims, call
   `get_prompt_responses` for the related prompt to show the claim in its
   answer.

## Output

1. **Summary**: total flagged claims, the trend, and the most common topic of
   errors.
2. **Claims by topic**: group claims (for example pricing, features, company
   facts). For each: the claim as quoted, the AI engines, how often it was
   seen, and its status.
3. **Fix first**: up to 5 claims to address, with why (frequency, engine,
   business impact as the user described it).
4. **Next steps**: what the user can do, such as updating the pages AI cites
   or reviewing the claims in the RankinAI app.
5. **Data notes**: date range and any tool that returned no data or an error.
