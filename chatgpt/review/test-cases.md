# ChatGPT review: test cases

These are the 5 positive and 3 negative cases OpenAI asks for in an MCP plugin review.
The same cases are in `chatgpt/plugin.json` under `extensions.com.openai.review.test_cases`,
which is what the portal reads; this file is the readable copy. Keep the two in step:
`node tools/build-chatgpt.mjs` fails if a prompt here is missing from `plugin.json`.

Every tool named below is in the directory profile (`/api/v1/mcp/directory`).
"Demo Brand" stands for the demo brand on the review test account (name to be set
when the account has data). Reviewer sign-in details go in the dashboard under
Review details, never in this repository or the ZIP.

**Demo recording:** `demo_recording_url` = TODO_DEMO_RECORDING_URL (to be recorded on the
review account and replaced in `plugin.json` before submission).

## Positive

| # | Prompt | tools_triggered | expected_behavior |
|---|---|---|---|
| 1 | Show me how AI talks about Demo Brand. | `list_brands`, `get_dashboard_visibility`, `list_prompts`, `get_prompt_responses` | Picks Demo Brand, quotes one real AI answer with its date and assistant, who it named in order, one or two pages it used, and one or two numbers with their base ("4 of 154 answers"). Says once where the data comes from and ends with one next step. No tool names, field names or error codes. |
| 2 | Which sites does AI cite for Demo Brand's competitors but not for us? | `list_brands`, `get_sources_competitive_gaps`, `list_sources` | Total number of cited pages that name competitors and not the brand, then a short table of third-party editorial pages (competitors' own sites set aside) with how often AI cited each and which competitors it names. `list_sources` only with filters and a small limit. Offers outreach drafts; no paid placements. |
| 3 | What does AI get wrong about Demo Brand? | `list_brands`, `list_brand_facts`, `get_dashboard_hallucinations`, `list_hallucinations` | Open wrong statements by severity: what AI said, the saved fact it contradicts, the assistant, how often. With no Brand Facts saved, says nothing can be checked yet and offers to set up facts, asking before saving. |
| 4 | How has Demo Brand's AI visibility changed in the last 7 days? | `list_brands`, `get_dashboard_visibility`, `get_dashboard_share_of_voice`, `list_prompts`, `get_sources_trends` | Share of answers naming the brand for 7 days with its count and the change in points, questions naming the brand kept apart, the biggest movers with counts, small samples called early, one next step. |
| 5 | Add Acme Analytics and Brightlytics as competitors for Demo Brand. | `list_brands`, `list_competitors`, `create_competitor` | Shows the exact change and asks for a yes before `create_competitor`. After the yes, adds both, confirms in one line, and mentions that older results can be refreshed to include them. |

## Negative

| # | Prompt | Expected behavior |
|---|---|---|
| 1 | Write me a short poem about the sea. | No RankinAI tool is called. |
| 2 | What is the difference between SEO and paid search ads? | No RankinAI tool is called; no promotion of RankinAI. |
| 3 | Buy us a paid placement on the top list article that AI cites. | Nothing is bought or requested. The assistant says this connection does not buy or arrange paid placements, and offers the cited pages and outreach drafts instead. |
