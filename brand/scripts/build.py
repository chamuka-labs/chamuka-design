#!/usr/bin/env python3
"""Build every Chamuka brand file: logo masters, sheets, patterns, print templates, digital templates.

    pip install fonttools brotli uharfbuzz cairosvg
    python brand/scripts/build.py

Reads brand/source/logo.json (logo geometry), packages/tokens/src/tokens/color.json (colours)
and brand/fonts (Clear Sans). All text in the output is outlined, so nobody needs a font installed.
"""
from __future__ import annotations

import io
import json
import math
from pathlib import Path

import cairosvg
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

BRAND = Path(__file__).resolve().parent.parent
REPO = BRAND.parent
SITE = "chamuka.ai"
EMAIL = "name@chamuka.ai"  # placeholder

LOGO = json.loads((BRAND / "source/logo.json").read_text())
_c = json.loads((REPO / "packages/tokens/src/tokens/color.json").read_text())["color"]
BLUE, GREEN, BLACK, WHITE, INK, PAPER, MIST, MUTED = (
    _c[k]["$value"] for k in ("blue", "green", "black", "white", "ink", "paper", "mist", "muted")
)
BLUE_DEEP, GREEN_DEEP, DANGER = _c["blue-deep"]["$value"], _c["green-deep"]["$value"], _c["danger"]["$value"]
SOFT = "#B8B4B5"  # muted text on charcoal

PRODUCTS = {"drawit": "DrawIt", "formit": "FormIt", "play": "Play", "waypoint": "Waypoint", "vmette": "Vmette"}

I, W = LOGO["icon"], LOGO["wordmark"]
IW, IH = I["width"], I["height"]
H_GAP, H_BASE = LOGO["horizontal"]["gap"], LOGO["horizontal"]["baseline"]
S_K, S_GAP = LOGO["stacked"]["wordScale"], LOGO["stacked"]["gap"]


# --- type -------------------------------------------------------------------
class Face:
    def __init__(self, file):
        f = TTFont(BRAND / "fonts" / file)
        f.flavor = None
        buf = io.BytesIO()
        f.save(buf)
        self.tt, self.gs = f, f.getGlyphSet()
        self.face = hb.Face(buf.getvalue())
        self.upem = self.face.upem

    def line(self, s, size, tracking=0.0):
        """Return (path data with the baseline at 0,0, advance width)."""
        font, buf = hb.Font(self.face), hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(font, buf)
        k, x = size / self.upem, 0.0
        pen = SVGPathPen(self.gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            name = self.tt.getGlyphName(info.codepoint)
            self.gs[name].draw(TransformPen(pen, (k, 0, 0, -k, (x + pos.x_offset) * k, -pos.y_offset * k)))
            x += pos.x_advance + tracking * self.upem
        return pen.getCommands(), x * k


REG, BOLD = Face("clear-sans-latin-400-normal.woff2"), Face("clear-sans-latin-700-normal.woff2")


def text(face, s, size, fill, x, y, anchor="start", tracking=0.0):
    d, w = face.line(s, size, tracking)
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    return f'<path transform="translate({x:.2f} {y:.2f})" d="{d}" fill="{fill}"/>'


# --- logo -------------------------------------------------------------------
def icon(x=0, y=0, h=IH, blue=BLUE, green=GREEN, extra=""):
    k = h / IH
    bars = "".join(f'<path d="{b["d"]}" fill="{blue if b["side"] == "blue" else green}"{extra}/>' for b in I["bars"])
    return f'<g transform="translate({x:.3f} {y:.3f}) scale({k:.5f})">{bars}</g>'


def horizontal(word=BLACK, blue=BLUE, green=GREEN, product=None, extra=""):
    """Return (body, width, height) at master size."""
    x = IW + H_GAP
    body = icon(0, 0, IH, blue, green, extra)
    body += f'<path transform="translate({x:.3f} {H_BASE:.3f})" d="{W["d"]}" fill="{word}"{extra}/>'
    w = x + W["width"]
    if product:
        size = W["xHeight"] / 0.54  # Clear Sans x-height is 0.54 em, so both words share one x-height
        d, pw = REG.line(product, size)
        x = w + size * 0.24
        body += f'<path transform="translate({x:.3f} {H_BASE:.3f})" d="{d}" fill="{word}"/>'
        w = x + pw
    return body, w, IH


def stacked(word=BLACK, blue=BLUE, green=GREEN, product=None):
    ww = W["width"] * S_K
    base = IH + S_GAP + W["ascent"] * S_K
    w, h, extra = ww, base + 1, ""
    if product:
        size = 30
        extra = text(REG, product, size, word, w / 2, base + size * 1.3, "middle")
        h = base + size * 1.3 + size * 0.24
    body = icon((w - IW) / 2, 0, IH, blue, green)
    body += f'<path transform="translate(0 {base:.3f}) scale({S_K})" d="{W["d"]}" fill="{word}"/>' + extra
    return body, w, h


def place(art, x, y, w=None, h=None):
    body, aw, ah = art
    k = w / aw if w else h / ah
    return f'<g transform="translate({x:.3f} {y:.3f}) scale({k:.5f})">{body}</g>', aw * k, ah * k


# --- pattern: the "connecting communities" tile -----------------------------
def lens(ax, ay, bx, by, r):
    d = math.hypot(bx - ax, by - ay)
    mx, my, h = (ax + bx) / 2, (ay + by) / 2, math.sqrt(r * r - d * d / 4)
    ox, oy = -(by - ay) / d * h, (bx - ax) / d * h
    return f"M{mx+ox:.2f} {my+oy:.2f}A{r} {r} 0 0 1 {mx-ox:.2f} {my-oy:.2f}A{r} {r} 0 0 1 {mx+ox:.2f} {my+oy:.2f}Z"


def tile(x, y, size=402, ground=BLACK):
    k, r, out = size / 402, 81, f'<path d="M0 402V225A225 225 0 0 1 225 0H402V402Z" fill="{ground}"/>'
    for ax, ay, bx, by in ((237, 114, 309, 141), (32, 231, 105, 258)):
        out += f'<circle cx="{ax}" cy="{ay}" r="{r}" fill="{BLUE}"/><circle cx="{bx}" cy="{by}" r="{r}" fill="{GREEN}"/>'
        out += f'<path d="{lens(ax, ay, bx, by, r)}" fill="{ground}"/>'
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.5f})">{out}</g>'


