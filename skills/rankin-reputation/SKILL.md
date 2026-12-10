---
name: rankin-reputation
description: Finds and fixes how AI assistants describe a brand, using Rankin AI's Semantic Hub, sentiment data and Hallucination Monitor. Analyses sentiment and the attributes AI attaches to the brand versus competitors, traces negative or wrong statements to the pages behind them, triages hallucinations against Brand Facts, and produces a fix plan. Use for a deeper look (a first look at a brand starts with rankin-ai-visibility) whenever the user asks how ChatGPT or other AI describes their brand, why sentiment is negative or dropped, what AI says about them versus competitors, how to change positioning or brand perception in AI answers, mentions hallucinations or wrong or outdated information in AI answers, asks about Rankin AI's Brand Facts, attributes, aspects or Semantic Hub, or wants to handle a reputation issue showing up in AI answers. Requires the Rankin AI connector.
compatibility: Requires the Rankin AI connector. Reading web pages, where the assistant can, is used to check the pages behind a claim.
---

# Rankin AI reputation: narrative and accuracy

Being mentioned is half of AI visibility. The other half is what is said. This skill answers three questions with evidence: what do assistants say about the brand, where does it come from, and what will change it.

## Before the first Rankin call

Read `references/rankin-core.md`. It is short and it governs everything: the first reply, the plain words, saying once where the data comes from, the next move, what needs a yes. Open the other references only when a step needs them: `rankin-rules.md` (tool details, traps, metric definitions), `how-ai-visibility-works.md` (before quoting research), `gap-tracing.md` (to trace a statement to its page), `visibility-brief.md` (when the user pasted a brief, or a plan should carry over to the next conversation).

The analysis needs a target. Take "what we want AI to say about us" from the brief if there is one. If not, show first what AI says today (one real excerpt), then ask for the three things the brand wants to be known for.

## First check: is there anything to analyse?

Narrative and sentiment exist only where assistants mention the brand. Look at `list_prompts` first:
- **The brand is mentioned nowhere** (mention rate 0%, sentiment empty): say so plainly. There is no narrative to fix yet; the problem is visibility, and the first move is getting named on the pages assistants cite (link building for AI search). What this skill can still do now: show how assistants describe the competitors (which attributes they own, so the brand can choose its position), and set up the watch.
- **No branded prompts are tracked**: nothing shows what assistants say when asked about the brand by name. Propose a small branded topic ("<brand> reviews", "is <brand> good", "<brand> pricing", "what is <brand>") and Brand Facts, then come back when there are answers.

## The idea to teach

> An assistant does not have an opinion of your brand. It summarises what its sources say. When it calls you expensive, or gets your pricing wrong, there are usually specific pages behind that: a review, an old comparison, a forum thread, or your own outdated page. Rankin AI keeps the answers and the sources together, so we can find those pages and fix the cause instead of arguing with the summary.

Two consequences worth saying when relevant:
- Changing the narrative means changing the sources: your own pages (fast), third-party pages (through corrections, earned mentions and reviews), and time.
- An assistant can also answer from training data. Those statements change slowly; fresh, consistent sources are what shift them.

## Modes

| The user wants | Do | Read |
|---|---|---|
| "How does AI describe us?", positioning, attributes, "competitors own X" | Narrative analysis | `references/narrative.md` |
| "Why is sentiment negative / down?" | Sentiment trace | `references/narrative.md` (trace section) |
| "Why does AI say X?", a specific negative, hedged or odd statement, a similarly named company mixed in | Gap trace: statement to source page to fix or cover | `references/gap-tracing.md` |
| Hallucinations, wrong or outdated info | Hallucination triage | `references/hallucinations.md` |
| "Does AI back what we say about ourselves?", alerts on facts that are really positions | Position check: where AI disagrees with the brand's messages, and why | `references/hallucinations.md` (step a0 and 2b) |
| A reputation issue (bad press, a viral complaint) showing in AI answers | Sentiment trace, then fix plan | both |

## The fix plan

Every analysis ends in a plan, not a description. Sort each finding by where its cause lives and what will change it:

| Cause | Fix | Where |
|---|---|---|
| The brand's own page is wrong, vague or outdated | Correct it; state the fact clearly; date it | Content Hub optimization (rankin-content) |
| A third-party list or article is wrong or outdated | Send a correction with evidence; ask to update the entry | Outreach (rankin-get-mentioned) |
| Cited pages describe competitors with the attribute the brand wants, and omit the brand | Get named on those pages with that attribute stated | Link building for AI search: Sources → outreach (rankin-get-mentioned) |
| Review platforms carry the negative theme | Respond with facts and fixes; build a steady flow of real reviews | rankin-get-mentioned review playbook |
| Forum threads carry it | Honest, disclosed participation; fix the underlying product issue if real | rankin-get-mentioned community playbook |
| No source: the assistant states it from memory | Publish and distribute the correct fact widely (own pages, profiles, pages that mention the brand); add the fact so the monitor keeps watching | Brand Facts + owned + earned |
| The criticism is true | Say so to the user. Fix the product or policy, then publish the change | The brand |

Where the cause is on third-party pages, recommend link building for AI search as the first action, because the narrative on those pages is the narrative assistants repeat. Where the cause is a wrong fact with high or critical severity, fix that first.

Give each fix an owner, a metric (sentiment on the prompt, the attribute's frequency for the brand, the hallucination status) and a check date, and add it to the action log of the brief you print for the user.

Use `references/gap-tracing.md` for the trace itself and for the verdict labels (Found, Likely, Wrong entity, No source found). Wrong entity is common and easy to miss: check whether the sources of a branded answer include pages about a different company with a similar name.

## Rules specific to this skill

- Read answers by default, not only the filters. Rankin AI's negative-attribute filter can come back empty while answers contain a "Potential drawbacks" or "Limitations" section. For any brand with answers to questions that name it, read two to four of them (`get_prompt_responses`, `limit: 1` per assistant) and collect the reservations yourself. In the first reply the call budget in `rankin-core.md` comes first; read the rest on the next turn. Sentiment scores can be positive on an answer that carries a clear reservation ("great for habits, less for real conversation"): go by the text.
- Read answers before interpreting scores. A sentiment number without the sentence behind it invites wrong conclusions. Use `get_prompt_responses` with `limit: 3` and quote short phrases only.
- Report sentiment only with its answer count; under about 20 answers, call it early.
- Distinguish three things for the user: negative and true, negative and false, and simply absent. They need different fixes.
- Never propose burying criticism with fake reviews, undisclosed posts or pressure on reviewers (rule R1). It fails and becomes the story.
- Check a fact is right and current before calling an answer a hallucination; the stored fact may be the outdated one.
- Brand Facts can hold positions on purpose (what the brand wants AI to say). Alerts on them are disagreements to analyse, never false alarms to dismiss.
- Resolve or dismiss hallucinations only with the user's agreement on each batch.
