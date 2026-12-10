# The three levels: ideas, brief, draft

## Contents
Level 1 Ideas · Level 2 Brief · Level 3 Draft · Moving between levels

Work at the level the user asked for. Each level stands alone and ends by offering the next.

## Level 1: Ideas

**When:** the user wants to work on content and has no topic, or asks "what should we write?".
**Needs:** the briefing and the opportunity map (`content-insights.md`).
**Gives:** 3 to 7 ideas, ranked. Fewer and sharper beats many.

Each idea:

```markdown
### <n>. <Working title, as a reader would search or ask it>
**Type:** <new page / refresh of <URL> / optimization>  ·  **Format:** <comparison, guide, pricing explainer, data piece...>
**Why it matters:** <the opening, with evidence: the questions it serves, your mention or citation rate there, what is cited today and what you saw on those pages>
**What it could change:** <the approach from content-approaches.md, in one line>
**What to include to be the best page on this:** <4 to 6 specifics: the facts, numbers, comparisons, examples and follow-up questions the cited pages lack, and the thing only this brand can add>
**Effort:** <light / medium / heavy>  ·  **Needs from you:** <the data or approval required>
```

Close with: a recommended order and why; what is better solved by getting mentioned on other sites; and "Which one shall I turn into a brief?"

Good ideas are specific to this brand's data. "Write a comparison page" is not an idea. "A comparison of you and <competitor> for <use case>, because <competitor> is named in <n> answers and the cited comparisons are two years old and list no pricing" is.

## Level 2: Brief (outline and strategy for one piece)

**When:** the user has an idea, or one came from Level 1, a report, a strategy action or a traced reservation.
**Needs:** the briefing; the cited pages for the target questions, opened and read.
**Gives:** one brief a writer can work from without asking questions.

```markdown
# Brief: <title>

**Why we're building this:** <the gap, with numbers and window>
**Goal:** <what should change, and the approach>
**Reader:** <who, and what they are deciding>
**Questions it must answer:** <the tracked questions, plus the follow-ups an assistant would also search: price, who it's for, how it compares, limits>

## What is cited today, and how we beat it
| Page | Date | What it does well | What it lacks |
|---|---|---|---|
What ours will have that these don't: <3 to 5 points>

## Angle
<One paragraph: the point of view, and the one thing a reader should remember>

## Outline
1. <Heading>: <what this section says; the fact or example it carries>
   ...
<Open with the direct answer in the first two sentences.>

## Facts and proof to include
| Claim | Source | Status |
|---|---|---|
<Brand Facts, the brand's site, the brand's own data, linked third-party sources. Status: confirmed / needs the user / needs a source>

## Format and length
<Page type, rough length, tables or comparisons to include, date line, author and credentials>

## Where it lives and what links to it
<URL or section; internal links; whether it will be the page to point to in outreach>

## Voice
<The five-line voice note>

## How we'll know
<Target questions; today's citation and mention rate with counts; check at 30 and 60 days>

## Risks and limits
<What must not be claimed; what we could not verify; no guarantee of citation>
```

Close with: what the user needs to supply or approve, and "Shall I write the draft?"

Saving the brief to Rankin AI's Content Hub is optional and only on request: see `content-pipeline.md`.

## Level 3: Draft

**When:** there is an approved brief (from Level 2, or one the user brings).
**Needs:** the brief, the voice note, the facts table with nothing in "needs a source".
**Gives:** the full piece, ready for the user's review.

How to write it:

1. **Follow the brief.** If writing shows the outline is wrong, say so and propose the change; do not drift silently.
2. **Answer first.** The opening two sentences answer the main question. A reader, or an assistant, who stops there still gets it.
3. **Be specific.** Numbers, names, dates, examples. Each section carries at least one concrete fact. Link the source of every figure that is not the brand's own.
4. **Cover the follow-ups.** Price, who it is for and not for, how it compares, limits. Assistants split one question into several searches (evidence O3).
5. **Be fair.** In a comparison, say where the competitor is the better choice. One-sided pages are read and discounted.
6. **Use the brand's voice.** Apply the voice note or the user's style skill. Match person, tone and spelling.
7. **Do your share of the fact-finding.** Public facts are yours to collect: for a comparison or a list, read each competitor's own site and take its facts from there, with the link and the date checked. Leave `[NEEDS]` only for what the brand alone knows (its numbers, examples, prices it has not published). A draft that is mostly markers is not a draft.
8. **If the brand's own facts are missing, say so before writing.** When briefing question 2 went unanswered and the piece depends on it, offer the choice: stop at the brief and send a short list of what is needed, or write now with markers. Do not present a marker-heavy draft as finished.
9. **Mark the gaps.** `[NEEDS: customer result with number]`, `[NEEDS: confirm 2026 price]`. Never fill them with something plausible.
10. **Date it and sign it.** A visible date and a real author with relevant credentials.
11. **Check it** against `page-checklist.md` and every claim against Brand Facts or the brand's site.

Deliver the draft as a document the user can edit, with a short note on top:

```markdown
**Before publishing:** <the [NEEDS] items; facts to double-check; claims legal should see>
**What makes this better than what is cited now:** <3 points>
**After publishing:** send me the live URL and I'll record it so citations are tracked.
```

Deliver the draft as a document the user can edit by default (their format if they named one). Put it in chat only if they ask.

## Moving between levels

- Ideas → Brief: only for the idea the user picks.
- Report or strategy → Brief: carry over the evidence that created the action; do not re-ask what the report already established.
- Brief → Draft: only when the facts table is complete enough; otherwise write with markers and say what is missing.
- Draft → Published: `content-pipeline.md` (C) for tracking, and offer the outreach step from rankin-get-mentioned.