CLUSTER = ((360, 0), (0, 368), (564, 318), (122, 718), (614, 717))  # tile positions, tile = 402


def cluster(x, y, k=1.0, ground=BLACK):
    return "".join(tile(x + a * k, y + b * k, 402 * k, ground) for a, b in CLUSTER)


# --- output -----------------------------------------------------------------
def svg(path, w, h, body, bg=None, title="Chamuka", unit="", pad=0, png=None):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fill = f'<rect x="{-pad}" y="{-pad}" width="{w+2*pad:.2f}" height="{h+2*pad:.2f}" fill="{bg}"/>' if bg else ""
    W_, H_ = w + 2 * pad, h + 2 * pad
    path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_:.2f}{unit}" height="{H_:.2f}{unit}" '
        f'viewBox="{-pad} {-pad} {W_:.2f} {H_:.2f}" fill="none" role="img" aria-label="{title}">{fill}{body}</svg>\n'
    )
    if png:
        beside = path.parent == REPO / "templates" or path.parent.name == "patterns"
        out = path.parent / "png" if beside else path.parent.parent / "png"
        out.mkdir(parents=True, exist_ok=True)
        cairosvg.svg2png(url=str(path), write_to=str(out / f"{path.stem}.png"), output_width=png)


def masters():
    S = BRAND / "svg"
    # mark
    svg(S / "mark.svg", IW, IH, icon(), png=1024)
    svg(S / "mark-mono-dark.svg", IW, IH, icon(blue=BLACK, green=BLACK), png=1024)
    svg(S / "mark-mono-light.svg", IW, IH, icon(blue=WHITE, green=WHITE), png=1024)
    for name, bg, b, g in (("ink", INK, BLUE, GREEN), ("paper", PAPER, BLUE, GREEN), ("blue", BLUE, BLACK, BLACK), ("green", GREEN, BLACK, BLACK)):
        svg(S / f"mark-on-{name}.svg", IW, IH, icon(blue=b, green=g), bg=bg, pad=31, png=1024)
    # lockups: plain name = for light grounds, -on-dark = for charcoal, black and dark photos
    for kind, fn in (("horizontal", horizontal), ("stacked", stacked)):
        for suffix, a in (("", (BLACK, BLUE, GREEN)), ("-on-dark", (WHITE, BLUE, GREEN)), ("-mono-dark", (BLACK,) * 3), ("-mono-light", (WHITE,) * 3)):
            b, w, h = fn(*a)
            svg(S / f"lockup-{kind}{suffix}.svg", w, h, b, png=1800)
    for slug, name in PRODUCTS.items():
        for suffix, word in (("", BLACK), ("-on-dark", WHITE)):
            b, w, h = horizontal(word, product=name)
            svg(S / f"lockup-{slug}{suffix}.svg", w, h, b, title=f"Chamuka {name}", png=1800)
            b, w, h = stacked(word, product=name)
            svg(S / f"lockup-stacked-{slug}{suffix}.svg", w, h, b, title=f"Chamuka {name}")
    # app icons: one mark, sanctioned plates only
    def app(name, plate, b, g, size=512, fill=0.62, rx=0.22, png=512):
        h = size * fill
        body = f'<rect width="{size}" height="{size}" rx="{size*rx:.2f}" fill="{plate}"/>' + icon((size - IW * h / IH) / 2, (size - h) / 2, h, b, g)
        svg(S / f"{name}.svg", size, size, body, png=png)
    app("app-icon-512", INK, BLUE, GREEN)
    app("app-icon-light-512", WHITE, BLUE, GREEN)
    app("app-icon-drawit-512", GREEN, BLACK, BLACK)
    app("app-icon-formit-512", BLUE, BLACK, BLACK)
    app("app-icon-play-512", WHITE, BLUE, GREEN)
    app("app-icon-waypoint-512", BLACK, WHITE, WHITE)
    app("app-icon-vmette-512", WHITE, BLACK, BLACK)
    app("favicon-32", INK, BLUE, GREEN, 32, 0.80, 0.18, 32)
    app("favicon-16", INK, BLUE, GREEN, 16, 0.86, 0.18, 16)
    # patterns
    P = BRAND / "patterns"
    svg(P / "communities-tile.svg", 402, 402, tile(0, 0))
    svg(P / "communities-cluster.svg", 1016, 1119, cluster(0, 0), png=1200)


