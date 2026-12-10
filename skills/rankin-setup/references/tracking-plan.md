# The tracking plan: from what the user wants to what Rankin AI asks

Contents: 1 The goal line · 2 What each goal means for the questions · 3 Questions that name the brand · 4 Several products, markets or buyers · 5 Presenting the plan

## 1. The goal line

After showing one thing about the current setup, ask in one message, with tappable choices where the surface has them:

> What should AI do for you? One line per goal:
> **I want to** be recommended more / improve how AI talks about us / get our facts right / beat a competitor / reach a new market or product
> **for** <topic> **in** <country, language> **for** <buyer>
> Not sure? I'll suggest lines from your site and what AI already says.

That is the whole briefing for most users; it counts as the four questions. Add one optional line if it fits: "What's the question you hear most from prospects?" That question is often the most valuable one in the set.

**Several answers in one slot** (two products, three countries, two kinds of buyer): one line per combination that matters, then ask which matters most this quarter. Do not multiply everything by everything.

**If they don't know,** propose two or three lines and ask them to correct you. Build them from:
- what the brand sells and to whom (its site, the brand description in Rankin AI);
- where AI already names it and where it doesn't (`list_prompts`);
- the rivals AI names in answers;
- the countries in the brand settings.

> Here's what I'd track, change anything:
> 1. Be recommended more for **AI and ML hiring**, in the **UK** (English), for **CTOs at start-ups and scale-ups**.
> 2. Improve how AI talks about us when someone asks about **EvoTalents by name**, in the **UK**.

## 2. What each goal means for the questions

| Goal | What to track | Typical forms | What it shows in Rankin AI |
|---|---|---|---|
| **Be recommended more** | Questions without the brand's name, with the buyer's situation | "Which <category> is best for <situation>?", "What should I use to <job>?", "I'm a <role> at a <company>, who should I call for <need>?" | How often AI names the brand, who it names instead, which pages decide the answer |
| **Improve how AI talks about us** | Questions with the brand's name, plus comparisons | "Is <brand> any good?", "<brand> reviews", "What do people complain about with <brand>?", "<brand> or <rival> for <situation>?" | The tone, the reservations AI raises, the pages behind them |
| **Get our facts right** | Questions with the brand's name about facts, plus Brand Facts | "How much does <brand> cost?", "Does <brand> do <thing>?", "Who runs <brand>?", "Where is <brand> based?" | Wrong or outdated statements and where they come from |
| **Win against a competitor** | Head-to-head and switching questions | "<brand> vs <rival>", "Alternatives to <rival> for <situation>", "Best <category> for <segment where you're strong>" | Who AI prefers and why; pages that name the rival and not the brand |
| **New market or new product** | The "recommended more" set, in that market's language, plus questions naming the new product | As above, written as a local buyer would ask | Presence in that market from the first day |

Most plans combine "recommended more" with one other goal. The question mix per goal is in `prompt-design.md`.

## 3. Questions that name the brand: always tracked, always apart

Explain this to the user in three or four sentences when you propose the topic. The points to make:

**Why track them**
- They show what a buyer who is already considering the brand hears: whether AI vouches for it, what it warns about, what price it quotes.
- They are where tone and wrong statements show up, and where Brand Facts are checked. Without them, nothing shows what AI says about the brand by name.

**How they change the numbers**
- AI names the brand in almost every answer to these, so their naming rate sits near 100%. That says nothing about whether AI recommends the brand.
- Rankin AI's overall figure on the dashboard counts every tracked question. Adding questions with the brand's name pushes that figure up without anything changing for buyers. So read results by topic, and never compare the overall figure before and after adding them.

**How to work with them**
- Read what the answers say, not the rate: the reservations ("potential drawbacks", "limitations"), the facts quoted, the sources.
- Trace anything harmful to its page (`gap-tracing.md`), keep Brand Facts current, look at them monthly.

**How many:** 4 to 8 questions in one topic. Up to about half the set when the main goal is tone or facts.

In the user's words, something like:
> I'd also add a small topic of questions that name you, like "Is <brand> any good?" and "How much does <brand> cost?". They show what someone already considering you is told, and that's where any wrong or unflattering statements turn up. AI names you in nearly all of those answers, so they'll lift your overall number on the dashboard; that's expected, and I'll always show them separately so it doesn't hide anything.

## 4. Several products, markets or buyers

- One goal line each, one topic (or a few) each.
- Buyers in another country often ask in their own language: track in that language. Market and language cannot be changed in bulk later, so confirm them before adding.
- When the plan's question limit is tight, the line that matters most this quarter gets the most questions; say how the limit is split.
- Buyer context goes into the questions themselves ("for a 10-person agency", "under €100 a month"), not into separate features.

## 5. Presenting the plan

First the overview, then the questions:

| Topic | Goal line | Questions | Names the brand? | Market and language |
|---|---|---|---|---|
| <need, in plain words> | Recommended more · <buyer> | 8 | No | UK · English |
| <brand>: reviews and facts | Tone and facts | 6 | Yes | UK · English |

Then the new questions grouped by topic, with one line of why per topic (not per question).

Keep the plan reply to about 600 words in chat, the overview table and example questions included. If it runs over, cut examples first, never the closing block. If there are more than about 15 new questions, show two or three examples per topic in chat and put the full list, with a reason for each question, in a spreadsheet the user can edit (the surface's own sheet if it has one, otherwise an .xlsx file; columns: topic, question, market and language, names the brand, why). Existing questions are listed by count ("plus your 3 current questions"), not repeated.

Close with a short block, seven lines at most:
- what it uses from the plan (questions, topics, markets), any budget change, and what one run costs (questions × the assistants this brand runs on);
- settings changes: a country to add, rivals to add or rename, spellings, a platform or parent to decide on;
- the clean-ups included (at most three);
- what the research was based on, in one line (`research-sources.md`, section 4);
- when the first results arrive and what they will show;
- the question to approve: "Shall I add these to Rankin AI?"
