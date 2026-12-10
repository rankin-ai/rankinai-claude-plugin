# Researching how buyers really ask

Good questions use the buyer's words, not the brand's. Research before writing them, keep it proportionate (a few minutes, not an audit), and say in one line what you looked at.

## 1. Always available

| Where | What to take |
|---|---|
| The brand's own site (home, product or service pages, pricing, about) | What it sells, to whom, in which markets; the words it uses for the category. If you cannot open the site, use the brand description in Rankin AI and say so |
| Rankin AI | The questions tracked today and their results (`list_prompts`); the rivals and other names AI brings up in one or two answers (`get_prompt_responses`, `limit: 1`); the countries in the brand settings. `generate_topics` and `generate_prompts_for_topics` save nothing and can give seed ideas, but they are slow and generic; use them only when stuck, and rewrite their output |
| Two or three competitors' sites | How they describe the category and who they say it is for |
| Where buyers talk (web search) | Reddit and forum threads, review-site categories, "X vs Y" and "alternatives to X" pages for the category in that country. Note the exact phrasing of real questions |
| The user | The question they hear most from prospects (optional, in the briefing) |

## 2. Keyword and search data, when the user shares it

Use only data the user gives you in this conversation: a paste or an uploaded export (a CSV of search queries for their site, or keyword research for their category). Do not look for other connected tools and do not suggest connecting any.

If the user has not offered any, you may say once, after the goal lines are settled, that an export of search queries or keyword research they already have would help choose topics and wording, and that the plan works without it. Do not push.

| What they share | Read | Use it for |
|---|---|---|
| Their site's search queries (last three months, with impressions) | Split into queries with and without the brand's name | The words buyers already use to find the brand; topics where it already has demand; question-form queries |
| Keyword research for three to five seed terms in the country | Question queries, "best", "vs", "alternative" and "for <segment>" terms, with search volume | Which topics have demand; real phrasing; which rivals people compare |
| The same for one or two rivals | Their top keywords that do not contain their own name | Topics where rivals are found and the brand may not be |

## 3. Turning keywords into questions

A keyword is not a question. People type two to four words into Google; they ask an assistant a full question with their situation. Use keyword data to choose topics, vocabulary and priorities, then write the question a person would ask.

| Keyword data | Question to track |
|---|---|
| "crm for small business" (high volume) | "I run a 12-person agency and we track clients in spreadsheets. Which CRM should we move to?" |
| "hubspot alternatives" | "What are good alternatives to HubSpot for a small team on a tight budget?" |
| "is pipedrive worth it" | Keep the wording: questions people already type in full are close to how they ask AI |

- Use search volume to rank topics, not single questions.
- Never paste a keyword string in as a question.
- Tell the user once: what people search and what they ask AI overlap but are not the same, so the plan uses search data as a guide.
- Search data does not cover questions nobody types into Google but many ask an assistant (long, situational ones). Add those from the community research and the sales question.

## 4. Say what you used

One line in the plan, with real counts from what you actually looked at. Pages seen only as search results are "search results", not "read":

> Based on your site, the sites of <rival 1> and <rival 2>, <n> forum and review threads, the questions Rankin AI already tracks, and <n> search queries you shared.

If something could not be opened, leave it out of the line rather than listing a failure.
