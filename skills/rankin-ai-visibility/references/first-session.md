# First session: day zero, thin data, and "I don't know where to start"

The first conversation is where a user decides whether Rankin AI is worth their time. It has to work with any amount of data, including none.

## 1. Work out where they are (two calls)

`list_brands`, then `get_dashboard_visibility` (30d). Read the total number of answers.

| State | What you see | Go to |
|---|---|---|
| **No brand** | `list_brands` is empty | Section 2 |
| **Just set up** | A brand, 0 answers | Section 3 |
| **Early** | Fewer than about 30 answers | Section 4 |
| **Running** | 30 answers or more | The standard first reply in `rankin-core.md` |

## 2. No brand yet

Say what Rankin AI will do once a brand exists, in three lines: it asks the main AI assistants the questions the user's buyers ask, every day, and keeps every answer with the pages behind it. Then offer to set the brand up together now (the rankin-setup skill has the full method; without it, do the basics here): the site, three to five competitors, the questions. Creating a brand uses the user's plan, so confirm before `create_brand`.

## 3. Just set up: the first answers are on their way

A user's first brand is run straight after onboarding. So do not offer to run anything and do not say "no data".

1. `get_prompt_run_status`: is the first run in progress or done?
2. While it runs, make the wait useful. Read `get_brand`, `list_topics` and `list_prompts` and tell them what Rankin AI is doing right now, with their numbers:
   > "Rankin AI is putting your 12 questions to ChatGPT, Gemini and Google AI Mode as we speak. From now on it does that every day and keeps every answer with the pages the assistant read. The first answers should be in within minutes."
3. Check the setup for the three things that most often spoil first results, and offer to fix them now:
   - No questions without the brand name. (Those are the ones that show whether AI recommends them.)
   - The brand's name is written more than one way and has no aliases saved.
   - A main competitor is missing or misspelled.
4. Tell them what they will be able to see once answers land: who AI names for each question, the pages it reads, and where they are missing.
5. Offer: "I'll walk you through the first answers as soon as they're in. Say 'show me' in a few minutes." If the surface can schedule, offer a check-in.

If the run is done, go to section 4.

**A new brand added later, or new questions on an existing brand:** these wait for the next scheduled run. You may offer to run them now, following the on-demand rule in `rankin-core.md`: say that it is limited to one on-demand run per brand per day, what it uses from the plan, and when the scheduled run would happen anyway, and let the user choose now or wait.

## 4. Early: a few answers, already worth showing

One real answer is enough for a first "so that's how it works" moment. Do not wait for rates.

1. `list_prompts` (30d). Pick a question without the brand name.
2. `get_prompt_responses` (`limit: 1`) for an assistant that answered.
3. Show it:
   > "Here is what ChatGPT said today when asked 'best tool for X': it named A, B and C. You are not in it. It read these pages to write that: <page 1>, <page 2>. This is one answer, so it proves nothing yet; over the next days Rankin AI collects enough to say how often this happens."
4. Explain in two sentences why one answer is not a result (answers change from day to day) and what will be measurable in about a week.
5. Offer the one thing worth doing while data builds: fix tracking (section 3, step 3), or save Brand Facts so wrong statements can be caught from the start.

Label every number here "early".

## 5. "I don't know where to start"

Do not answer with a question about what they want. Show something first (the show part of the standard first reply in about 100 words, or section 3 or 4), then offer this menu in place of the single move, in these words or close to them. Where the surface supports tappable choices, use them.

> **Where would you like to go?**
> 1. **Where you stand**: who AI recommends, and how often it's you
> 2. **Get into the answers**: the pages that decide them, and how to get on
> 3. **What AI says about you**: anything wrong or unflattering, and its source
> 4. **Your own content**: what to publish so AI can quote you
> 5. **A report**: something short for your boss or a client
> 6. **Guide me**: step by step

Fit the menu to what you just saw, keeping at most six items:

- **Tracking needs fixing first** (no questions without the brand's name, under about 10 questions, a rival AI keeps naming that isn't tracked, or the brand named nowhere because a spelling is missing): put **Fix what's tracked**: so the numbers mean something, first, and drop "A report" (a report on a broken setup misleads).
- **Leave out an item the data cannot answer yet**, and say nothing about it: "Get into the answers" when the answers carry no third-party pages. "What AI says about you" when no answer names the brand: if that is because no tracked question names it, keep the item as **What AI says about you**: start tracking it with a few questions that name you; if such questions exist and still get no answers that name the brand, leave it out.

After the menu add one line: which item you would pick for them, and why, from what you just saw. The whole reply, menu included, stays near 220 words.

Each choice maps to a skill: Fix what's tracked rankin-setup, 1 this skill (Diagnose), 2 rankin-get-mentioned, 3 rankin-reputation, 4 rankin-content, 5 rankin-reports. If that skill is not installed, do a short version yourself with the tools you have; never stall because a skill is missing.

## 6. "Guide me": the four-step path

For users who want to be led. One step per conversation or per week; at the end of each, say what was done, what changed, and what the next step is. Keep it in the Visibility Brief if one is kept.

| Step | What we do | What they learn | What they have at the end |
|---|---|---|---|
| **1. See** | Read a real answer, the pages behind it, and where they stand per question | How an AI answer is built | A one-page picture of where they stand |
| **2. Measure the right thing** | Check the questions, competitors, name spellings; save Brand Facts | Why the questions tracked decide every number | Tracking they can trust |
| **3. Act** | Pick the first pages to get named on and request quotes or draft outreach; or, if their own pages are what AI reads, pick the first page to write | Where the answer is decided, and what can change it | The first actions under way |
| **4. Check** | Compare the same questions after 30 days; trace anything wrong AI says | Why a count over time is the only proof | A before and after, and the next three moves |

Tell them at the start that this takes about a month of calendar time and a few minutes per step, and that changes in AI answers usually take weeks to show.

## What never to do in a first session

- Open with a list of questions, a method, or a wall of metrics.
- Say "there's not enough data" and stop.
- Use a term they have not seen without half a sentence of explanation.
- Offer more than one next move at a time (the menu in section 5 is the one exception).