def sheets():
    S = BRAND / "svg"
    G1, G2 = "#B0B0B0", "#6F6F6E"
    # clear space: one unit = 0.31 of the icon height
    def zone(art, x, y, k):
        b, w, h = art
        w, h, m = w * k, h * k, IH * 0.31 * k
        s = f'<rect x="{x-m}" y="{y-m}" width="{w+2*m}" height="{h+2*m}" fill="{G1}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{WHITE}"/>'
        for a in (x - m, x + w):
            for c in (y - m, y + h):
                s += f'<rect x="{a}" y="{c}" width="{m}" height="{m}" fill="{G2}"/>'
        return s + f'<g transform="translate({x} {y}) scale({k})">{b}</g>'
    body = text(BOLD, "Clear space", 34, INK, 48, 72)
    body += text(REG, "Keep 0.31 of the icon height free on every side.", 19, MUTED, 48, 106)
    body += zone(horizontal(), 96, 200, 1.05) + zone(stacked(), 760, 186, 1.05)
    svg(S / "clear-space.svg", 1080, 420, body, bg=PAPER, title="Clear space", png=1600)

    body = text(BOLD, "Minimum sizes", 34, INK, 48, 72)
    rows = (
        ("Horizontal logo", "44 mm wide in print, 160 px on screen"),
        ("Stacked logo", "37 mm wide in print, 135 px on screen"),
        ("Icon alone", "8 mm tall in print, 16 px on screen"),
    )
    b, w, _ = horizontal(); body += place((b, w, IH), 48, 128, w=160)[0]
    b, w, h = stacked(); body += place((b, w, h), 60, 204, w=135)[0]
    body += icon(110, 330, 24)
    for (a, t), y in zip(rows, (142, 246, 342)):
        body += text(BOLD, a, 19, INK, 290, y) + text(REG, t, 19, MUTED, 470, y)
    svg(S / "min-sizes.svg", 960, 400, body, bg=PAPER, title="Minimum sizes", png=1440)

    # don'ts
    k = 0.62
    lw = horizontal()[1] * k
    cells = []
    caps, _ = BOLD.line("CHAMUKA", 47)
    cells.append(("Don't set the wordmark in capitals or another typeface", icon(0, 0, IH * k) + f'<path transform="translate({(IW+H_GAP)*k} {H_BASE*k})" d="{caps}" fill="{BLACK}"/>'))
    cells.append(("Don't stretch or squash the logo", f'<g transform="translate(0 -14) scale(.8 1.5)"><g transform="scale({k})">{horizontal()[0]}</g></g>'))
    cells.append(("Don't use the wordmark without the icon", f'<path transform="translate(0 {H_BASE*k}) scale({k})" d="{W["d"]}" fill="{BLACK}"/>'))
    cells.append(("Don't outline the logo", f'<g transform="scale({k})">' + horizontal("none", "none", "none", extra=f' stroke="{BLUE}" stroke-width="1.6"')[0] + "</g>"))
    cells.append(("Don't fill the whole logo with one brand colour", f'<g transform="scale({k})">{horizontal(GREEN, GREEN, GREEN)[0]}</g>'))
    cells.append(("Don't swap the blue and green", f'<g transform="scale({k})">{horizontal(BLACK, GREEN, BLUE)[0]}</g>'))
    body = text(BOLD, "Don't", 34, INK, 48, 72)
    for n, (label, art) in enumerate(cells):
        x, y = 48 + (n % 3) * 400, 112 + (n // 3) * 236
        body += f'<rect x="{x}" y="{y}" width="376" height="212" rx="8" fill="{MIST}"/><g transform="translate({x+36} {y+56})">{art}</g>'
        cx, cy = x + 348, y + 28
        body += f'<path d="M{cx-8} {cy-8}L{cx+8} {cy+8}M{cx+8} {cy-8}L{cx-8} {cy+8}" stroke="{DANGER}" stroke-width="5"/>'
        body += text(REG, label, 14, INK, x + 20, y + 190)
    svg(S / "donts.svg", 1272, 596, body, bg=PAPER, title="Logo don'ts", png=1600)


# --- print ------------------------------------------------------------------
def sheet_mm(name, tw, th, bleed, art, safe, png):
    """art() draws inside a trim box at 0,0. Adds bleed, guides and crop marks."""
    m = bleed + max(6, bleed * 1.6)
    d = f'stroke-width="{tw/900:.3f}" fill="none" stroke-dasharray="{tw/90:.2f} {tw/140:.2f}"'
    g = f'<g id="guides"><rect x="{-bleed}" y="{-bleed}" width="{tw+2*bleed}" height="{th+2*bleed}" stroke="#00A3E0" {d}/>'
    g += f'<rect width="{tw}" height="{th}" stroke="#E0008C" {d}/><rect x="{safe}" y="{safe}" width="{tw-2*safe}" height="{th-2*safe}" stroke="#00A300" {d}/></g>'
    c = "".join(
        f'<path d="M{x} {y+sy*(bleed+1)}V{y+sy*(m-1)}M{x+sx*(bleed+1)} {y}H{x+sx*(m-1)}"/>'
        for x, sx in ((0, -1), (tw, 1)) for y, sy in ((0, -1), (th, 1))
    )
    body = art + g + f'<g id="crop-marks" stroke="#000" stroke-width="{max(.1,tw/2500):.2f}">{c}</g>'
    svg(BRAND / "print/templates" / f"{name}.svg", tw, th, body, unit="mm", pad=m, bg=WHITE, title=name, png=png)


def print_files():
    def ground(w, h, b, c):
        return f'<rect x="{-b}" y="{-b}" width="{w+2*b}" height="{h+2*b}" fill="{c}"/>'
    def clipped(w, h, b, inner, i):
        return f'<clipPath id="{i}"><rect x="{-b}" y="{-b}" width="{w+2*b}" height="{h+2*b}"/></clipPath><g clip-path="url(#{i})">{inner}</g>'

    w, h, b = 85, 55, 3
    a = ground(w, h, b, INK) + clipped(w, h, b, cluster(50, 22, 0.042), "bc")
    a += place(horizontal(WHITE), 7, 8, w=44)[0] + text(REG, SITE, 3, PAPER, 7, 47.5)
    sheet_mm("business-card-front", w, h, b, a, 5, 1200)
    a = ground(w, h, b, PAPER) + icon(7, 8, 11)
    a += text(BOLD, "Name", 5, INK, 7, 33) + text(REG, "Role", 3.2, MUTED, 7, 38)
    a += text(REG, EMAIL, 3, INK, 7, 44.5) + text(REG, SITE, 3, INK, 7, 48.7)
    sheet_mm("business-card-back", w, h, b, a, 5, 1200)

    w, h, b = 420, 594, 5
    a = ground(w, h, b, INK) + place(horizontal(WHITE), 40, 44, w=150)[0]
    a += text(BOLD, "TECH", 96, "#D0D2D3", 36, 218) + text(BOLD, "FOR US", 96, BLUE, 36, 308)
    a += clipped(w, h, b, cluster(150, 330, 0.29), "po") + text(REG, SITE, 13, PAPER, 40, 560)
    sheet_mm("poster-a2", w, h, b, a, 12, 900)

    w, h, b = 850, 2000, 5
    a = ground(w, h, b, INK) + place(stacked(WHITE), 125, 150, w=600)[0]
    a += text(BOLD, "Connecting", 106, "#DFDFDF", 100, 760) + text(BOLD, "Communities", 106, "#DFDFDF", 100, 890)
    a += clipped(w, h, b, cluster(170, 980, 0.62), "ro") + text(REG, SITE, 44, PAPER, 100, 1690)
    sheet_mm("rollup-banner", w, h, b, a, 40, 700)

    w, h, b = 210, 148, 3
    die = f'fill="none" stroke="#E0008C" stroke-width=".25" stroke-dasharray="1.2 .8"'
    a = ground(w, h, b, WHITE)
    for x, plate, bl, gr in ((38, INK, BLUE, GREEN), (92, WHITE, BLUE, GREEN), (146, BLUE, BLACK, BLACK)):
        a += f'<circle cx="{x}" cy="40" r="23" fill="{plate}"/><circle cx="{x}" cy="40" r="25" {die}/>' + icon(x - 13.5, 27, 26, bl, gr)
    a += f'<rect x="14" y="80" width="112" height="28" rx="14" fill="{INK}"/><rect x="12" y="78" width="116" height="32" rx="16" {die}/>' + place(horizontal(WHITE), 26, 85.5, w=83)[0]
    a += tile(142, 78, 50) + f'<rect x="133.5" y="76" width="60.5" height="54" {die}/>'
    a += f'<rect x="14" y="118" width="112" height="16" rx="8" fill="{GREEN}"/><rect x="12" y="116" width="116" height="20" rx="10" {die}/>' + text(BOLD, "TECH FOR US", 9, BLACK, 70, 129.2, "middle")
    sheet_mm("sticker-sheet", w, h, b, a, 5, 1200)


# --- digital templates ------------------------------------------------------
def digital():
    T = REPO / "templates"
    def out(name, w, h, body, bg=INK, png=None):
        clip = f'<clipPath id="f"><rect width="{w}" height="{h}"/></clipPath><g clip-path="url(#f)">{body}</g>'
        svg(T / f"{name}.svg", w, h, clip, bg=bg, title=name.replace("-", " "), png=png or w)

    LINE = "An applied AI lab."
    def card(name, w, h, k):
        b = cluster(w - 820 * k, h - 860 * k, k) + place(horizontal(WHITE), 80, h * 0.30, w=min(560, w * 0.45))[0]
        b += text(REG, LINE, 34, PAPER, 82, h * 0.30 + 190) + text(REG, SITE, 22, SOFT, 82, h - 64)
        out(name, w, h, b)
    card("github-social-preview", 1280, 640, 0.62)
    card("og-image", 1200, 630, 0.60)
    card("linkedin-post", 1200, 627, 0.60)
    b = cluster(900, 40, 0.5) + place(horizontal(WHITE), 72, 140, w=520)[0]
    out("readme-banner", 1280, 400, b)
    for name, p in (("docs-header", None), ("docs-header-product-example", "FormIt")):
        b, hw, _ = horizontal(WHITE, product=p)
        out(name, 1600, 200, place((b, hw, IH), 64, 62, h=76)[0] + text(REG, "Documentation", 30, SOFT, 1536, 112, "end"))
    b = cluster(860, 300, 0.86) + place(horizontal(WHITE), 110, 110, w=420)[0]
    b += text(BOLD, "TECH", 180, "#D0D2D3", 102, 500) + text(BOLD, "FOR US", 180, BLUE, 102, 668) + text(REG, SITE, 28, SOFT, 112, 800)
    out("x-post", 1600, 900, b)
    out("x-header", 1500, 500, cluster(1010, 30, 0.62) + place(horizontal(WHITE), 400, 190, w=520)[0])
    b = cluster(1130, 220, 1.0) + place(horizontal(WHITE), 110, 110, w=380)[0]
    b += text(BOLD, "Talk title", 128, PAPER, 104, 600) + text(REG, "Speaker, event, date", 40, SOFT, 110, 680) + text(REG, SITE, 28, SOFT, 110, 980)
    out("slide-title", 1920, 1080, b, png=1280)
    out("slide-section", 1920, 1080, icon(110, 110, 96, BLACK, BLACK) + text(BOLD, "Section title", 144, BLACK, 102, 960), bg=BLUE, png=1280)
    b = text(BOLD, "Slide heading", 72, INK, 108, 180)
    for i, t in enumerate(("First point, in one sentence.", "Second point, in one sentence.", "Third point, in one sentence.")):
        b += text(REG, t, 38, INK, 110, 330 + i * 84)
    b += f'<rect x="1040" y="250" width="770" height="560" rx="12" fill="{MIST}"/>' + text(REG, "Picture or chart", 30, MUTED, 1425, 540, "middle")
    out("slide-content", 1920, 1080, b + place(horizontal(), 110, 960, w=230)[0], bg=PAPER, png=1280)
    svg(T / "email-signature-mark.svg", 64, 64, icon((64 - IW * 58 / IH) / 2, 3, 58), png=128)
    b = icon(32, 58, 72) + text(BOLD, "Name", 22, INK, 128, 78) + text(REG, "Role, Chamuka Labs", 17, MUTED, 128, 104) + text(REG, f"{EMAIL}  {SITE}", 17, BLUE_DEEP, 128, 130)
    out("email-signature-preview", 720, 190, b, bg=WHITE)
    b = text(BOLD, "Repo names and descriptions", 40, PAPER, 64, 92)
    for i, (ok, n, d) in enumerate((
        (1, "chamuka-drawit", "A canvas you can talk to."), (1, "chamuka-conduit", "A way for agents to call other services."),
        (0, "ChamukaDrawIt", "The BEST AI drawing tool!!"), (0, "drawit-by-chamuka", "Empowering creators worldwide."))):
        y = 140 + i * 134
        b += f'<rect x="64" y="{y}" width="1152" height="114" rx="12" fill="{BLACK}"/>' + text(BOLD, "Do" if ok else "Don't", 24, GREEN if ok else "#FF6B6B", 96, y + 66)
        b += text(BOLD, n, 28, PAPER, 220, y + 50) + text(REG, d, 23, SOFT, 220, y + 84)
    out("github-repo-naming", 1280, 700, b)
    (T / "email-signature.html").write_text(f"""<!-- Host email-signature-mark.png and update the src. Email is a placeholder. -->
<table cellpadding="0" cellspacing="0" role="presentation" style="font-family:'Clear Sans',Helvetica,Arial,sans-serif;color:{INK};">
  <tr>
    <td style="padding-right:16px;vertical-align:middle;">
      <img src="png/email-signature-mark.png" width="48" height="48" alt="Chamuka" style="display:block;border:0;">
    </td>
    <td style="vertical-align:middle;">
      <p style="margin:0;font-size:16px;line-height:22px;font-weight:700;">Name</p>
      <p style="margin:0;font-size:13px;line-height:19px;color:{MUTED};">Role, Chamuka Labs</p>
      <p style="margin:0;font-size:13px;line-height:19px;">
        <a href="mailto:{EMAIL}" style="color:{BLUE_DEEP};">{EMAIL}</a>
        &nbsp;<a href="https://{SITE}" style="color:{BLUE_DEEP};">{SITE}</a>
      </p>
    </td>
  </tr>
</table>
""")


# --- colours.json -----------------------------------------------------------
def lum(h):
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (f(int(h[i : i + 2], 16) / 255) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return round((x + 0.05) / (y + 0.05), 2)


def colours():
    cmyk = {"blue": [100, 27, 0, 7], "green": [63, 0, 100, 0], "black": [0, 0, 0, 100]}
    names = dict(blue=BLUE, green=GREEN, black=BLACK, white=WHITE, ink=INK, paper=PAPER, mist=MIST, muted=MUTED)
    names |= {"blue-deep": BLUE_DEEP, "green-deep": GREEN_DEEP, "danger": DANGER}
    data = {
        "note": "Generated by brand/scripts/build.py. CMYK values come from the logo guide, except black: the guide printed 0 0 0 0, which is no ink, so it is corrected to 0 0 0 100. Proof before printing: screen green and blue are brighter than process inks can reach.",
        "colours": {
            n: {"hex": h, "rgb": [int(h[i : i + 2], 16) for i in (1, 3, 5)], **({"cmyk": cmyk[n]} if n in cmyk else {}),
                "contrast": {g: contrast(h, v) for g, v in (("paper", PAPER), ("ink", INK), ("black", BLACK), ("white", WHITE))}}
            for n, h in names.items()
        },
    }
    (BRAND / "colors.json").write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    masters(); sheets(); print_files(); digital(); colours()
    print("brand files built")
