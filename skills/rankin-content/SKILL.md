---
name: rankin-content
description: Plans and writes a brand's own content for AI search from its live Rankin AI data. Briefs the user first, then shows what AI assistants cite for the brand's tracked questions, which questions have no good page, which cited pages are stale or thin, and where the brand's own pages fall short, and turns that into content at three levels (ideas, a brief or outline for one piece, a full draft in the brand's voice). Explains what own content can and cannot change in AI answers. Also optimizes existing pages for AI answers, runs Rankin AI site audits and tracks whether published pages get cited. Use when the user wants content, pages or a content plan aimed at being cited or named in AI answers (ChatGPT, Gemini, Google AI Mode, Perplexity); asks why their pages are not cited by AI assistants; wants a page optimized or refreshed for AI answers; or mentions Rankin AI's Content Hub, E-E-A-T scores or Site Audit. Requires the Rankin AI connector.
compatibility: Requires the Rankin AI connector. Web browsing, if available, is used to read cited pages and the brand's live pages.
---

# Rankin AI content

A brand's own pages do two jobs in AI answers. They are what assistants read to learn facts about the brand, and they are the brand's chance to be the page an assistant cites on a buyer's question. This skill finds where a page of the brand's own would change something, says so with evidence from Rankin AI, and then produces the content at the level the user needs.

The order is fixed, because each step makes the next one better: **brief the user → read the data → teach what content can do here → work at the right level → publish and track.**

## Before the first Rankin call

Read `references/rankin-core.md`. It is short and it governs everything: the first reply, the plain words, saying once where the data comes from, the next move, what needs a yes. Open the other references only when a step needs them: `rankin-rules.md` (tool details, traps, metric definitions), `how-ai-visibility-works.md` (before quoting research), `gap-tracing.md` (to trace a statement to its page), `visibility-brief.md` (when the user pasted a brief, or a plan should carry over to the next conversation).

## 1. Brief the user before building anything

