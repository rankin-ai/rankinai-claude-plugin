# Narrative analysis and sentiment trace

## A. Narrative analysis: what AI says, versus what the brand wants said

### Pull (30d, or the window in the brief)
| Call | Take from it |
|---|---|
| `list_prompts` | `avgSentiment` and `responseCount` per prompt; split branded and unbranded |
| `get_semantic_attributes` (`limit: 5`; then again with `ownership: competitor_leading`, and with `sentimentCategory: negative`) | `summary` (how many attributes the brand leads), `comparisonChart` (top attributes, brand vs competitors), `wordCloud`, and rows with the entities behind each attribute |
| `get_semantic_gap` with `competitor: <the one to beat>` (`limit: 10`, `sortBy: gap`, `sortOrder: asc`); add `search` to test one wanted attribute | `table.rows`: per attribute, `brandValue`, `competitorValue`, `gap` (negative means the competitor leads). Never call it without `competitor`: the unfiltered heatmap is millions of characters |
| `get_semantic_aspects` (`limit: 3`; use `search` for a specific aspect, `sortBy: brandAvgScore`, `sortOrder: asc` for the weakest) | Aspects discussed (for example price, support, design), scored for brand and competitors, with the answer snippets, prompt and assistant behind each |
| `get_semantic_co_occurrence` (`limit: 10`) | Which brands and entities the brand is named alongside |
| `get_attribute_latest_response` (`attribute`) | The most recent answer behind a specific attribute, to read the wording |

Check `get_license_summary` for `semantic_access` first. Before interpreting, drop obvious noise: place names, generic words and product-name variants that are not real attributes; group variants (rulebook hazard 3).

### Compare against the target
Take the three wanted attributes from the brief. For each: does AI attach it to the brand, how often, with what sentiment, and who leads on it? Then the reverse: what does AI attach to the brand that the brand did not choose, and is any of it harmful?

### Output
```markdown
## How AI describes <brand> (<window>, <assistants>)
In one sentence: <the picture assistants paint, in plain words>.

| What you want to be known for | Does AI say it? | How often (you vs leader) | Tone | Verdict |
|---|---|---|---|---|

**What AI says that you didn't choose:** <2 to 4 attributes with counts; flag harmful ones>
**Who you're grouped with:** <top co-occurring brands; say what that implies about how AI categorises the brand>
**Biggest narrative gap:** <attribute>, led by <competitor> (<counts>).
```
Then the "Why this matters" line: assistants pick up the words their sources use about a brand, so owning an attribute means that attribute appears next to the brand's name on the pages assistants read.

### From gap to action
For the biggest gap, find where the competitor gets that attribute: read the answer (`get_attribute_latest_response`), then find the pages (`list_sources` filtered by the relevant `prompts`, `competitors` set to that competitor with `competitor_mode: mentioned`, `limit: 10`). Then:
- Own pages: state the attribute plainly with proof (numbers, examples, customer quotes) on the pages assistants cite for the brand.
- Third-party pages: get named on the pages that give the competitor the attribute, with that attribute in the brand's entry. This is link building for AI search; recommend it first when those pages exist, and say which have an editor or contact.
- Content Hub: check `list_content_recommendations` for the matching attribute-gap item and turn it into a brief.

## B. Sentiment trace: why is it negative, or why did it drop?

1. **Locate it.** `list_prompts`: which prompts carry low `avgSentiment` with 20+ answers? `get_prompt` on each: which assistants? Is it one assistant or all?
2. **Read it.** `get_prompt_responses` for the worst prompt and assistant (`limit: 3`). Write down the negative claims in your own words, with a short phrase quoted where needed. Typical themes: price, reliability, support, missing features, trust, an incident.
3. **Check the trend.** Compare 7d with 30d (`timeRange`). A sudden drop suggests a new source or event; a steady low suggests an entrenched theme.
4. **Find the sources.** `list_sources` with `prompts: [that prompt id]`, `date_range: last_month`, `limit: 10`; for a drop, also `get_sources_trends` for new and emerging domains. `get_semantic_aspects` (`search` the theme, `limit: 3`) gives the exact snippets with their prompt and assistant. If you can browse, open the top two or three pages and confirm they contain the claim. If you cannot, say the link between page and claim is unconfirmed.
5. **Classify each claim**: true, false or outdated, or opinion. And each source: own page, third-party article or list, review platform, forum, none found.
6. **Output.**
```markdown
## Why sentiment is <low / down> on "<prompt>"
<Score> across <n> answers (<assistants>, <window>); <trend>.

| Claim AI makes | True? | Where it comes from | Fix | Owner |
|---|---|---|---|---|
```
7. **Plan** with the fix table in SKILL.md. Lead with the fix that reaches the most answers: usually the source cited most often for that prompt.

## Reading the numbers responsibly
- Sentiment is scored per answer and averaged; a prompt that asks for complaints ("what do users dislike about X") will always skew negative. Compare like with like and say when a prompt invites negativity.
- An attribute with a handful of mentions is an anecdote. Give counts.
- Assistants differ. A theme in one assistant only often traces to one source that assistant favours.
