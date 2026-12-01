#!/usr/bin/env python3
"""Render the SKILL.md banner SVGs (web/hero-dark-*.svg, web/hero-light-*.svg). Numbers come from site/data.json.

HorizonLoop product look: space black (light: ink on #f4f2fb), CRISP's blue accent light, Geist and Geist Mono.
The fonts are subset to the glyphs used and embedded, so the banner renders the same wherever the SVG is shown.
Needs fontTools with brotli: pip install fonttools brotli
"""
import base64, glob, hashlib, io, json, os, re

from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WEB = os.path.join(ROOT, "web")
d = json.load(open(os.path.join(HERE, "data.json")))
s = d["lanes"][0]["crisp"]                      # Sonnet lane, shipped prompt
ste = d["ste"]; tb = sum(r["baseTok"] for r in ste); ts = sum(r["steTok"] for r in ste); tc = sum(r["crispTok"] for r in ste)

W, H = 1200, 420
FACES = {  # key: (family, weight, file in web/fonts)
    "sans": ("Geist", 400, "Geist-Regular.woff2"),
    "sans5": ("Geist", 500, "Geist-Medium.woff2"),
    "mono": ("Geist Mono", 400, "GeistMono-Regular.woff2"),
    "mono5": ("Geist Mono", 500, "GeistMono-Medium.woff2"),
}
FAMILY = {"Geist": "Geist, ui-sans-serif, system-ui, sans-serif", "Geist Mono": "'Geist Mono', ui-monospace, Menlo, monospace"}

logo = open(os.path.join(WEB, "logo.svg")).read()
BUBBLE, LINES = re.findall(r' d="([^"]+)"', logo)


def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def embed(used):
    """@font-face rules with each face subset to the characters it draws."""
    css = ""
    for key, chars in sorted(used.items()):
        family, weight, file = FACES[key]
        font = TTFont(os.path.join(WEB, "fonts", file), recalcTimestamp=False)
        opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["kern"]; opts.name_IDs = []; opts.notdef_outline = True; opts.drop_tables += ["meta"]
        sub = subset.Subsetter(opts); sub.populate(text="".join(sorted(chars))); sub.subset(font)
        buf = io.BytesIO(); font.flavor = "woff2"; font.save(buf, reorderTables=False)
        css += (f"@font-face{{font-family:'{family}';font-weight:{weight};"
                f"src:url(data:font/woff2;base64,{base64.b64encode(buf.getvalue()).decode()}) format('woff2')}}")
    return css


