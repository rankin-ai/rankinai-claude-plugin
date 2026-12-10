#!/usr/bin/env python3
"""Build a Rankin AI report (16:9 pages) from a JSON spec.

Usage:
    python3 build_report.py spec.json out_dir [--no-pdf]

Writes out_dir/report.html (self-contained) and, when a headless browser is
available, out_dir/report.pdf. Prints warnings for pages that overflow or break
the text budget. The spec format is described in references/report-spec.md.
"""
import base64, html, json, math, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
W, H = 960, 540
DEFAULT_BRAND = "#0A0AFF"
SERIES = ["var(--brand)", "#94A3B8", "#0F172A", "#F59E0B", "#10B981", "#EC4899"]
SLICES = ["var(--brand)", "#7C8CF8", "#B4BCFB", "#0F172A", "#94A3B8", "#F59E0B", "#10B981", "#CBD5E1"]
warnings = []


def esc(s):
    """Escape text and allow **bold**."""
    s = html.escape(str(s if s is not None else ""), quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


def b64(path):
    return base64.b64encode(pathlib.Path(path).read_bytes()).decode()


def mix(hex_color, t):
    """Mix a hex colour with white; t is the share of white (0..1)."""
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(round(c + (255 - c) * t) for c in (r, g, b))


def fonts_css():
    out = []
    for weight, name in ((400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold")):
        f = ASSETS / "fonts" / f"InstrumentSans-{name}.ttf"
        if f.exists():
            out.append("@font-face{font-family:'Instrument Sans';font-weight:%d;"
                       "src:url(data:font/ttf;base64,%s) format('truetype');}" % (weight, b64(f)))
    return "\n".join(out)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
@page{size:960px 540px;margin:0}
html,body{background:#E5E7EB}
body{font-family:'Instrument Sans','Inter',Arial,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:960px;height:540px;position:relative;overflow:hidden;background:var(--bg);padding:40px 60px 46px;margin:0 auto 18px;page-break-after:always;break-after:page;display:flex;flex-direction:column}
@media print{html,body{background:none}.page{margin:0}}
.eyebrow{font-size:11.5px;font-weight:600;letter-spacing:.9px;text-transform:uppercase;color:var(--brand)}
.title{font-size:27px;font-weight:700;line-height:1.16;letter-spacing:-.3px;margin-top:8px;color:var(--ink)}
.lede{font-size:14.5px;line-height:1.45;color:var(--body);margin-top:7px;max-width:820px}
.body{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:26px;gap:16px;margin-top:20px;min-height:0}
.footer{position:absolute;left:60px;right:60px;bottom:16px;height:18px;display:flex;align-items:center;justify-content:space-between;font-size:10.5px;color:var(--body)}
.footer .l{display:flex;align-items:center;gap:8px;min-width:0}
.footer img{height:13px;width:auto;border-radius:3px}
.footer .nm{font-weight:600;color:var(--ink);white-space:nowrap}
.footer .sc{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.footer .r{display:flex;gap:14px;white-space:nowrap}
.row{display:flex;gap:16px}
.cols{display:flex;gap:18px;min-height:0;align-items:center}
.col{display:flex;flex-direction:column;gap:16px;min-width:0}
.card{flex:1;background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 20px;min-width:0}
.card{display:flex;flex-direction:column}.card .act{margin-top:auto;padding-top:14px;font-size:13.5px;font-weight:600;color:var(--ink)}.card .act .al{font-weight:500;color:var(--body)}
.card.brand{background:var(--soft);border-color:var(--soft-line)}
.card.amber{background:#FFFBEB;border-color:#FDECC8}
.card.red{background:#FEF2F2;border-color:#FBD9D9}
.card.green{background:#ECFDF5;border-color:#C6F0DD}
.tag{font-size:10.5px;font-weight:600;letter-spacing:.8px;text-transform:uppercase;color:var(--body)}
.num{font-size:40px;font-weight:700;line-height:1.05;letter-spacing:-.8px;color:var(--brand);margin-top:3px;font-variant-numeric:tabular-nums}
.hero .num{font-size:60px}
.card.amber .num{color:#92400E}.card.red .num{color:#B42318}.card.green .num{color:#047857}.card.plain .num{color:var(--ink)}
.lab{font-size:14.5px;font-weight:600;line-height:1.3;margin-top:4px;color:var(--ink)}
.sub{font-size:13.5px;line-height:1.45;color:var(--body);margin-top:6px}
.ctitle{font-size:17px;font-weight:600;line-height:1.25;margin-top:6px}
.callout{background:var(--soft);border:1px solid var(--soft-line);border-radius:10px;padding:13px 18px;font-size:14.5px;line-height:1.45;color:var(--ink)}
.callout b.lead{color:var(--brand);font-weight:700}
.callout.amber{background:#FFFBEB;border-color:#FDECC8}.callout.amber b.lead{color:#92400E}
.note{font-size:11.5px;line-height:1.4;color:var(--body)}
table{width:100%;border-collapse:collapse;font-size:13.5px}table.tight{font-size:11.5px}
th{font-size:10px;font-weight:600;letter-spacing:.7px;text-transform:uppercase;color:var(--body);text-align:left;padding:5px 8px;border-bottom:1px solid var(--line)}
td{padding:10px 8px;border-bottom:1px solid var(--line-soft);vertical-align:middle;line-height:1.3}
table.tight td{padding:4px 8px}
td.r,th.r{text-align:right;font-variant-numeric:tabular-nums}
td .s{color:var(--body);font-weight:400}
td b{font-weight:600}
tr.hl td{background:var(--soft)}
tr.total td{background:var(--soft);font-weight:600;border-bottom:none}
.pill{display:inline-block;font-size:10px;font-weight:600;padding:1px 8px;border-radius:999px;white-space:nowrap}
.pill.blue{background:var(--soft);color:var(--brand)}.pill.green{background:#ECFDF5;color:#047857}
.pill.amber{background:#FFFBEB;color:#92400E}.pill.red{background:#FEF2F2;color:#B42318}.pill.grey{background:#F1F5F9;color:#475569}
.bars{display:flex;flex-direction:column;gap:12px}
.bar{display:flex;align-items:center;gap:12px;font-size:13.5px}
.bar .bl{width:190px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bar .bt{flex:1;height:18px;background:#EEF1F6;border-radius:9px;overflow:hidden}
.bar .bf{height:18px;border-radius:9px;background:#94A3B8}
.bar .bf.brand{background:var(--brand)}.bar .bf.amber{background:#F59E0B}.bar .bf.red{background:#DC2626}
.bar .bv{width:70px;text-align:right;font-variant-numeric:tabular-nums;color:var(--ink);font-weight:600}
.bar.me .bl{color:var(--brand)}
.legend{display:flex;flex-wrap:wrap;gap:4px 16px;font-size:12px;color:var(--body)}
.legend span{display:inline-flex;align-items:center;gap:5px}
.legend i{width:9px;height:9px;border-radius:2px;display:inline-block}
.donut{display:flex;align-items:center;gap:16px;flex:1;background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 16px}
.donut .dl{display:flex;flex-direction:column;gap:6px;font-size:13px;flex:1}
.donut .dl div{display:flex;align-items:center;gap:7px}
.donut .dl i{width:9px;height:9px;border-radius:2px;flex:none}
.donut .dl b{margin-left:auto;font-variant-numeric:tabular-nums}
.steps{display:grid;gap:14px}
.step{display:flex;gap:12px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.step .n{flex:none;width:24px;height:24px;border-radius:12px;background:var(--brand);color:#fff;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center}
.step .t{font-size:16px;font-weight:600;line-height:1.25}
.step .x{font-size:13.5px;line-height:1.45;color:var(--body);margin-top:4px}
.step .m{font-size:12px;color:var(--body);margin-top:4px}
.step .m b{color:var(--ink)}
.step .act{margin-top:8px;font-size:13.5px;font-weight:600;color:var(--ink)}.step .act .al{font-weight:500;color:var(--body)}
.chart{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 14px 8px}
.chart .cap{font-size:11.5px;color:var(--body);margin-top:2px}
.cover{background:radial-gradient(900px 520px at 100% 115%,var(--glow) 0%,#000014 62%) #000014;color:#F4F5FF;padding:52px 60px}
.cover .top{display:flex;justify-content:space-between;align-items:center}
.cover .logo{display:flex;align-items:center;gap:9px;font-size:23px;font-weight:600}
.cover .logo img{height:24px;border-radius:5px}
.cover .logo .ai{color:#A8B0FF}
.cover .client{font-size:23px;font-weight:700}
.cover .mid{flex:1;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:58px}
.cover .eyebrow{color:#A8B0FF}
.cover h1{font-size:46px;font-weight:700;letter-spacing:-1px;line-height:1.05;margin-top:8px}
.cover .s1{font-size:18px;color:#D5D9F5;margin-top:12px}
.cover .s2{font-size:13px;line-height:1.45;color:#B9BEDF;margin-top:12px;max-width:830px}
.cover .bot{position:absolute;left:60px;right:60px;bottom:28px;display:flex;justify-content:space-between;font-size:11.5px;color:#B9BEDF}
"""


def pill(text, tone):
    return f'<span class="pill {esc(tone)}">{esc(text)}</span>'


def cell(c):
    if isinstance(c, dict):
        out = ""
        if c.get("pill"):
            out += pill(c.get("text", ""), c["pill"])
        else:
            t = esc(c.get("text", ""))
            out += f"<b>{t}</b>" if c.get("bold") else t
        if c.get("sub"):
            out += f' <span class="s">{esc(c["sub"])}</span>'
        return out
    return esc(c)


def b_stats(b):
    out = ['<div class="row">']
    for it in b["items"]:
        tone = it.get("tone", "plain")
        cls = f"card {tone}" + (" hero" if b.get("hero") else "")
        out.append(f'<div class="{cls}" style="flex:{it.get("flex", 1)}">')
        if it.get("tag"):
            out.append(f'<div class="tag">{esc(it["tag"])}</div>')
        out.append(f'<div class="num">{esc(it["num"])}</div>')
        if it.get("label"):
            out.append(f'<div class="lab">{esc(it["label"])}</div>')
        if it.get("sub"):
            out.append(f'<div class="sub">{esc(it["sub"])}</div>')
        out.append("</div>")
    out.append("</div>")
    return "".join(out)


def b_cards(b):
    out = ['<div class="row">']
    for it in b["items"]:
        out.append(f'<div class="card {esc(it.get("tone", ""))}">')
        if it.get("tag"):
            out.append(f'<div class="tag">{esc(it["tag"])}</div>')
        if it.get("title"):
            out.append(f'<div class="ctitle">{esc(it["title"])}</div>')
        if it.get("text"):
            out.append(f'<div class="sub">{esc(it["text"])}</div>')
        if it.get("action"):
            out.append(f'<div class="act"><span class="al">Suggested action:</span> {esc(it["action"])}</div>')
        out.append("</div>")
    out.append("</div>")
    return "".join(out)


def b_bars(b):
    items = b["items"]
    mx = b.get("max") or max([float(i["value"]) for i in items] + [1e-9])
    out = ['<div class="bars">']
    for it in items:
        w = max(0.0, min(100.0, float(it["value"]) / mx * 100))
        tone = it.get("tone", "")
        me = " me" if tone == "brand" else ""
        out.append(f'<div class="bar{me}"><div class="bl">{esc(it["label"])}</div>'
                   f'<div class="bt"><div class="bf {esc(tone)}" style="width:{w:.1f}%"></div></div>'
                   f'<div class="bv">{esc(it.get("display", it["value"]))}</div></div>')
    out.append("</div>")
    return "".join(out)


def b_line(b):
    xs, series = b["x"], b["series"]
    hgt = int(b.get("height", 190))
    wid = int(b.get("width", 812))
    pl, pr, pt, pb = 34, 12, 8, 20
    vals = [v for s in series for v in s["values"] if v is not None]
    ymax = b.get("ymax") or (max(vals) if vals else 1) or 1
    ymax = float(ymax) * (1.0 if b.get("ymax") else 1.12)
    if ymax <= 0:
        ymax = 1
    n = max(len(xs), 2)
    X = lambda i: pl + (wid - pl - pr) * i / (n - 1)
    Y = lambda v: pt + (hgt - pt - pb) * (1 - float(v) / ymax)
    suf = b.get("suffix", "")
    svg = [f'<svg viewBox="0 0 {wid} {hgt}" width="100%" height="{hgt}" role="img">']
    for k in range(5):
        v = ymax * k / 4
        y = Y(v)
        lab = f"{v:.0f}" if ymax >= 8 else f"{v:.1f}"
        svg.append(f'<line x1="{pl}" x2="{wid - pr}" y1="{y:.1f}" y2="{y:.1f}" stroke="#EEF1F6"/>'
                   f'<text x="{pl - 6}" y="{y + 3.5:.1f}" font-size="11" fill="#5F6782" text-anchor="end">{lab}{esc(suf)}</text>')
    for i in sorted({0, (n - 1) // 2, n - 1}):
        if i < len(xs):
            anchor = "start" if i == 0 else ("end" if i == n - 1 else "middle")
            svg.append(f'<text x="{X(i):.1f}" y="{hgt - 5}" font-size="11" fill="#5F6782" text-anchor="{anchor}">{esc(xs[i])}</text>')
    for si, s in enumerate(series):
        color = s.get("color") or SERIES[si % len(SERIES)]
        pts, d = [], []
        for i, v in enumerate(s["values"]):
            if v is None:
                continue
            d.append(("M" if not pts else "L") + f"{X(i):.1f},{Y(v):.1f}")
            pts.append((X(i), Y(v)))
        if not d:
            continue
        dash = ' stroke-dasharray="4 3"' if s.get("dash") else ""
        sw = 2.4 if si == 0 else 1.6
        if s.get("points"):
            svg.extend(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{color}"/>' for x, y in pts)
        else:
            svg.append(f'<path d="{" ".join(d)}" fill="none" stroke="{color}" stroke-width="{sw}"{dash} stroke-linejoin="round" stroke-linecap="round"/>')
    svg.append("</svg>")
    leg = "".join(f'<span><i style="background:{s.get("color") or SERIES[i % len(SERIES)]}"></i>{esc(s["name"])}</span>'
                  for i, s in enumerate(series))
    cap = f'<div class="cap">{esc(b["caption"])}</div>' if b.get("caption") else ""
    return f'<div class="chart"><div class="legend">{leg}</div>{"".join(svg)}{cap}</div>'


def b_donuts(b):
    out = ['<div class="row">']
    for d in b["items"]:
        slices = [s for s in d["slices"] if float(s["value"]) > 0]
        total = sum(float(s["value"]) for s in slices) or 1
        r, cx, cy, sw = 42, 55, 55, 20
        circ = 2 * math.pi * r
        off = 0.0
        svg = [f'<svg width="110" height="110" viewBox="0 0 110 110" role="img">']
        leg = []
        for i, s in enumerate(slices):
            frac = float(s["value"]) / total
            color = SLICES[i % len(SLICES)]
            svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="{sw}" '
                       f'stroke-dasharray="{frac * circ:.2f} {circ:.2f}" stroke-dashoffset="{-off * circ:.2f}" '
                       f'transform="rotate(-90 {cx} {cy})"/>')
            off += frac
            pct = frac * 100
            shown = f"{pct:.0f}%" if pct >= 1 else "<1%"
            leg.append(f'<div><i style="background:{color}"></i>{esc(s["label"])}<b>{shown}</b></div>')
        svg.append("</svg>")
        out.append(f'<div class="donut"><div><div class="tag" style="margin-bottom:6px">{esc(d.get("title", ""))}</div>{"".join(svg)}</div>'
                   f'<div class="dl">{"".join(leg)}</div></div>')
    out.append("</div>")
    return "".join(out)


def b_table(b, page_no):
    cols, rows = b["columns"], b["rows"]
    limit = b.get("max_rows", 7)
    if len(rows) > limit + (1 if b.get("total_last") else 0):
        warnings.append(f"page {page_no}: table has {len(rows)} rows (budget {limit})")
    cls = "tight" if b.get("tight") or len(rows) > 9 else ""
    out = [f'<table class="{cls}"><thead><tr>']
    for c in cols:
        w = f' style="width:{c["width"]}"' if c.get("width") else ""
        r = ' class="r"' if c.get("align") == "right" else ""
        out.append(f"<th{r}{w}>{esc(c['name'])}</th>")
    out.append("</tr></thead><tbody>")
    hl = set(b.get("highlight", []))
    for i, row in enumerate(rows):
        rc = "total" if b.get("total_last") and i == len(rows) - 1 else ("hl" if i in hl else "")
        out.append(f'<tr class="{rc}">')
        for c, v in zip(cols, row):
            r = ' class="r"' if c.get("align") == "right" else ""
            out.append(f"<td{r}>{cell(v)}</td>")
        out.append("</tr>")
    out.append("</tbody></table>")
    return "".join(out)


def b_steps(b):
    n = int(b.get("cols", 1))
    out = [f'<div class="steps" style="grid-template-columns:repeat({n},1fr)">']
    for i, it in enumerate(b["items"], 1):
        meta = f'<div class="m">{esc(it["meta"])}</div>' if it.get("meta") else ""
        text = f'<div class="x">{esc(it["text"])}</div>' if it.get("text") else ""
        act = f'<div class="act"><span class="al">Suggested action:</span> {esc(it["action"])}</div>' if it.get("action") else ""
        out.append(f'<div class="step"><div class="n">{esc(it.get("num", i))}</div><div>'
                   f'<div class="t">{esc(it["title"])}</div>{text}{meta}{act}</div></div>')
    out.append("</div>")
    return "".join(out)


def b_callout(b):
    lead = f'<b class="lead">{esc(b["lead"])}</b> ' if b.get("lead") else ""
    return f'<div class="callout {esc(b.get("tone", ""))}">{lead}{esc(b["text"])}</div>'


def render_block(b, page_no):
    t = b["type"]
    if t == "stats": return b_stats(b)
    if t == "cards": return b_cards(b)
    if t == "bars": return b_bars(b)
    if t == "line": return b_line(b)
    if t == "donuts": return b_donuts(b)
    if t == "table": return b_table(b, page_no)
    if t == "steps": return b_steps(b)
    if t == "callout": return b_callout(b)
    if t == "note": return f'<div class="note">{esc(b["text"])}</div>'
    if t == "text": return f'<div class="lede" style="margin-top:0;max-width:none">{esc(b["text"])}</div>'
    if t == "spacer": return '<div style="flex:1"></div>'
    if t == "cols":
        widths = b.get("widths") or [1] * len(b["items"])
        inner = "".join(f'<div class="col" style="flex:{w}">{"".join(render_block(x, page_no) for x in col)}</div>'
                        for w, col in zip(widths, b["items"]))
        return f'<div class="cols">{inner}</div>'
    raise ValueError(f"unknown block type: {t}")


def words(o):
    if isinstance(o, str): return len(o.split())
    if isinstance(o, list): return sum(words(x) for x in o)
    if isinstance(o, dict): return sum(words(v) for k, v in o.items() if k not in ("type", "tone", "x", "values", "color"))
    return 0


def build(spec):
    meta, style = spec["meta"], spec.get("style", {})
    brand = style.get("color") or DEFAULT_BRAND
    own = style.get("rankin_default", not style.get("name"))
    if style.get("attribution", True) is False:
        own = False  # "Powered by Rankin AI" is off: no Rankin AI mark or name in the file
    name = style.get("name") or "Rankin AI"
    logo_src = None
    if style.get("logo") and pathlib.Path(style["logo"]).exists():
        ext = pathlib.Path(style["logo"]).suffix.lstrip(".").lower() or "png"
        logo_src = f"data:image/{'svg+xml' if ext == 'svg' else ext};base64,{b64(style['logo'])}"
    elif own and (ASSETS / "rankin-mark.png").exists():
        logo_src = f"data:image/png;base64,{b64(ASSETS / 'rankin-mark.png')}"
    logo_img = f'<img src="{logo_src}" alt="">' if logo_src else ""
    attribution = "" if own or not style.get("attribution", True) else "<span>Data: Rankin AI</span>"
    _h = brand.lstrip("#"); _d = (0, 0, 20)
    glow = "#%02x%02x%02x" % tuple(round(d + (int(_h[i:i + 2], 16) - d) * .4) for d, i in zip(_d, (0, 2, 4)))
    root = (f":root{{--brand:{brand};--soft:{mix(brand, .95)};--soft-line:{mix(brand, .87)};--glow:{glow};"
            "--ink:#121A29;--body:#5F6782;--line:#E2E8F0;--line-soft:#EEF2F7;--bg:#FCFDFE}")
    pages = []
    for no, p in enumerate(spec["pages"], 1):
        if p.get("type") == "cover":
            nm = esc(name)
            if own:
                nm = 'Rankin <span class="ai">AI</span>'
            pages.append(
                f'<section class="page cover"><div class="top"><div class="logo">{logo_img}<span>{nm}</span></div>'
                f'<div class="client">{esc(p.get("client", "") if p.get("client", "") != name else "")}</div></div>'
                f'<div class="mid"><div class="eyebrow">{esc(p.get("eyebrow", ""))}</div><h1>{esc(p["title"])}</h1>'
                + (f'<div class="s1">{esc(p["subtitle"])}</div>' if p.get("subtitle") else "")
                + (f'<div class="s2">{esc(p["scope"])}</div>' if p.get("scope") else "")
                + f'</div><div class="bot"><span>{esc(p.get("prepared", ""))}</span><span>{esc(style.get("website") or "rankinai.io")}</span></div></section>')
            continue
        wc = words(p)
        budget = p.get("word_budget", 90)
        if wc > budget:
            warnings.append(f"page {no}: about {wc} words (budget {budget}). Cut text or move detail to the appendix.")
        body = "".join(render_block(b, no) for b in p.get("blocks", []))
        lede = f'<div class="lede">{esc(p["lede"])}</div>' if p.get("lede") else ""
        foot_note = f" · {esc(style['footer_note'])}" if style.get("footer_note") else ""
        pages.append(
            f'<section class="page" data-no="{no}"><div class="eyebrow">{esc(p.get("label", ""))}</div>'
            f'<div class="title">{esc(p["title"])}</div>{lede}<div class="body">{body}</div>'
            f'<div class="footer"><div class="l">{logo_img}<span class="nm">{esc(name)}</span>'
            f'<span class="sc">{esc(p.get("scope", meta.get("scope", "")))}{foot_note}</span></div>'
            f'<div class="r">{attribution}<span>{no}</span></div></div></section>')
    title = esc(meta.get("title", "AI visibility report"))
    return (f'<!DOCTYPE html><html lang="{esc(meta.get("lang", "en"))}"><head><meta charset="utf-8"><title>{title}</title>'
            f'<meta name="viewport" content="width=960"><style>{fonts_css()}{root}{CSS}</style></head><body>{"".join(pages)}</body></html>')


def to_pdf(html_path, pdf_path):
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            pg = br.new_page(viewport={"width": W, "height": H})
            pg.goto(html_path.as_uri())
            pg.wait_for_timeout(300)
            over = pg.evaluate("""() => [...document.querySelectorAll('.page[data-no]')].map(p => {
                const b = p.querySelector('.body'), f = p.querySelector('.footer');
                const last = b.lastElementChild; if (!last) return null;
                const gap = f.getBoundingClientRect().top - last.getBoundingClientRect().bottom;
                return gap < 4 ? [p.dataset.no, Math.round(-gap)] : null }).filter(Boolean)""")
            for no, px in over:
                warnings.append(f"page {no}: content overflows the page by about {px}px. Remove a block or shorten text.")
            pg.pdf(path=str(pdf_path), width=f"{W}px", height=f"{H}px", print_background=True)
            br.close()
        return True
    except Exception as e:  # fall back to a Chrome binary
        for exe in ("google-chrome", "chromium", "chromium-browser"):
            if shutil.which(exe):
                r = subprocess.run([exe, "--headless", "--no-sandbox", "--disable-gpu", f"--print-to-pdf={pdf_path}",
                                    "--no-pdf-header-footer", html_path.as_uri()], capture_output=True)
                if r.returncode == 0 and pdf_path.exists():
                    return True
        print(f"PDF not made ({type(e).__name__}). Open report.html in a browser and print to PDF (page size is set).")
        return False


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text())
    out = pathlib.Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
    html_path = out / "report.html"
    html_path.write_text(build(spec), encoding="utf-8")
    print("wrote", html_path, f"({len(spec['pages'])} pages)")
    if "--no-pdf" not in sys.argv and to_pdf(html_path, out / "report.pdf"):
        print("wrote", out / "report.pdf")
    for w in warnings:
        print("WARN", w)


if __name__ == "__main__":
    main()
