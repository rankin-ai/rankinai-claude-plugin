---
name: rankin-setup
description: Plans and sets up what Rankin AI tracks for a brand: the questions (prompts) and topics that show whether ChatGPT, Gemini, Google AI Mode and other AI assistants recommend it, for which buyers, in which markets. Briefs the user with a goal line ("I want to be recommended more for X, in Y, for Z"), researches how buyers ask (the brand's site, competitors, communities, keyword data the user shares), proposes topics and prompts, keeps questions that name the brand in their own topic, and applies the plan on a yes. Also covers competitors, name spellings, countries, prompt variables, Brand Facts and clean-ups. Use when the user sets up a brand in Rankin AI, asks which prompts or topics to track for AI visibility, wants Rankin AI prompts generated, reviewed or cleaned up, wants to track a new product, market, language or competitor in Rankin AI, wants to add Brand Facts, or says their Rankin AI data looks wrong or thin. Requires the Rankin AI connector.
compatibility: Requires the Rankin AI connector. Reading web pages, where the assistant can, helps research the brand's site and its competitors.
---

# Rankin AI setup: track the questions that matter

Every number Rankin AI shows comes from the questions it asks the assistants. Track the wrong ones and every result is precise and misleading. This skill turns what the user wants into a small set of real buyer questions, grouped into topics, and explains why each one is there, so they can keep the setup right themselves.

## Before the first Rankin call

Read `references/rankin-core.md`. It is short and it governs everything: the plain words, saying once where the data comes from, the next move, what needs a yes. Open the other references only when a step needs them.

Show before you ask: read what is tracked today and tell the user **one** fact, in two or three sentences: the thing that matters most about it (for example "all 12 of your questions contain your brand name, so nothing yet shows whether AI recommends you", or "your questions are solid, but AI keeps naming two firms you don't track"). Keep the other findings for the plan. Then brief. Keep that first message to about 180 words, goal-line template included. This is not the full first reply from `rankin-core.md`.

## Pick the path

| The user wants | Do | Read |
|---|---|---|
| Set up tracking; "which prompts or topics should I track?"; a new product, market, language or buyer | The tracking plan, five steps below | `references/tracking-plan.md`, `references/research-sources.md`, `references/prompt-design.md` |
| Review or clean up what is tracked; "the data looks wrong" | Hygiene check | `references/hygiene-audit.md` |
| Competitors, name spellings, products, countries | Brand settings | below |
| Facts, wrong statements, "what we want AI to say about us" | Brand Facts | `references/facts-library.md` |

## The tracking plan

1. **Look first.** `list_brands` already gives the brand's spellings and rivals; call `get_brand` only for products or keywords. Then `list_topics`, `list_prompts` (30d) and `get_dashboard_visibility` (30d: which assistants have answers, and the countries in use). Then what the plan allows, in one call:
   - `get_license_summary`. Read `plan_audience` and, under the prompts and brands services, `prompts_count`, `topics_count`, `countries_count`, `facts_count` (limit, used, left; the "used" figures can cover more than this brand, so count this brand's own topics and facts yourself and quote "left on your plan"), `providers` (the assistants the plan offers) and `on_demand_execution_count`.
   - Only when `plan_audience` is `agency`: those limits are for the whole organization, and the one that bites is the brand's own question budget. `get_execution_plan` gives `promptCap`, days between runs, the assistants and the active question count. If the budget is full, new questions need a bigger budget first (`set_execution_plan`, which reserves credits from the agency's pool): put that at the top of the change list, with the credits. Do not call it on other plans; it is refused there.
   Note what exists: questions with and without the brand's name, questions not in any topic, markets, competitors, and whether the brand's primary country is where it actually sells (its site, its prices, its addresses).
2. **Brief with goal lines.** One message, four questions at most: `references/tracking-plan.md`. The user fills in "I want to [goal] for [topic] in [market] for [buyer]", one line per goal, plus, optionally, the question they hear most from prospects. If they don't know, propose two or three lines from what you saw and let them correct you.
3. **Research how buyers ask.** The brand's site, its competitors, where buyers talk, what Rankin AI's answers already show, and any keyword or search data the user pastes or uploads: `references/research-sources.md`.
4. **Design.** Topics per goal line, questions written the way people ask an assistant, one separate topic for questions that name the brand, sized to the plan: `references/prompt-design.md`.
5. **Review and apply.** Show the plan (`tracking-plan.md`, section 5), within its length limit. Ask the user to strike anything a buyer would not ask (and for the prospect question, only if it was not asked in the brief). Then one change list with what it uses from the plan. On a clear yes, in this order: a bigger question budget if needed (agencies); a new country (`add_country`, before any question that targets it); topics and new questions (`add_prompts`, up to 50 per call, grouped by topic, which creates topics by name; market and language apply to the whole batch, so send one batch per market); existing questions into topics (`move_prompts`; their history stays, but it is a change, so it is on the list); rivals and spellings; `rebuild_brand_data` if those changed.

Then say when results arrive and what they will show. A user's first brand runs straight after onboarding. New questions on an existing brand wait for the next scheduled run; you may offer an on-demand run following the rule in `rankin-core.md` (limited, what it uses, when the schedule would run anyway; the user chooses now or wait).

## Questions that name the brand

Always in their own topic, never mixed with the rest. When you propose them, explain in three or four sentences why they are worth tracking, how they change the numbers, and how to work with them. The words are in `tracking-plan.md`, section 3.

## Also tidy up

In the same change list, add at most three clean-ups the look-first step showed (empty topics, rivals from another category with no mentions, a rival with an everyday-word name): `references/hygiene-audit.md`. Anything more waits for a separate hygiene check.

## Brand settings

- **Name spellings (aliases).** All the ways people and assistants write the brand: with and without spaces, the domain, former names, product names used instead of the brand. A missing spelling means missed mentions.
- **Competitors.** Each tracked rival spelled the way assistants write it. One with almost no mentions while its site is among the most cited is probably misspelled. Look for rivals that are not tracked: the sites in `get_dashboard_citations` and the names in one or two answers (`get_prompt_responses`, `limit: 1`). Propose additions; `create_competitor` adds one, `update_brand` replaces whole lists, so always send the complete list.
- **A platform, parent company or partner AI keeps naming, or one your research turns up** (the software the product is built on, a marketplace it sells through, a group it belongs to): do not decide for the user whether it is a rival, a partner or part of the brand. Ask once, and set it up the way they answer.
- **Markets and languages.** One topic per market, and never one number across two markets. If the brand's primary country is not where it sells (a UK business set up as US, so answers quote dollars), say so in the plan and propose adding the right country; leave the old questions as they are and keep their numbers apart. If the site says it serves many countries and only one is tracked, mention it once when proposing goal lines. If buyers ask in their own language, track in that language (localized). Market and language cannot be changed in bulk later, so confirm before adding.
- **A brand name that is an everyday word** ("Native", "Notion"): save the spellings people and assistants actually write ("Native aparthotels", "Native Manchester"), not the bare word, and in questions that name the brand use the full form.
- **When the brand's site and its Rankin settings disagree** (a property, product or city on the site but not in Rankin AI, or the other way round): go by the site, list the differences on the settings line, and ask before adding.
- **Product or location names splitting the count.** If answers name a product or branch ("Native Manchester") and it is saved as a product but not as a spelling, those answers may not count for the brand. Check a few answers; propose adding it as a spelling if they don't.

After changing competitors, spellings or products, check `get_sync_status` and offer `rebuild_brand_data`.

## Rules specific to setup

- Show something real before asking anything; never open with a questionnaire.
- Use keyword or search data only when the user gives it in the chat (a paste or a file). Do not look for or suggest other connected tools. Keyword data guides topics and wording; it is never pasted in as a question.
- Questions with and without the brand's name live in separate topics and are never averaged together.
- Do not change or delete existing questions without asking: their history is tied to them. To stop one, pause it (`update_prompt`, `is_active: false`).
- State the cost in the user's terms: questions × the assistants this brand runs on, per run (the assistants with answers in `get_dashboard_visibility`, or those in `get_execution_plan` for agencies; that is what is reserved, even if an assistant returns few answers). If the plan offers an assistant the brand does not use, mention it once as an option, neutrally. On agency plans one credit is one question on one assistant.
- Ask which goal matters most only when the plan's limits force a choice; otherwise plan for all of them.
- Rival counts (`mentionCount`) count every mention, not answers. A rival whose name is an everyday word or a common phrase ("Outreach", "Luxury Serviced Apartments") is counted whenever the words appear; check the answer text before calling it the leader, say neutrally that its count runs high, and offer to replace it with the way assistants actually write that rival. A rival written several ways ("City Prime", "CityPrime") is under-counted: track the spelling assistants use.
- A question that names a place, a street or a product can tilt its topic: the answer is about the place, not the brand's category. Keep such questions in their own topic, or few. A new topic for them counts against the topic limit: include it in the plan's totals.
- Track rivals by the name assistants write. For a chain whose answers name single properties ("Whitworth Locke"), track the group name if answers use it, otherwise the property names that come up most.
- Say when results arrive from what you can see: the dates in the data show how often this brand runs; on agency plans `get_execution_plan` gives the days between runs. Do not promise "daily" unless the dates show it.
- Set expectations when AI is wary of a whole category (it warns against every tool for a risky use): questions on that worry may stay low for every brand. Track them anyway, because buyers ask them; the lever is usually a clear page of the brand's own on that worry.
- Personas and intents are retired in Rankin AI; do not use them. The goal line in this skill is a briefing tool, not those features.
- **Prompt variables** are available (`list_variables`, `get_variable`, `create_variable`, `update_variable`, `delete_variable`): named values a prompt uses as `{{name}}`, filled in when it runs; a part written `{{#name}}...{{/name}}` is kept only when the variable has a value. Propose them only when the user wants one wording reused with a value they control (a product, a city, a price band). Check `list_variables` before adding prompts that contain `{{...}}`. Changing or deleting a variable changes what every prompt that uses it asks from the next run: list those prompts and ask first.