def render(theme):
    dark = theme == "dark"
    used = {}

    def text(x, y, t, face, size, fill, extra=""):
        used.setdefault(face, set()).update(t)
        family, weight, _ = FACES[face]
        return f'<text x="{x}" y="{y}" font-family="{FAMILY[family]}" font-size="{size}" font-weight="{weight}" fill="{fill}"{extra}>{esc(t)}</text>'

    def mono(x, y, prompt, t, pfill, fill):
        used.setdefault("mono", set()).update(prompt + " " + t)
        return f'<text x="{x}" y="{y}" font-family="{FAMILY["Geist Mono"]}" font-size="12" fill="{fill}"><tspan fill="{pfill}">{esc(prompt)}</tspan> {esc(t)}</text>'

    if dark:
        bg, panel, line, line_op = "#05040b", "#0b0918", "#ffffff", ".14"
        fg, muted, subtle, prompt = "#f2f0fa", "#a29ebb", "#6d6888", "#7cc0ff"
        glow = [("0", "#0a7cf6"), (".55", "#7cc0ff"), ("1", "#ffffff")]
        bubble = "#f2f0fa"
    else:
        bg, panel, line, line_op = "#f4f2fb", "#ffffff", "#07051a", ".12"
        fg, muted, subtle, prompt = "#07051a", "#4f4a6b", "#7a7594", "#0a7cf6"
        glow = [("0", "#062a5e"), ("1", "#0a7cf6")]
        bubble = "#07051a"
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in glow)

    stats = [(f"−{s['tokPct']:.0f}%", "tokens vs baseline", "url(#glow)"),
             (f"{s['wins']}/30", "blind pairings won", fg),
             (f"{s['factsKept']:.0f}%", "required facts kept", fg),
             (f"−{100*(1-tc/ts):.0f}%", "tokens vs ASD-STE100", fg)]
    stat_svg = ""
    for i, (v, label, col) in enumerate(stats):
        x = 64 + i * 150
        stat_svg += text(x, 336, v, "sans5", 32, col, ' letter-spacing="-1.2"')
        stat_svg += text(x, 358, label, "sans", 12, muted)

    eyebrow = ' letter-spacing="1.6"'
    body = f'''
    <!-- left: mark, wordmark, promise -->
    <svg x="64" y="44" width="58" height="58" viewBox="0 0 2216 2216"><g transform="translate(0.0,2010.0) scale(0.1,-0.1)"><path fill="{bubble}" d="{BUBBLE}"/><path fill="url(#lines)" d="{LINES}"/></g></svg>
    {text(136, 96, "CRISP", "sans5", 60, fg, ' letter-spacing="-2.4"')}
    {text(64, 136, "CONCISE · RELEVANT · INTUITIVE · SIMPLE · PROTOCOL", "mono5", 12.5, muted, eyebrow)}
    {text(64, 190, "Say the useful thing once,", "sans5", 27, fg, ' letter-spacing="-0.9"')}
    {text(64, 223, "as clearly as possible, then stop.", "sans5", 27, fg, ' letter-spacing="-0.9"')}
    {text(64, 256, "A writing protocol for humans and LLMs. One engineer talking to another.", "sans", 14.5, muted)}
    {text(64, 278, "Works as a system prompt, a slash command, or a verb: “crispify this.”", "sans", 14.5, muted)}

    <line x1="64" y1="300" x2="640" y2="300" stroke="{line}" stroke-opacity="{line_op}"/>
    {stat_svg}

    <!-- right: install terminal -->
    <rect x="676.5" y="52.5" width="459" height="315" rx="16" fill="{panel}" stroke="{line}" stroke-opacity="{line_op}"/>
    <circle cx="698" cy="76" r="3.5" fill="{line}" fill-opacity=".22"/><circle cx="712" cy="76" r="3.5" fill="{line}" fill-opacity=".22"/><circle cx="726" cy="76" r="3.5" fill="{line}" fill-opacity=".22"/>
    {text(742, 80, "CLAUDE CODE", "mono5", 11, subtle, ' letter-spacing="1"')}
    <line x1="677" y1="96" x2="1135" y2="96" stroke="{line}" stroke-opacity="{line_op}"/>

    {text(700, 128, "INSTALL", "mono5", 11, subtle, ' letter-spacing="1.4"')}
    {mono(700, 150, "$", "claude plugins marketplace add \\", prompt, fg)}
    {text(716, 168, "andreiverdes/awesome-claude", "mono", 12, fg)}
    {mono(700, 186, "$", "claude plugins install awesome-claude@awesome-claude", prompt, fg)}

    {text(700, 222, "USE", "mono5", 11, subtle, ' letter-spacing="1.4"')}
    {mono(700, 244, ">", "/crisp", prompt, fg)}
    {mono(700, 262, ">", "crispify this", prompt, fg)}
    {mono(700, 280, ">", "make this crispier", prompt, fg)}

    {text(700, 316, "OR IN ANY PROJECT", "mono5", 11, subtle, ' letter-spacing="1.4"')}
    {mono(700, 338, "$", "python3 skills/crisp/scripts/install.py --command", prompt, fg)}

    {text(W - 64, H - 24, "crisp-bench/v1 · Claude Sonnet 5.5 · 10 prompts × 3 samples · blind-judged", "mono", 11, subtle, ' text-anchor="end"')}'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="CRISP: say the useful thing once, then stop. {s['tokPct']:.0f}% fewer tokens, {s['wins']} of 30 blind pairings won, {s['factsKept']:.0f}% of required facts kept.">
  <defs>
    <style>{embed(used)}</style>
    <linearGradient id="glow" x1="0" x2="1">{stops}</linearGradient>
    <linearGradient id="lines" x1="0" x2="1"><stop offset="0" stop-color="#0a7cf6"/><stop offset=".55" stop-color="#7cc0ff"/><stop offset="1" stop-color="#ffffff"/></linearGradient>
    <radialGradient id="rise" cx=".5" cy="1.35" r=".9"><stop offset=".55" stop-color="#0a7cf6" stop-opacity="{'.22' if dark else '.10'}"/><stop offset="1" stop-color="#0a7cf6" stop-opacity="0"/></radialGradient>
    <clipPath id="r"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#r)">
    <rect width="{W}" height="{H}" fill="{bg}"/>
    <rect width="{W}" height="{H}" fill="url(#rise)"/>
    <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{line}" stroke-opacity="{line_op}"/>{body}
  </g>
</svg>
'''


skill = os.path.join(ROOT, "skills", "crisp", "SKILL.md")
for theme in ("dark", "light"):
    svg = render(theme)
    tag = hashlib.sha1(svg.encode()).hexdigest()[:8]
    for old in glob.glob(os.path.join(WEB, f"hero-{theme}-*.svg")):
        os.remove(old)
    name = f"hero-{theme}-{tag}.svg"
    open(os.path.join(WEB, name), "w").write(svg)
    sk = open(skill).read()
    sk = re.sub(rf"raw\.githubusercontent\.com/horizon-loop/crisp/main/web/hero-{theme}(-[0-9a-f]{{8}})?\.svg",
                f"raw.githubusercontent.com/horizon-loop/crisp/main/web/{name}", sk)
    open(skill, "w").write(sk)
    print(name, len(svg), "bytes; SKILL.md updated (README uses web/github-banner.png)")
