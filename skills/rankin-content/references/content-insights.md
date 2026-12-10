# Reading Rankin AI for content: the opportunity map

The aim is a short, evidenced list of places where a page of the brand's own would change something. Use the window in the brief, or the last 30 days. Keep calls light (rulebook section 4).

## The calls

| Question | Call | Read |
|---|---|---|
| Which page formats do assistants cite in this category? | `get_sources_classification_share` | Share by page type (list, comparison, product, how-to, article, discussion) and by site type |
| How much is the brand's own site cited? | `get_dashboard_citations` | Citation rate with counts; the brand's rank among cited sites |
| Which of the brand's pages are cited? | `list_sources` with `domains: [brand domain]`, `limit: 1` | The brand's cited pages and citations each (`mention_count`). The other numbers on each row are for the whole domain, not the page |
| Which questions is the brand weak on? | `list_topics`, then `list_prompts` for the weak topics | Mention rate and citation rate per question |
| What is cited for one weak question? | `list_sources` with `prompts: [id]`, small `limit`, `sort: mentions` | The pages assistants read for that question |
| Which sites are rising or fading? | `get_sources_trends` | New and emerging sources, including Reddit and YouTube |
| What does Rankin AI already recommend? | `list_content_recommendations` | Recommendations tied to tracked gaps |
| What does AI attach to competitors and not the brand? | `get_semantic_gap` with `competitor` | Attributes the competitor leads on |
| What does AI get wrong or hold against the brand? | `list_hallucinations`; the reservations found with `gap-tracing.md` | Statements a page could correct or answer |

Then **open the pages**. For each weak question worth pursuing, read the top three to five cited pages. Note for each: the date on it, how fully it answers the question, what it includes (numbers, examples, comparisons, pricing), what it leaves out, and whether the brand appears.

## The seven openings

For each, the test, and what to make.

**1. Uncovered question.** *Test:* a tracked question where the cited pages are off-topic, very few, or mostly forum threads and vendor homepages. Nobody has written the page that answers it. *Make:* the direct answer page. These are the best openings: there is no leader to displace.

**2. Format the category rewards.** *Test:* a page type holds a large share of citations in `get_sources_classification_share` and the brand has no page of that type for its key questions (no comparison, no pricing explainer, no "who it's for" page). *Make:* that format, done honestly.

**2b. Own format that already works.** *Test:* in the list of the brand's own cited pages, one page or format carries most of the citations, and the topic it covers is where the brand's mention rate is highest. The weak topics have no page like it. *Make:* the same format for the weak topics, to the same standard. This is the strongest evidence available, because it comes from this brand's own results. Say plainly that the link between the page and the mention rate is an association, not proof.

**3. Stale or thin leader.** *Test:* the most cited pages for a question are dated a year or more back, cover it in a few paragraphs, or list tools without criteria. You saw this on the pages. *Make:* a current, fuller page: this year's facts, real criteria, numbers with sources, the follow-up questions answered. Fresher pages are cited more (evidence O2).

**4. Own page falling short.** *Test, three variants:* (a) a page that should be cited for a question and is not; (b) a page that is cited but is outdated or thin; (c) the brand is mentioned in answers but its own site is rarely the source. *Make:* an optimization, not a new page: `page-checklist.md`.

**5. Narrative gap.** *Test:* an attribute from "what we want to be known for" that AI attaches to a competitor (`get_semantic_gap`), or does not attach to anyone. *Make:* content that proves the attribute with specifics (data, a case, a method), not a page that asserts it.

**6. Outdated or wrong picture.** *Test:* a hallucination alert, two answers giving different facts, or a traced reservation whose source is old or one-sided. *Make:* the page that states the current fact plainly, or answers the reservation in context. Fix the source too where the brand controls it (`gap-tracing.md`).

## What needs fresh and fuller content the brand should own

Call these out separately; they are the pages worth investing in:

- Questions with many answers and many different cited pages, none dominant: assistants are still looking for a good source.
- Pages cited for many of the brand's questions that are dated and that a competitor or publisher owns.
- Topics where the brand has real, unpublished knowledge (from briefing question 3). Own data is the hardest thing for others to copy.
- Pages with prices, comparisons, rankings or year-specific claims: they age fastest, and should be on a refresh schedule.

## Present the map

Short, ranked, and each line with its evidence:

```markdown
## Where your own content can change something (<window>)
What AI cites here: <formats and shares in one line>. Your site: <citation rate with counts>.

| # | Opening | Questions it serves | What is cited today | What you'd make |
|---|---|---|---|---|
| 1 | Stale leader | "<question>" (+2) | <site>, dated <year>, <what it lacks> | <page> |

**Not worth content right now:** <questions where third-party lists decide the answer; route to rankin-get-mentioned>
**Not checked:** <pages not opened, sections with no data>
```

Then ask which opening to take to Level 1, 2 or 3.

## Honesty

- A cited page's date and depth are observations; say when a page could not be opened.
- Citation counts over a short window are small numbers. Under about 10, call it an early signal.
- An opening is a place to try, not a promise. Say so once.
