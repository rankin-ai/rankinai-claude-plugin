# The Visibility Brief: what carries over between conversations

The brief is one short document per brand. It holds what Rankin AI cannot know by itself (the goal, the buyer, what the team can do) plus the baseline and the action log. When the user brings it into a conversation, every Rankin skill reads it first, so advice stays consistent across skills, conversations and teammates.

## Where it lives: with the user

The user keeps the brief. You never save it anywhere yourself.

- **At the start:** if the user pasted or uploaded a brief in this conversation, read it before pulling data. Do not look for one in the assistant's memory, project knowledge, earlier conversations or files, and do not ask the assistant to remember it.
- **No brief:** do not block. Work from `get_brand`, `list_topics` and the user's answers, and build a draft as you go.
- **At the end:** when a plan, a baseline or the action log was made or changed in this conversation, print the whole brief once in a code block, and say in one line: "Here is your brief. Copy it and paste it at the start of our next conversation, so I can pick up where we left off."

"Update the brief" in any Rankin skill means updating this in-conversation version, which you print at the end. Offer it; if the user does not want it, carry on without it and do not bring it up again.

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
- Outreach and digital PR: <who can contact editors and publishers, hours per month, or "none">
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
