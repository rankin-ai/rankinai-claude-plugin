---
name: rankin-reports
description: Builds designed AI visibility reports from a brand's live Rankin AI data, as a PDF and an HTML page in the report style saved in Rankin AI or the Rankin AI look. Asks a few tailoring questions (reader, goal, length, period, focus, actions), then produces a short, low-text report with mentions, position, share of voice, topics, citations, the most cited sites, sentiment, accuracy, site audit and an action plan, always splitting branded from unbranded questions and regions. Use when the user asks for a report, readout, baseline, monthly or quarterly update, executive summary, one-pager, deck or PDF about their AI visibility or their Rankin AI data: how AI assistants such as ChatGPT, Gemini or Google AI Mode mention the brand, competitors in AI answers, or the sources AI cites; or wants such a report to send to a boss, client or stakeholder. Requires the Rankin AI connector.
compatibility: Requires the Rankin AI connector. The designed PDF needs code execution (Python with Playwright or a Chrome binary); without it the skill falls back to a formatted document.
---

# Rankin AI reports

A report is for a reader who was not in the conversation and has two minutes. So: few words, one finding per slide, as many light slides as it takes, every number with its count and window, and a clear "do this next". The data comes from Rankin AI; the reader should see that these are counts of real AI answers, not estimates.

## Before the first Rankin call

Read `references/rankin-core.md`. It is short and it governs everything: the first reply, the plain words, saying once where the data comes from, the next move, what needs a yes. Open the other references only when a step needs them: `rankin-rules.md` (tool details, traps, metric definitions), `how-ai-visibility-works.md` (before quoting research), `gap-tracing.md` (to trace a statement to its page), `visibility-brief.md` (when the user pasted a brief, or a plan should carry over to the next conversation).

If a Visibility Brief exists, read it: it holds the goal, the baseline and the action log, and answers most tailoring questions.

## Workflow

1. **Tailor.** Ask the questions in `references/tailoring.md` in one message. Skip any the user or the brief already answered. If the user says "just make it", use the defaults listed there and say which you used.
2. **Pull.** Use the call list in `references/sections-and-metrics.md` for the chosen sections only. The calls there are the light ones; several Rankin tools return very large payloads if called without the filters shown.
3. **Check before you write.**
   - Mention rate 0%? Check the brand's aliases first (rulebook section 3) and say so if they are missing.
   - Under about 30 answers behind a number: label it "too early to call".
   - Any page you name as an outreach target: open it and confirm the brand is absent. Mark unopened ones "Not opened".
   - A section with no data (no branded prompts, no mentions to score sentiment on, no brand facts, no site audit) is not dropped silently: it goes on one "not measured yet" page with what switches it on.
4. **Style.** `get_white_label_settings` reads the report style saved in the Rankin AI app. If one is saved, use it (name, website, colour, footer note, attribution, logo via `get_white_label_logo`) and say so in one line. If none is saved, use the Rankin AI look (the script default). If the user wants other branding for this report, ask in the chat for the name, colour, footer line and logo image, and use only what they give. These tools only read the style; it is changed in the Rankin AI app. An explicit request from the user wins.
5. **Build.** Write the report spec (JSON) and run the builder. Format: `references/report-spec.md`.
   ```
   python3 scripts/build_report.py spec.json out_dir
   ```
   It writes `report.html` (self-contained) and `report.pdf`, and prints `WARN` lines for pages with too many words, tables that are too long, or content that runs off the page. Fix every warning about overflow; treat word warnings as a prompt to cut.
6. **Look at it.** Open the rendered pages and check them before sending. Then deliver the PDF and the HTML file.
7. **Close.** In chat: three lines on what the report says, what you could not verify, and one next step in Rankin AI. Update the brief's baseline and action log if one exists.

If code cannot run in this environment, write the same pages as a formatted document (headings, short tables, the same order and wording rules) and say that the designed PDF needs code execution. Rankin AI's own PDF is also available with `create_report` (spends one report from the plan; ask first).

## Rules that make it a good report

- **Title = finding.** "AI names you in 12% of answers; your top rival in 61%", not "Mentions overview".
- **Count and window on every number.** "0 of 1,594 answers, 1–28 Nov", never a bare percentage.
- **Branded and unbranded never mix.** A question that names the brand almost always gets the brand in the answer, so a blended rate flatters. Report unbranded first; branded on its own page. Explain this in one sentence on the scope page.
- **Regions never mix.** One set of pages per country, or one country per report.
- **Plain words.** Say "questions", "answers", "AI assistants", "list articles". Explain each metric in one line the first time it appears (wording in `references/sections-and-metrics.md`).
- **One "What this means" per page**, one or two sentences.
- **Actions are specific and start with link building for AI search** unless the data points elsewhere (rulebook section 7): named pages, what to do in Rankin AI, how we will know.
- **No guarantees, no invented causes.** "After X went live, the rate on that question moved from A to B (counts)". Changes usually take 30 to 60 days to show.
- **Only the user's own plan limits** (rulebook section 13).
- **Light slides, not few slides.** One idea and about 90 words per slide, one main block plus one callout, large type. Split a crowded slide in two rather than squeezing it. Full rules in `references/tailoring.md` (Density rules).

## Report types

| Type | For | Pages |
|---|---|---|
| Baseline | First report on a brand; where we stand and what to do | 16–22 |
| Monthly or quarterly progress | What changed, what the work produced, what next | 10–16 |
| Executive summary | A boss with two minutes | 4–6 |
| One-pager | A single slide for a deck or email | 1 |
| Competitor readout | Who AI names instead and why | 8–12 |
| Citations and sources | What AI reads, where to get placed | 8–12 |
| Reputation and accuracy | What AI says, where it is wrong | 8–12 |

Section order for each type is in `references/tailoring.md`.

## Hand-offs

| Need | Skill |
|---|---|
| The diagnosis or strategy behind the report | rankin-ai-visibility |
| Draft outreach for the pages in the report | rankin-get-mentioned |
| Fix tracking (aliases, prompts, facts) found while reporting | rankin-setup |
| Client-facing proposals, briefs, portfolio views | rankin-for-agencies |
