# Communities, video, review platforms and LinkedIn

These channels matter when, and only when, Rankin AI shows assistants citing them for this brand's prompts. Check first: `get_sources_classification_share` (`date_range: last_month`) for the `forum` and `social` site types and the `discussion` and `profile` page types, and a filtered `list_sources` with `domains` set to the platform (for example `["reddit.com"]`, `["youtube.com"]`, `["g2.com"]`), `limit: 5`.

If a channel is absent from the brand's cited sources, say so and leave it out, even though industry studies rank it highly on average (evidence C2, C3). If present, show the count and the top pages, then use the playbook.

## Reddit and forums

Why it matters: assistants cite discussion threads for "what do real users think" questions, and Reddit is among the most cited domains across assistants (C2). The share varies a lot by assistant and has dropped suddenly before (C3, C4), so treat it as one channel among several.

1. Pull the cited threads: `list_sources` with `domains: ["reddit.com"]` or `url_type: ["discussion"]`, `limit: 5`.
2. Read what the assistants took from them: `list_source_url_chats` for the top thread (`limit: 5`).
3. For each thread note: the question asked, which brands are recommended and why, objections raised about the user's brand, whether the thread is still open.
4. Plan honest participation:
   - Real, named team accounts that disclose who they work for. Never anonymous promotion, never paid upvotes or seeded accounts. It violates platform rules and, if found, becomes the thing assistants repeat.
   - Answer the question first, mention the product only where it truly fits, be specific about limits.
   - Correct wrong facts about the brand with a source.
   - Follow each community's self-promotion rules.
5. Encourage real customers to share their experience where they already are; do not script them.
6. Feed recurring questions back to owned content: each repeated question deserves a clear answer on the brand's site.

Output: a table of threads (URL, cited count, question, brands named, our status, suggested action) and two or three draft replies for the user to adapt and post themselves.

## YouTube and video

Why it matters: in a 75,000-brand study, YouTube mentions had the strongest correlation with AI visibility of any factor tested, about 0.737 (C1). It is a correlation, and larger brands have more of everything, so pitch video as worth testing where Rankin AI shows video cited, not as a proven cause.

1. Pull cited videos: `list_sources` with `domains: ["youtube.com"]`, `limit: 5`. Note titles, channels and the prompts they feed.
2. Two routes:
   - **Creator coverage:** the channels already cited for the category are the outreach list. Offer access for an honest review or inclusion in their next comparison. Sponsorships must be disclosed by the creator.
   - **Own videos:** make the videos the cited ones suggest are wanted: comparisons, "how to choose", walkthroughs for a specific use case. Say the brand and product names clearly in the title, description and speech, since transcripts and descriptions are what get read. Add chapters and a factual description with links.
3. Log each video with the prompts it targets.

## Review platforms

Why it matters: for "is X good" and comparison questions, assistants cite review platforms (for example G2 appears for Perplexity in B2B, C2). An empty or stale profile leaves the answer to competitors.

1. Find which platforms are cited for this category: filtered `list_sources` by the platforms relevant to the industry (software: G2, Capterra, TrustRadius; consumer and local: Trustpilot, Google, Tripadvisor, industry directories), and check `get_source_domain` for the top one.
2. For each cited platform: is the brand listed, in the right category, with complete and current details (matching Brand Facts), recent reviews, and responses to negative ones?
3. Build a steady, honest review flow: ask real customers at natural moments (after a success, a renewal), make it easy, ask everyone and not only happy ones.
4. Rule R1 applies: no fake reviews, no buying reviews, no reviews by staff or relatives without disclosure, no suppressing negative ones. Rewards for reviews must never depend on the review being positive and need to follow each platform's rules.
5. Respond to negative reviews with facts and fixes. The response becomes part of the page an assistant may read.

Output: a platform table (platform, cited count, listed?, category correct?, reviews and recency, action).

## LinkedIn and expert content

Why it matters: LinkedIn has become a frequently cited domain for business questions (C5).

If Rankin AI shows linkedin.com cited for the brand's prompts: publish substantive posts and articles from named experts at the company that answer the buyer questions in the prompts, with concrete numbers and examples. Keep the company page facts current. Expert, attributable content is the point; reposting marketing copy is not.

## For all four

Add every action to the brief's action log with the prompts it targets and a check date, and measure with `get_source_url` or `get_source_domain` plus `get_prompt` for those prompts.
