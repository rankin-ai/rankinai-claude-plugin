# Selecting and ranking targets

## Step 1: sort by the action each target needs

Not every cited page is a placement opportunity. Use `domain_type` and `url_type` from Rankin AI, plus a look at the domain, to sort targets into lanes. This prevents wasted quote requests and impossible asks.

| Lane | Typical signs | Action |
|---|---|---|
| **Placement** | Third-party `editorial` or `corporate` site (not a competitor); `url_type` listicle, comparison, alternative, sometimes article or how_to | Get a quote if eligible, otherwise outreach to be added |
| **Competitor-owned** | The domain belongs to a tracked competitor or any vendor in the category ranking itself. Often the very top of the gap list (competitors' homepages and blogs). Compare domains with the competitor URLs in `get_brand` and with the citation leaderboard | No placement. Note it; the answer is an owned comparison page (rankin-content) and third-party pages that outrank it |
| **Marketplace or directory** | Booking sites, app stores, software directories, review platforms; `url_type` category, product or profile | A listing or profile task: be listed, complete the profile, sit in the right category, earn real reviews |
| **Community** | `domain_type` forum or social; `url_type` discussion | Participation plan (`community-video-reviews.md`) |
| **Video** | youtube.com and similar | Video plan (`community-video-reviews.md`) |
| **Reference** | `domain_type` reference (encyclopedias, wikis) | Do not edit for promotion. Earn independent coverage first |
| **Institutional or news** | `domain_type` institutional; national press | Digital PR: a story, data or expert comment, not a paid insertion |
| **Own domain** | The brand's own pages | Not a gap. Hand to owned content if they are weak |

Group entity variants first (rulebook hazard 3): a competitor listed under five property or product names is one competitor.

## Step 2: rank the placement lane

Score each placement target on what the data shows. Keep it transparent; show the inputs, not just a score.

| Factor | Field | Reads as |
|---|---|---|
| How often AI cites it | `mention_count` in `list_sources` (this is the page's own count), `citationCount` in gaps | Main weight. More citations, more answers it feeds |
| How many of the user's prompts it feeds | `get_source_url` for the top candidates. In `list_sources`, `prompts_count` is for the whole domain | A page feeding 5 prompts beats one feeding 1 |
| How many assistants cite it | `get_source_url`. In `list_sources`, `by_provider` is for the whole domain | Cited by several assistants is sturdier than one |
| How strong the domain is for this brand | `prompts_count`, `by_provider` on the row; several cited pages on one domain | A domain cited across many prompts is worth a relationship, not one request |
| Who is on it | `competitorsCited` | The competitor to beat (from the brief) being present raises priority |
| Page type fit | `url_type` | Listicle, comparison, alternative first |
| Fits the goal | topic, market from the brief | Must match the priority product and market |
| Still current | `first_seen_at`, title year, verification | Recently cited and recently updated pages first (evidence O2) |
| Can act now | `quote.eligible`, `quote.state` | Eligible pages go to the top of "do now" |
| Rankin's own view | `priority` in gaps; `avg_score` | Tie-breaker |

Do not rank by domain rating. If the user asks for it, explain that for AI answers the question is whether assistants read the page, and that this is exactly what Rankin AI measured (evidence E5).

Aim for 5 to 10 targets in the first batch, across at least three different domains, concentrated on the two or three prompts that matter most. Several placements feeding the same prompt is more likely to change that answer than the same number spread thinly.

## Step 3: verify

For the top targets, open the page if you can browse and record: live or not, brand present or absent, the competitors listed and their order, last updated date, whether the page takes additions (a list with a clear format does; a personal opinion piece may not), any "how we choose" or contact section. Drop or downgrade a page that is dead, already names the brand, or has no natural place for the brand.

## Step 4: present

```markdown
## Where AI gets its answers, and where you're missing
Rankin AI Sources, <window>: <N> pages cited for your prompts name competitors and not you. <100 − citation rate>% of citations for your prompts point to other sites.

### Do now: placements
| # | Page | Cited | Prompts | Assistants | Competitors on it | Get a quote | Why this one |
|---|---|---|---|---|---|---|---|
| 1 | <title> (<domain>) | 85× | 3 | ChatGPT, Gemini | A, B, C | Eligible | Most cited page for "<prompt>" |

### Other lanes
| Lane | Count | Example | Action |
|---|---|---|---|

**Recommended first move:** request quotes for #1 to #3. It's free and commits you to nothing; prices usually come back in 5 to 7 business days. Your plan includes <cap> requests a month and you have <remaining> left. Shall I?
```

Then the "Why this matters" line and the measurement plan.
