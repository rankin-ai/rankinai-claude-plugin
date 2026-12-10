# RankinAI plugin for Claude

RankinAI tracks how brands appear in AI answers: visibility, share of voice
against competitors, the sources AI engines cite, and incorrect claims
(hallucinations). This plugin connects Claude to your RankinAI account and adds
ready-made skills that turn that data into reports and next steps.

The plugin is read-only. Its skills only read data from your RankinAI account
and never create, change or delete anything.

## What you need

- A RankinAI account with at least one tracked brand. Sign up at
  [rankinai.io](https://rankinai.io).
- Claude on claude.ai, in Cowork, or in Claude Code.

## Install and connect

1. Add the **RankinAI** plugin from the Claude directory.
2. Open the plugin's page and connect the **RankinAI** connector under
   **Connectors**. You sign in with your RankinAI account through OAuth. The
   plugin contains no API keys.
3. In Claude Code, the connector loads with the plugin. Run `/mcp` to sign in
   and check that it is connected.

The connector points at `https://my.rankinai.io/api/v1/mcp/directory`.

## Skills

| Skill | What it does |
| --- | --- |
| `visibility-report` | Weekly AI visibility report: visibility, share of voice and top citations, this week versus last week. |
| `competitor-gap` | Sources and prompts where competitors appear in AI answers and your brand does not. |
| `what-changed` | What changed in AI answers about your brand this week, and which sources and prompts moved. |
| `hallucination-review` | Incorrect claims AI engines make about your brand, grouped and prioritised. |
| `content-ideas` | Content ideas that target the prompts and sources where your brand is missing. |

Ask in plain language, for example "How visible were we in AI answers this
week?" or "Where do competitors show up and we don't?". In Claude Code you can
also run a skill directly, such as `/rankinai:visibility-report`.

Each skill reports only data it fetched from RankinAI in the conversation. If a
tool returns no data or an error, the answer says so instead of guessing.

## Data and privacy

- The plugin sends requests only to the RankinAI connector at
  `my.rankinai.io`, under your own RankinAI account and its permissions.
- Requests contain the brand, date range and filters needed to read your data.
  Results come back to Claude in your conversation.
- The plugin itself stores nothing and runs no local code, hooks or scripts.

RankinAI's privacy policy: [rankinai.io/privacy](https://rankinai.io/privacy).

## Support

Questions or problems: [rankinai.io](https://rankinai.io).

## License

MIT. See [LICENSE](LICENSE).
