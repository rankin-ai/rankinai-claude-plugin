# Get a quote: placing the brand through Rankin AI

Get a quote is Rankin AI's service for the pages in Sources. It replaces cold outreach with a real offer.

## What the user should know before sending

Say these four things, in plain words, before the first request:
- Rankin AI asks for the brand to be named in the article text, with a dofollow link to the user's page. Some publishers will only offer a sponsored or nofollow link; the user still gets the mention, and Rankin AI tells them which one they can get.
- Requesting a quote is free and commits them to nothing.
- If they accept an offer, they pay the price, then Rankin AI arranges the placement. If it does not go through, they are refunded.
- Sourcing a price usually takes 5 to 7 business days.

Their allowance: `get_quote_context` gives the requests their plan includes per month (`cap`), `used` and `remaining`. State those three numbers. Do not describe other plans' allowances unless asked directly.

## Flow

1. **Context.** `get_quote_context` returns `cap`, `used`, `remaining` (requests this month), `brand_domain`, `default_link_target`, `user_email` and `is_pitch`. If `is_pitch` is true, stop: quotes are not available for pitch projects; use outreach. If `remaining` is 0, say they have used this month's requests (`cap` per month) and switch to outreach until next month.
2. **Pick pages.** From the ranked target list, take pages with `quote.eligible: true`. To see every cited page on a chosen domain with its quote status, `list_quote_sources` (`domain`). Skip pages whose `quote.state` shows a request already made.
3. **Choose the link target.** The page on the brand's own site that best matches the cited page's topic: a product or category page for a "best X" list, a comparison page for an "alternatives" list. Fall back to `default_link_target`. A relevant landing page serves both the reader and the assistant better than the homepage.
4. **Write the note.** Up to 2,000 characters, for the Rankin team and the publisher: where on the page the brand fits (which list or section), a one-line factual description of the brand, and anything the brief requires (correct name spelling, claims to avoid).
5. **Confirm with the user.** Show exactly: the pages (URL and title), the link target, the note, the email that will receive prices, how many requests this uses and how many remain this month. State that a request is free and commits them to nothing, that it cannot be withdrawn once sent, and that prices usually arrive in 5 to 7 business days.
6. **Send.** `create_quote_request` with `urls` (1 to 25 pages, all on one domain per request), `link_target`, `note`, `results_email`. Several domains mean several requests.
7. **Record.** Report the reference and the remaining requests. Add each page to the action log in the brief: date, page, prompts it feeds, baseline mention rate on those prompts, check date.

## When prices arrive

The user receives prices by email, with the link type each publisher offers (dofollow, or sponsored or nofollow). Help them decide with data, without telling them what to spend:

- Link type: the mention in the text is what assistants read, so a nofollow or sponsored link still serves AI visibility; dofollow adds classic SEO value.

- Citations and prompts fed (from the target table) per page, so they can compare price against how much of the answer space the page covers.
- Whether the competitor to beat is on the page.
- Which pages feed the same prompt, so they can group placements where they reinforce each other.
- What the mention should say: accurate, specific, in the page's own format (a list entry with what it is, who it is for, a concrete strength).

After a placement goes live: confirm the page names the brand, then follow the measurement table in SKILL.md.

## Do not

- Do not request quotes for competitor-owned pages, marketplaces, forums or reference sites; they are other lanes.
- Do not add an ignore rule for a domain with live quote requests without checking `get_quote_live_matches` first.
- Do not promise a result. For timing, give only the usual 5 to 7 business days for a price; do not promise when a placement goes live.
- Log the request date in the brief and check back with the user after 7 business days if they have not mentioned the prices.