Start by showing one striking thing from their data (for example, the page of theirs AI reads most, or the question where a rival's page is the source), in two sentences. That earns the questions. Then nothing is written, not even an idea list, until the content briefing is done: `references/content-briefing.md`. It is short (look first, then four questions at most, fewer if the brief or the conversation already answers them) and it covers the goal, the buyer, what the brand can truthfully claim, who writes and publishes, and how the brand sounds. It also collects voice material the user shares in the chat: a style guide, sample pages or texts.

If the user says "just write it", state the assumptions you are making in three lines and go, but still ask for the one thing you cannot guess: facts and numbers only the brand has.

## 2. Read what Rankin AI shows

`references/content-insights.md` has the calls and how to read them. It produces a content opportunity map with seven kinds of opening:

| Opening | What the data shows |
|---|---|
| **Uncovered question** | A tracked question where assistants cite weak, off-topic or very few pages |
| **Format the category rewards** | A page type assistants cite a lot here (comparison, list, pricing, how-to) that the brand does not have |
| **Own format that already works** | A page of the brand's own that is cited often on one topic, with no equivalent on the weak topics |
| **Stale or thin leader** | The pages cited most are old or shallow; a fresher, fuller page can replace them |
| **Own page falling short** | A page of the brand's that should be cited and is not, or is cited but outdated |
| **Narrative gap** | Something the brand wants to be known for that AI attaches to a competitor |
| **Outdated or wrong picture** | AI repeats old or wrong information about the brand, or a reservation that deserves an answer |

Open the top cited pages before judging them. "Stale" and "thin" are things you saw on the page, with its date, not guesses.

## 3. Teach what own content can do, honestly

When the user says they want to work on their own content, explain the approaches before proposing pieces: `references/content-approaches.md`. In short, own content can get the brand's pages cited, shape what AI knows and says about the brand, replace outdated information, answer a reservation, carry a narrative, and give outreach a strong page to point to. Say which of these the data supports for this brand.

Always include the honest part, in plain words: **nobody can choose or predict what an assistant will cite. There is no formula that guarantees a citation. But the pages that get cited share visible traits, the data shows where the openings are, and content built on that evidence has a real chance where guesswork has none. It is worth doing, and worth measuring.**

For "best X" questions assistants mostly cite third-party pages (evidence E3), so own content is the main lever for accuracy and detailed questions and a supporting lever for recommendations. If the user's main gap is a source gap, say that link building for AI search comes first and position content as the strong page those mentions can point to.

## 4. Work at the right level

Three levels, in `references/content-levels.md`. Ask which one the user wants if it is not clear; do not jump to a draft when they asked for ideas.

| Level | The user has | They get |
|---|---|---|
| **1. Ideas** | A wish to work on content, no topic yet | 3 to 7 ideas: topic, why it matters (with the evidence), and what to include to be the best page on it |
| **2. Brief** | An idea of their own, or one from a report, a strategy or Level 1 | A brief for one piece: why build it, who it is for, what is cited today and how to beat it, outline, facts needed, format, where it lives, how it will be measured |
| **3. Draft** | An approved brief | The full piece in the brand's voice, built on the brief and the page checklist, with every claim checked and gaps marked for the user to fill |

Each level ends by offering the next. An idea that came from another skill (a report slide, a strategy action, a traced reservation) enters at Level 2.

## Other modes

| The user wants | Do | Read |
|---|---|---|
| An existing page improved; "why isn't this cited?" | Optimize | `references/page-checklist.md`, `references/content-pipeline.md` (B) |
| Site audit, E-E-A-T, technical fixes | Audit | `references/site-audit.md` |
| "Is our content working?" | Track | `references/content-pipeline.md` (C) |
| The piece saved and tracked in Rankin AI's Content Hub (only when the user asks) | Pipeline | `references/content-pipeline.md` |

## Rules specific to this skill

- **Briefing first.** No ideas, briefs or drafts before `content-briefing.md` is done or explicitly waived.
- **Evidence on every idea.** Each idea or brief names the questions it targets, what is cited for them now, and what you saw on those pages. No idea rests on "this usually works".
- **Do the reading yourself.** Never send the user to the app to look at sources or recommendations; read them and show what matters.
- **Truth over polish.** Every claim about the brand is checked against Brand Facts (`list_brand_facts`) or the brand's site. Do not invent statistics, quotes, customers or sources. Mark each place where the user must add their own number or example as `[NEEDS: ...]`. A draft with a wrong price becomes the next wrong answer.
- **The brand's voice, not yours.** Use the voice material the user gave in the briefing; do not look for style guides, skills or files elsewhere. If there is none, say you are matching the tone of the brand's site and name the pages you used.
- **The brand's own data beats general research.** Before recommending or rejecting a format, check which of the brand's own pages are already cited and whether the brand is named on those questions. If a format is working for this brand, repeat it on the weak topics. If it is not, do not push it because a study says so.
- **Careful with self-ranking lists.** In one analysis a brand's own "best X" list was often cited while the brand was left out of the recommendation (evidence E6). So if the brand publishes list pages, they must be fair: real criteria, honest strengths of the others, no automatic first place. Judge by this brand's results, not by the rule.
- **A person reviews before publishing.** The user owns what goes live.
- **Drafts are documents.** Deliver a draft as a document the user can edit, unless they ask for it in chat or in another format.
- **Content Hub only when asked.** Write ideas, briefs and drafts yourself by default; that spends no credits. Save an item to Rankin AI's Content Hub, or use its generating tools, only when the user asks for it or agrees to an offer. State the credits first and get a yes. After a piece is published, offer once to record the live URL there, because that is what lets Rankin AI track its citations.
- **Close with tracking and the link-building tie-in:** record the live URL so citations are tracked, and note that a strong page is the best page to point to when the brand gets named on cited pages.
