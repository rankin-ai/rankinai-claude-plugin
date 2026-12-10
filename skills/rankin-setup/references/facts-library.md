# Building the Brand Facts list

Rankin AI's Hallucination Monitor compares what assistants say with the facts stored for the brand. No facts, no detection. A good list is short, exact and focused on statements that cost money or trust when AI gets them wrong.

## Two kinds of facts

| Kind | Example | What an alert means |
|---|---|---|
| **Plain facts**: checkable | "Starter plan price: $49 per month"; "Founded: 2016, London" | AI got a fact wrong or out of date |
| **Positions**: what the brand wants AI to say | "<brand> is the most affordable option for small teams"; "<brand> treats its couriers fairly" | AI does not back the brand's position. Each disagreement is flagged, so Rankin AI shows where AI disagrees, how often, and in which answers |

Positions are a deliberate use of Brand Facts, not a mistake. They turn the Hallucination Monitor into a tracker of the brand's key messages: if AI keeps disagreeing, that is sentiment and narrative data with the answers attached. Suggest them to users who care about how AI describes them, three to five at most, each a message the brand really stands behind. Start their `fact_key` with "Position:" so they are easy to tell apart in alerts and reports, and use the category `other`.

Existing facts may already be positions without the label (claims of quality, ranking or values rather than something checkable). Do not call them wrong or "fix" them. Ask once whether they are meant as positions; if yes, treat their alerts as disagreements (see the rankin-reputation skill's triage).

## What to include first

| Category (Rankin value) | Facts that matter |
|---|---|
| `products` | Product and plan names; what the product does and, importantly, does not do; pricing and free trial terms; key integrations; supported platforms; discontinued products |
| `company_info` | Legal and trading name, founding year, headquarters, markets served, company size if public, certifications and compliance |
| `people` | Founders, CEO, other public leaders |
| `financials` | Only what is public: funding rounds, public revenue or customer counts |
| `partnerships` | Official partners, resellers, notable customers the brand may name |
| `other` | Awards, guarantees, policies (refund, cancellation, data location) |

Prioritize: pricing and plans, what the product does and does not do, who runs the company, where it operates. These are the statements buyers act on.

## How to write a fact

- One fact per row. `fact_key` is a short statement or question (up to 100 characters); `fact_value` is the exact, current truth (up to 2,000).
- Make every `fact_key` name its subject in full, so it cannot be matched to the wrong thing. "Location" is a bad key when the brand has several sites or products: answers about one get checked against the fact for another and produce a stream of false alarms. "<Product or site name> address" is right. The same goes for "Price" (which plan?) and "Founder" (of which company?).
- Be specific and literal: "Starter plan price" → "$49 per month, billed monthly; $39 per month billed annually".
- Include negatives when they prevent common errors: "Free plan" → "There is no free plan. A 7-day free trial is available."
- Use `valid_from` and `valid_to` (dates like 2026-01-31) for anything that changes: prices, people, old product names. A former CEO with a `valid_to` date lets the monitor catch outdated answers.
- Use `notes` (up to 500) for the source URL.

## Where facts come from

1. The brand's own pages: pricing, product, about, legal, press. Fetch them if you can browse; otherwise ask the user to paste them.
2. Any existing facts (`list_brand_facts`) so you update rather than duplicate. Import matches on `fact_key`.
3. Recent wrong answers: if the user knows what AI gets wrong, write the correct fact for each.

Never write a plain fact from memory or from a third-party site. Show the full list to the user and get explicit confirmation; a wrong fact produces false alarms and, worse, false reassurance.

## Importing

Check `get_license_summary` for `facts_count` and `hallucinations_access`. Then `import_brand_facts` with CSV text, up to 500 rows:

```csv
fact_key,fact_value,category,valid_from,valid_to,notes
Starter plan price,"$49 per month, billed monthly",products,2026-01-01,,https://example.com/pricing
Free plan,"There is no free plan. A 7-day free trial is available.",products,,,https://example.com/pricing
CEO,Jane Doe,people,2024-03-01,,https://example.com/about
```

Quote values that contain commas. Report how many rows succeeded and failed, with the errors.

## After import

- Turn on the hallucination alert (`set_alert_config`, type `hallucination`).
- Tell the user detection applies to answers from the next runs onward, and where they will see results: Rankin AI's Hallucination Monitor.
- Suggest adding a few branded factual prompts ("how much does <brand> cost", "who founded <brand>", "does <brand> integrate with ...") so there are answers to check.
- Set a reminder in the brief to review facts whenever pricing, plans or leadership change.
