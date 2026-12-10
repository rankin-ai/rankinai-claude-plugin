# The Visibility Brief: shared memory for all Rankin skills

The brief is one short document per brand. It holds what Rankin AI cannot know by itself (the goal, the buyer, what the team can do) plus the baseline and the action log. Every Rankin skill reads it first and updates it last, so advice stays consistent across skills, sessions and teammates.

## Where it lives

Use the most durable place the current assistant offers, in this order:
1. A file named `rankin-brief-<brand>.md` in the user's working folder or project, if you can read and write files.
2. The assistant's project knowledge or memory, if it has one.
3. Otherwise, print the brief in a code block at the end of the session and ask the user to keep it and paste it back next time.

At session start, look for it in the same order. If none exists, do not block: rebuild a minimal brief from `get_brand`, `list_topics` and the three most important questions (goal, buyer, capacity), and mark it "draft".

## Rules

- Keep it under about 80 lines. It is a working sheet, not a report.
- Every number carries its count, window and pull date.
- Never delete action log rows. Close them with a result.
- When the goal or capacity changes, update the brief and say that the plan should be re-run.

## Template

```markdown
# Rankin AI Visibility Brief: <brand>
Status: draft | confirmed · Updated: <date> · Rankin brand id: <id> · Plan: <plan>

## 1. Goal
- Primary goal: <one of: win category recommendations | defend branded reputation | fix wrong facts | enter a new market | launch a product | client reporting>
- Success looks like: <metric + target + date, e.g. "unbranded mention rate from 12% to 25% by 31 March">
- Why now: <one line>

## 2. Buyer and market
- Who asks AI about this: <role, company type>
- The questions they ask: <3 to 5 real buyer questions>
- Markets and languages: <list>
- Priority products or topics: <list>

## 3. Competitors and position
- Tracked competitors: <list> · The one to beat: <name>
- What we want AI to say about us: <3 attributes or claims>
- What we must never be described as: <optional>

## 4. Capacity (decides what the plan can ask for)
- Placements / link-building budget per month: <amount or "none">
- Content: <who writes, how many pieces per month>
- Site changes: <who, how fast>
- Community, video, reviews: <what is realistic>
- Constraints: <regulated claims, brand safety, no-go sites>

## 5. Baseline (from Rankin AI)
| Metric | Value | Count | Window | Pulled |
|---|---|---|---|---|
| Mention rate, unbranded | | | | |
| Mention rate, branded | | | | |
| Share of voice | | | | |
| Citation rate | | | | |
| Source gaps (pages citing competitors, not us) | | | | |
| Hallucinations open (high + critical) | | | | |

## 6. Gaps found
| Gap ID | Evidence | Severity |
|---|---|---|

## 7. Plan (max 3 priorities per 30 days)
| # | Priority | Gap | Owner skill | Metric | Check date |
|---|---|---|---|---|---|

## 8. Action log
| Date | Action | Gap | Target (prompt / URL) | Expected change | Check date | Result |
|---|---|---|---|---|---|---|

## 9. Open questions
- 
```
