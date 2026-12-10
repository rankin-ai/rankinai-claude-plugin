# Site Audit: can assistants read and trust the site?

Rankin AI's Site Audit checks a page or a crawl of the site for E-E-A-T (experience, expertise, authoritativeness, trust), content quality and technical health, and returns recommendations, issues and strengths.

## When to run it
- Before investing in content, to make sure pages can be fetched and read.
- When a page that should be cited is not.
- After fixes, to confirm.
- Monthly on the key pages, if the plan allows.

## Flow

1. **Choose pages.** `list_analysis_pages` for saved URLs; add with `create_analysis_page` (must be on the brand's domain). Audit the pages that matter for the plan: the homepage, pricing, the main product or category pages, and the pages used as link targets for placements. Check `get_feature_limit` for `audit_execution_count` and `pages_per_audit`.
2. **Start.** `start_site_audit` with `url`; `max_pages: 1` audits that page only, higher values crawl from it (`crawl_depth` 1 to 5). It spends 1 site audit credit whatever the page count, and a brand can run one audit at a time. Ask first.
3. **Wait.** Poll `get_site_audit_status` about every 30 seconds until completed or failed. Tell the user it takes minutes.
4. **Read.** `get_site_audit` for pages, scores, recommendations, issues and strengths. It can be large; work from the recommendations and issues lists. `get_dashboard_eeat` gives the headline scores and the change since the previous audit.
5. **Prioritize.** Do not hand over the raw list. Group and order:
   - **Blocks reading** (fix first): pages that error, cannot be indexed or crawled, content that only appears through scripts, broken canonical or redirect chains.
   - **Weakens trust:** no author or company information, missing contact or policy pages, thin or outdated pages, claims without sources.
   - **Weakens content:** missing direct answers, no concrete data, poor structure (use `page-checklist.md`).
   - **Polish:** everything else.
   For each of the top five, give: what is wrong, where, how to fix it, who does it (writer or developer), and why it matters for AI answers in one line.
6. **Track.** As fixes ship, `resolve_site_audit_item` (`type: recommendation` or `issue`). Re-audit the same pages after the fixes and report the score change with `get_dashboard_eeat`.
7. **Report.** Offer a PDF: `create_report` with `reportType: site_audit`, `referenceType: site_audit`, `referenceId` the audit id (spends one report; ask).

## Keep it in proportion

A site audit removes obstacles; it does not by itself make assistants recommend the brand. Present it that way: first make sure the pages can be read and trusted, then earn the mentions (link building for AI search) and publish the pages worth citing. Do not claim that any single technical element, such as structured data, raises AI citations; describe fixes by what they unblock.
