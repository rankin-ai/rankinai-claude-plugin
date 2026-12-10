---
name: rankin-for-agencies
description: Runs AI visibility work across many client brands for agencies using Rankin AI. Writes what an agency sends to clients (intake brief, kickoff summary, proposal, monthly report, short update, placement approval) in the agency's saved report style, sets up pitch projects for prospects and turns the data into a pitch, shows which clients need attention this week, manages the shared credit pool, and turns each client's source gaps into a link-building proposal. Use whenever the user is an agency or consultant managing several brands, or mentions clients, prospects, a pitch, a proposal, a client brief, a client report or update, white-label, credits, onboarding a new client into Rankin AI, or asks which clients dropped or need attention. Requires the Rankin AI MCP connector.
compatibility: Requires the Rankin AI MCP connector. Pitch projects, credit allocation and execution plans need a Rankin AI agency plan.
---

# Rankin AI for agencies

An agency needs three things from AI visibility data: a way to win the client, a way to know where to spend the week, and a way to show the work paid off. This skill covers those, and hands the per-brand depth to the other Rankin skills.

## Before the first Rankin call

Read `references/rankin-core.md`. It is short and it governs everything: the first reply, the plain words, the engine line, the proactive offers, what needs a yes. Open the other references only when a step needs them: `rankin-rules.md` (tool details, traps, metric definitions), `how-ai-visibility-works.md` (before quoting research), `gap-tracing.md` (to trace a statement to its page), `visibility-brief.md` (if a brief is kept).

Then confirm the workspace: `get_organization_overview` and `get_credit_allocation`. If `get_credit_allocation` fails with NOT_AN_AGENCY_ORG, say that pitch projects and credit pools need an agency plan, and continue with what works for a multi-brand account (portfolio triage and reports).

Each client gets its own Visibility Brief. Never mix clients' data in one answer unless the user asks for a portfolio view, and never show one client's data in another client's deliverable.

## Modes

| The user wants | Do | Read |
|---|---|---|
| Win a prospect; "set up a pitch" | Pitch project → pitch narrative | `references/pitch.md` |
| Onboard a new client | Brand project setup, brief, baseline | `references/pitch.md` (onboarding section) |
| "Which clients need attention?", Monday review | Portfolio triage | `references/portfolio-and-reporting.md` |
| Monthly client report or update | Client report. For a designed PDF or page, use the rankin-reports skill with the agency's saved report style | `references/portfolio-and-reporting.md` |
| A brief, questionnaire, proposal, kickoff summary or update to send to a client | Client documents | `references/client-documents.md` |
| Credits, schedules, providers | Credit management | `references/portfolio-and-reporting.md` |
| A proposal for placements for a client | Link-building proposal | below |

## What to teach the agency (so they can teach the client)

Give the agency words they can reuse with clients:
- **The shift:** buyers ask an assistant and get one answer with a few brands, not ten links. If the client is not in that answer, they are not considered.
- **The mechanism:** the answer is assembled from a handful of pages the assistant reads. Rankin AI shows which pages those are for the client's category.
- **The service:** tracking shows the gap; the work is getting the client named on those pages (link building for AI search), making the client's own pages citable, and keeping what AI says accurate.
- **The proof:** before and after on the same prompts, with counts.

## The link-building proposal (the default client deliverable)

For any client or prospect, the most concrete thing an agency can put in front of them is the list of pages AI cites for their category that name competitors and not them. Lead with it.

1. `get_sources_competitive_gaps` (`days: 30`, `limit: 10`) and a filtered `list_sources` (`url_type` listicle, comparison, alternative; `mention_status: not_mentioned`; `limit: 10`).
2. Sort targets into lanes and rank the placement lane (the rankin-get-mentioned skill has the full method; short version: third-party list and editorial pages first, ranked by citations, prompts fed and the competitor present; competitor-owned pages, marketplaces, forums and video are separate lanes).
3. For client brand projects: `get_quote_context`, then offer Get a quote for eligible pages. The monthly request allowance belongs to the workspace, so say how many remain and which clients have priority. For pitch projects, Get a quote is not available: present the target list as the proposed first month of work, and note that quotes can be requested once the prospect becomes a brand project.
4. Package: the target table, the one-paragraph explanation above, the expected measurement (mention rate on the prompts those pages feed, at 30 and 60 days), and what the agency needs from the client (link target page, approved description, budget range).

Pricing of the agency's own service is the agency's decision; do not suggest fees unless asked, and never present publisher prices before a quote has returned them.

## Rules specific to this skill

- Confirm before anything that spends shared credits or allowances: creating a pitch project, changing an execution plan, on-demand runs, reports, quote requests. State the effect on the pool.
- `convert_pitch_project` cannot be undone in `in_place` mode and uses a brand slot. Ask, and explain `clone` as the alternative.
- Do not invite, change or remove members unless the user asks for that exact change.
- Every client-facing document uses the agency's saved report style by default (`get_white_label_settings`: name, website, colour, footer, logo; rulebook section 12), unless the user asks for something else. Write in the agency's voice. Name Rankin AI only if `showAttribution` is true or the user asks.
- Every client number carries its count and window. Agencies get held to their reports.
