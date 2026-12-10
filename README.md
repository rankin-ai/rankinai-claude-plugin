# RankinAI plugin for Claude and ChatGPT

RankinAI tracks how brands appear in AI answers. It puts the questions buyers ask to
ChatGPT, Gemini, Google AI Mode and other AI assistants on a schedule and keeps every
answer with the pages the assistant used. This plugin connects Claude (or ChatGPT) to
your RankinAI account and adds seven skills that turn that data into plain-language
answers, plans, content and reports.

## What you need

- A RankinAI account with at least one brand. The connection is available on every
  RankinAI plan. Sign up at [rankinai.io](https://rankinai.io).
- Claude (claude.ai, Claude Desktop, Cowork or Claude Code), or ChatGPT.

## Install and connect

**Claude.** Add the **RankinAI** plugin from the Claude directory. Claude connects the
RankinAI connector and asks you to sign in with your RankinAI account (OAuth). The
plugin contains no API keys. In Claude Code, run `/mcp` to sign in and check the
connection.

**Claude Code, from this repository:**

```
/plugin install rankinai --marketplace rankin-ai/rankinai-claude-plugin
```

**ChatGPT.** Add the **RankinAI** plugin from the ChatGPT plugin directory and sign in
with your RankinAI account (OAuth).

Both point at `https://my.rankinai.io/api/v1/mcp/directory`.

**Manual setup with an API key** (Claude Code, Cursor and other MCP clients, outside
the directories): see [rankinai.io/mcp](https://rankinai.io/mcp). API-key setups are
for manual installs only; the directory packages here use OAuth.

## Skills

| Skill | What it does |
| --- | --- |
| `rankin-ai-visibility` | The starting point: one real AI answer about your brand, the pages behind it, the numbers with their base, and one next step. Also audits, plans and weekly checks. |
| `rankin-setup` | Which questions, topics, competitors, countries, prompt variables and Brand Facts to track, applied in RankinAI on your yes. |
| `rankin-get-mentioned` | The pages AI cites for your category that name competitors and not you, ranked and checked, with outreach drafts for their editors. |
| `rankin-content` | Content ideas, briefs and drafts based on what AI cites, page optimization, site audits, and tracking whether pages get cited. |
| `rankin-reputation` | How AI describes your brand, wrong statements traced to their source pages, and a fix plan. |
| `rankin-reports` | Designed PDF and HTML reports of your AI visibility, in the report style saved in RankinAI or the RankinAI look. |
| `rankin-for-agencies` | Several client brands: pitch projects, weekly portfolio triage, credit allocation, and client documents. |

Ask in plain language, for example "Show me how AI talks about my brand" or "Which
pages does AI cite for my competitors but not for us?". In Claude Code you can also run
a skill directly, such as `/rankinai:rankin-ai-visibility`.

## What the skills do and don't do

- They use only the RankinAI tools of this connection and what you give them in the
  chat. They don't call other connectors or plugins and don't read the assistant's
  memory or past chats. To pick up a plan next time, the assistant prints a short
  "Visibility Brief" for you to copy and paste back.
- Every number comes from your RankinAI data in the conversation, with its count.
- The assistant asks before anything that uses credits (prompt runs, site audits,
  content generation, reports), changes what you track, or deletes data.
- They recommend only honest, earned mentions: no paid placements, link swaps or fake
  reviews.

## Data and privacy

- The plugin sends requests only to the RankinAI connector at `my.rankinai.io`, under
  your own RankinAI account and its permissions. Requests contain the brand, period and
  filters needed for the task, and any change you approve.
- The plugin has no hooks and stores nothing. One optional script,
  `skills/rankin-reports/scripts/build_report.py`, turns a report spec into HTML and PDF
  in a local folder when the assistant can run code. It makes no network requests;
  without code execution the skill writes a formatted document instead.

RankinAI's privacy policy: [rankinai.io/privacy](https://rankinai.io/privacy). Terms:
[rankinai.io/terms](https://rankinai.io/terms).

## Repository layout

| Path | What it is |
| --- | --- |
| `.claude-plugin/plugin.json`, `.mcp.json` | The Claude plugin manifest and the RankinAI connector |
| `skills/` | The seven skills; each folder is self-contained |
| `shared/references/` | The single source of the six references every skill carries (`rankin-core.md`, `rankin-rules.md`, `first-session.md`, `gap-tracing.md`, `how-ai-visibility-works.md`, `visibility-brief.md`) |
| `chatgpt/` | The ChatGPT manifest (`plugin.json`, `mcp.json`), its logo, and `review/test-cases.md` |
| `tools/` | Maintenance scripts (Node 18+, no dependencies); not part of what runs for users |

### Editing the shared references

Installed skills must be self-contained, so each skill keeps its own copy of the six
shared references. Edit them only in `shared/references/`, then:

```sh
node tools/sync-shared.mjs          # copy shared/references into every skill
node tools/sync-shared.mjs --check  # fails if any copy differs (run before committing)
```

### Building the ChatGPT package

```sh
node tools/build-chatgpt.mjs
```

It checks the shared copies and OpenAI's listing limits (name and subtitle up to 30
characters, up to 3 starter prompts, https URLs, 5 positive and 3 negative test cases,
OAuth with dynamic client registration), then writes `dist/chatgpt/rankinai/` and a ZIP
with the same seven skills. `dist/` is not committed.

### Checks

```sh
claude plugin validate .
node tools/sync-shared.mjs --check
node tools/build-chatgpt.mjs
```

## TODO before submission

- Final plugin name: `rankinai` (current) or `rankin-ai`. Owner decision; the Claude
  directory keeps the name for good.
- `chatgpt/plugin.json`: replace `TODO_DEMO_RECORDING_URL` with the demo video, and
  confirm `supportURL` (`https://rankinai.io/mcp`) is live.
- Set the demo brand name in `chatgpt/review/test-cases.md` and `plugin.json` once the
  review account has data.

## Support

Questions or problems: [rankinai.io/mcp](https://rankinai.io/mcp).

## License

MIT. See [LICENSE](LICENSE).
