# Strategy: from goal and gaps to a plan that fits

A strategy here is a short, ordered list of bets, each tied to a gap the data shows, a reason it should work, an action in Rankin AI and a date to check it. Three priorities per 30 days is the ceiling: small teams finish three things, not ten.

## Inputs

- The Visibility Brief: goal, buyer, capacity, constraints.
- The diagnosis: stage and gap scorecard.
- The plan limits from `get_license_summary` and, for placements, `get_quote_context` (`remaining` requests; `is_pitch`).

If the brief is missing, run Kickoff first. A plan without the goal and capacity is a generic checklist, and the user can get that anywhere.

## How to choose the priorities

1. **Priority 1 is link building for AI search** unless a rulebook exception applies (section 7 of `rankin-rules.md`). Size it to capacity: with budget, quotes for the top eligible pages this week; without, outreach for the same pages plus quote requests to learn prices.
2. **Priority 2 follows the goal.**

| Goal | Usual priority 2 | Usual priority 3 |
|---|---|---|
| Win category recommendations | Owned comparison and "best for" pages for the weakest unbranded prompts (G2, G4) | Widen tracking to the buyer's real questions (G1) |
| Defend reputation | Trace negative claims to source pages and fix them (G5) | Review platforms the assistants cite for this category |
| Fix wrong facts | Brand Facts + hallucination triage (G6); this becomes priority 1 if severity is high or critical | Correct the source pages; refresh own pages that state the fact |
| New market | Add the country and localized prompts (G1), then target that market's cited pages | Localized owned pages |
| Launch | Topic, prompts and facts for the product | Pre-launch placements on category pages; launch-day owned page |
| Reporting | Baseline and a monthly pulse | Whatever the gaps say |

3. **Stage adjusts the mix.**
   - Not on the map: two of three priorities are earned. Owned content alone rarely moves category answers at this stage, because assistants are not yet reading the brand's pages for these questions.
   - Contender: earned first, then the page types AI cites most for this brand (from `get_sources_breakdown`), then narrative.
   - Leader: protect. Refresh the cited pages you are on, widen prompts to new questions, fix narrative and accuracy.
   - Trust problem: accuracy or narrative first, earned second.
4. **Capacity cuts the list.** Drop anything the team cannot execute in 30 days and say what was dropped and why. A smaller plan that ships beats a complete one that does not.
5. **Choose channels from this brand's citation mix**, not from industry averages. If forums are 0% of this brand's cited sources, Reddit is not in the plan, whatever the studies say about Reddit in general (evidence C3).

## The plan format

```markdown
# AI visibility plan: <brand>
Goal: <goal and success metric from the brief>
Stage: <stage>. Baseline: <unbranded mention rate with count and window>.

## The idea in three sentences
<How AI builds answers in this category, what that means for this brand, and the bet the plan makes.>

## Next 30 days
### 1. <Priority name> (<gap ID>)
- What Rankin AI shows: <evidence with count, window, feature>
- Why this matters: <mechanism in plain words + one study with caveat>
- Do this: <2 to 4 concrete steps, each a Rankin AI action where one exists; owner; effort; cost>
- How we'll know: <metric, where to see it in Rankin AI, check date>

### 2. ...
### 3. ...

## Days 31 to 60 and 61 to 90
<One line per priority: what continues, what starts, what depends on results.>

## Not doing now, and why
<Short list. This builds trust.>

## What this plan uses in Rankin AI
<Features in play, and any useful feature not yet used.>
```

## Rules for the plan

- Every priority names the prompts or pages it targets. "Improve content" is not a priority; "get named on these 3 cited pages for '<the buyer question>'" is.
- Set expectations honestly: Rankin AI's guidance is that citation changes typically take around 30 to 60 days, and nothing is guaranteed. Put check dates at 30 days for leading signs (the brand now appears on the page; the page is still cited) and 60 days for mention rate.
- Give each priority a leading indicator and an outcome. For a placement: leading = the page names the brand and is still cited (`get_source_url`); outcome = mention rate on the prompts that page feeds (`get_prompt`).
- Add every action to the action log in the brief with its check date.
- End by offering to start priority 1 now.
