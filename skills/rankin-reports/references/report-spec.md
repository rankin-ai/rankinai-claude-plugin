# Report spec for `scripts/build_report.py`

```
python3 scripts/build_report.py spec.json out_dir [--no-pdf]
```
Writes `out_dir/report.html` (one file, fonts embedded, 16:9 pages) and `out_dir/report.pdf`. Needs Python 3; the PDF needs Playwright or a Chrome binary. Prints `WARN` for word budget, long tables and overflow.

## Top level

```json
{
  "meta":  {"brand": "Acme", "title": "Acme in AI answers", "lang": "en",
            "scope": "1,240 answers | 18 questions | ChatGPT and Gemini | 1–30 Nov 2026"},
  "style": {"name": "Agency name", "website": "agency.com", "color": "#2929ff",
            "logo": "/path/logo.png", "footer_note": "", "attribution": true},
  "pages": [ ... ]
}
```
- `meta.scope` is the footer line on every page; a page can override it with its own `scope`.
- `style` comes from the report style saved in Rankin AI (`get_white_label_settings`), or from branding the user gave in the chat. Leave `logo` out and set `"rankin_default": true` to use the bundled Rankin AI mark. `attribution: true` adds "Data: Rankin AI"; with `false`, do not name Rankin AI anywhere in the text either.

## Pages

Cover: `{"type":"cover","eyebrow":"","title":"","subtitle":"","scope":"","prepared":"","client":""}` (`client` only when the report is for someone other than the sender).

Content page: `{"label":"Eyebrow | Sub","title":"Finding as a sentence","lede":"optional one line","scope":"optional","word_budget":90,"blocks":[...]}`

## Blocks

| type | Fields |
|---|---|
| `stats` | `items[]`: `tag`, `num`, `label`, `sub`, `tone` (brand, amber, red, green, plain); `hero: true` for one big number |
| `cards` | `items[]`: `tag`, `title`, `text`, `tone`, `action` (a short next step shown as plain bold text, "Suggested action: Add brand facts"; no arrow, no link colour) |
| `bars` | `items[]`: `label`, `value`, `display`, `tone`; optional `max` |
| `line` | `x[]`, `series[]` (`name`, `values[]`, `color`, `dash`), `suffix`, `ymax`, `caption`, `width`, `height`. Full-width default is 812 by 190. Inside `cols`, set `width` to the column width in px (content width is 840, split by `widths`, minus about 30) or the chart shrinks and its labels become unreadable |
| `donuts` | `items[]`: `title`, `slices[]` (`label`, `value`) |
| `table` | `columns[]` (`name`, `align`, `width`), `rows[]` (cells are strings or `{text, sub, pill, bold}`), `highlight[]` (row indexes), `total_last`, `tight`, `max_rows` |
| `steps` | `items[]`: `num`, `title`, `text`, `meta`, `action` (same as on cards); `cols` |
| `callout` | `lead`, `text`, `tone` |
| `note` | `text` (small caption) |
| `text` | `text` |
| `cols` | `widths[]`, `items[]` (each a list of blocks) |

`**bold**` works inside text fields. Pills: `blue`, `grey`, `amber`, `red`, `green`.

## Look

Instrument Sans, near-white pages, dark cover with a glow in the brand colour, blue eyebrow labels, finding-style titles, number cards, one tinted callout per page, footer with logo, scope and page number. The brand colour drives accents; amber and red are reserved for "watch" and "problem".

## Before sending

Render and look at every page. Fix overflow warnings by removing a block or shortening text, never by shrinking type. Check that each title is a finding, each number has its count, and nothing is claimed that was not checked.
