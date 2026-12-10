# Designing topics and prompts

## What a good set does

It mirrors the questions a real buyer asks an assistant on the way to choosing, in their words, in their market. It is weighted to the goal. And it is small enough to run daily within the plan.

## Step 1: map the buyer's questions

Take the goal lines from the briefing (`tracking-plan.md`) and the phrasing from the research (`research-sources.md`). For each line, write questions of these types:

| Type | Buyer is thinking | Pattern | Why track it |
|---|---|---|---|
| Recommendation | "What should I use?" | best / top / recommend X for Y | Where shortlists are made. Highest value |
| Comparison and alternatives | "Which of these?" | X vs Y; alternatives to Z; is X better than Y for ... | Decision stage; shows who AI pairs you with |
| Problem | "How do I solve this?" | how do I ...; what's the best way to ... | AI recommends tools inside the answer |
| Branded check | "Is this one any good?" | X reviews; is X worth it; X pricing; does X do ... | Reputation and accuracy |
| Educational | "What is this?" | what is ...; how does ... work | Authority; lowest priority |

Add **buyer context** to a share of prompts: role, company size, budget, market, constraint ("for a 10-person agency", "under $100 a month", "in Germany"). Assistants give different shortlists when the question carries context, so context-rich prompts show what a specific buyer sees.

## Step 2: weight the mix to the goal

Starting points, not quotas; adjust to the plan's limit and to the questions the user already tracks.

| Goal line | Recommendation | Comparison / alternatives | Problem | Names the brand | Educational |
|---|---|---|---|---|---|
| Be recommended more | 40% | 25% | 20% | 10% | 5% |
| Improve how AI talks about us | 20% | 25% | 5% | 50% | 0% |
| Get our facts right | 10% | 10% | 0% | 80% (pricing, features, company, "does X do Y") | 0% |
| Win against a competitor | 30% | 50% (vs and alternatives to that rival) | 10% | 10% | 0% |
| New market | As "recommended more", written in that market's language | | | | |
| New product | 35% | 25% | 15% | 25% (the new product by name) | 0% |

With a small limit, cut educational first, then problem prompts. Never cut recommendation prompts to zero.

## Step 3: write them like a person

- A full question or request, 8 to 30 words, natural grammar, one need per prompt.
- Vary the form: some short and blunt, some with context, some as a follow-up ("we already use X, what else should we look at?").
- No brand name in unbranded prompts. No keyword strings ("best CRM software 2026 top").
- Use the buyer's vocabulary, not the brand's marketing terms. If buyers use a different word for the category than the brand does, track both.
- Competitor alternatives ("alternatives to <competitor>") are unbranded for the user's brand and very useful.
- Avoid near-duplicates. Two prompts that differ by one word spend budget and add little.
- Leave the year out unless buyers really include it.

Examples (form only):
- Recommendation with context: "I run a 15-person sales team and we've outgrown spreadsheets. Which CRM should I look at?"
- Alternatives: "What are good alternatives to <competitor> for a small agency?"
- Branded check: "Is <brand> worth the money, and what do users complain about?"

## Step 4: group into topics

- One topic per buyer need or product area, about 3 to 15 questions each. A small topic is fine if the need is real.
- Branded prompts in their own topic ("Brand: reviews and facts").
- One topic per market if tracking several countries.
- Name topics as the need ("CRM for small sales teams"), not as a keyword.

## Step 5: size it

- Check `get_license_summary` for `prompts_count` and `topics_count`.
- Daily answers = active prompts × assistants. A prompt needs about 30 answers before its rate is readable, which at three assistants daily is roughly 10 days.
- For agencies, credits used per run = prompts × assistants; check `get_execution_plan` (`promptCap`, `intervalDays`, `modelSet`).
- Fewer good prompts beat many weak ones. For a first setup on a small plan, 20 to 30 well-chosen prompts is a solid base.

## Step 6: review with the user

Use the overview and the length limit in `tracking-plan.md`, section 5. Ask the user to strike anything a real buyer would not ask.

## Maintaining the set

Every month or two: pause prompts where no tracked competitor and not the brand ever appears (the question is off-category), add prompts for new competitors or products, and widen into the sub-questions assistants fan out to (for example "pricing", "integrations", "for <segment>") when the main prompts are covered.
