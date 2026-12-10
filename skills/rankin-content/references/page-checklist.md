# What makes a page usable in AI answers: the checklist

Use it to review a draft or an existing page. For each miss, tell the user what to change and why it matters, in a line. The reasons trace to the evidence library; keep the claims that modest.

## 1. It answers a specific question, immediately
- The page targets one buyer question (from the tracked prompts) and answers it in the first two or three sentences, in plain words.
- The title and first heading state the question or the answer, not a slogan.
- Why: assistants pull the passage that most directly answers the sub-question they searched for (O3).

## 2. It covers the follow-up questions
- Who it is for and not for, price, how it compares, limits, how to start. Each under its own clear heading, each answer able to stand alone.
- Why: one question fans out into several searches; each section is a chance to be the passage used (O3).

## 3. It is concrete
- Real numbers with units and dates, specific names, examples. "Cuts reporting time from 4 hours to 20 minutes for a 10-client agency" instead of "saves time".
- Why: in the Princeton GEO study, adding statistics was among the changes that most raised visibility in generated answers; keyword stuffing did not help (O1).

## 4. It shows its sources
- Claims link to the primary source: the brand's own data, documentation, a named study. Outside sources are named in the text.
- Quotes from named people with their role, where they add something (a customer, an in-house expert).
- Why: citing sources and adding quotations were the other top changes in the same study (O1).

## 5. It is true and matches Brand Facts
- Prices, plan names, features, people and dates match `list_brand_facts` and the live product.
- No claims the brief marks as off-limits.
- Why: assistants repeat what the brand's own pages say; an outdated page becomes a hallucination source.

## 6. It is honest in comparisons
- Comparison and "best" pages use stated criteria, include real competitors, and say where a competitor is the better choice.
- The brand does not simply rank itself first without reasons.
- Why: self-promotional "best" lists are often cited while the brand behind them is left out of the recommendation (E6). Third-party lists carry the recommendation (E2), so use the page to inform, and use link building to be on those lists.

## 7. It is easy to parse
- Descriptive headings, short paragraphs, lists for steps and options, a table for comparisons (options in rows, criteria in columns).
- Important content is in the page's text, not only in images, tabs or scripts.
- Why: lists and tables match the formats assistants cite most (E2), and text that is not in the HTML may not be read.

## 8. It is current, and shows it
- A visible "last updated" date that is real. Prices, versions and year references are current.
- Why: assistants prefer fresher pages than classic search does (O2).

## 9. It has a named author or owner and a clear brand
- Who wrote or reviewed it, and why they are qualified, where that fits. The brand and product names are stated in full at least once, spelled consistently.
- Why: experience and expertise signals are part of what Rankin AI's Site Audit scores (E-E-A-T); consistent naming helps the assistant connect the page to the brand.

## 10. It can be reached
- The page is indexable, loads without errors, is linked from relevant pages on the site and from the navigation or hub where it belongs.
- Why: a page assistants cannot fetch cannot be cited. Check with a site audit of this URL (`site-audit.md`).

## How to report a review

```markdown
## Page review: <URL>
Target question: "<prompt>" · Current status in Rankin AI: cited <n> times in <window> / not cited

| # | Check | Status | Change to make |
|---|---|---|---|

Top 3 changes: ...
```
Offer to apply the changes through Content Hub (optimization flow) and state the credit cost.
