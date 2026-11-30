# zinelib.py · the nicodiansk Zine drawing kit for README images (subset of turbocharge's zine_images.py)
# Fonts (OFL, @fontsource) are subset to the glyphs used and embedded as woff2, so GitHub renders them.
import base64, io, os, re
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = {
    "Archivo Black": f"{HERE}/fonts/fontsource-archivo-black-5.3.0/package/files/archivo-black-latin-400-normal.woff2",
    "Space Mono": f"{HERE}/fonts/fontsource-space-mono-5.3.0/package/files/space-mono-latin-400-normal.woff2",
    "Space Mono Bold": f"{HERE}/fonts/fontsource-space-mono-5.3.0/package/files/space-mono-latin-700-normal.woff2",
}
INK, COAL, PAPER, PINK, MUST, TEAL = "#070707", "#111111", "#f3e6c8", "#ef4f7a", "#f6bd33", "#26b7aa"
SH_PINK, SH_MUST, SH_TEAL = "#9e2448", "#9c6f06", "#0f6b63"
P85, P60, P30 = "rgba(243,230,200,0.85)", "rgba(243,230,200,0.6)", "rgba(243,230,200,0.3)"
# Trello-ish label colours, kept inside the Zine palette where it has them
RED, SKY, ORANGE = "#e5533d", "#5fb8d6", "#f08a3c"
ARCH = "'Archivo Black', 'Arial Black', Impact, sans-serif"
MONO = "'Space Mono', 'SF Mono', Menlo, monospace"
MONOB = "'Space Mono Bold', 'Space Mono', 'SF Mono', Menlo, monospace"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

_METRICS = {}

def tw(s, fam="Space Mono", size=16, ls=0):
    """Advance width of s in px, from the embedded font's own metrics."""
    if fam not in _METRICS:
        f = TTFont(FONTS[fam])
        _METRICS[fam] = (f.getBestCmap(), f["hmtx"].metrics, f["head"].unitsPerEm)
    cmap, hmtx, upm = _METRICS[fam]
    return sum(hmtx[cmap[ord(c)]][0] / upm if ord(c) in cmap else 0.6 for c in s) * size + ls * len(s)

def font_css(svg_body):
    used = {k: set() for k in FONTS}
    for fam, txt in re.findall(r'data-f="([^"]+)"[^>]*>(.*?)</text>', svg_body, re.S):
        clean = re.sub(r"<[^>]+>", "", txt).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        used[fam] |= set(clean) | set(clean.upper())
    css = []
    for fam, path in FONTS.items():
        if not used[fam]:
            continue
        chars = "".join(sorted(used[fam] | set(" 0123456789·—")))
        f = TTFont(path)
        opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["kern", "liga"]
        sub = subset.Subsetter(opts); sub.populate(text=chars); sub.subset(f)
        buf = io.BytesIO(); f.flavor = "woff2"; f.save(buf)
        css.append(f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,"
                   f"{base64.b64encode(buf.getvalue()).decode()}) format('woff2');}}")
    return "".join(css)

def text(x, y, s, fam="Space Mono", size=16, fill=PAPER, anchor="start", ls=0, extra=""):
    ff = {"Archivo Black": ARCH, "Space Mono": MONO, "Space Mono Bold": MONOB}[fam]
    return (f'<text data-f="{fam}" x="{x}" y="{y}" font-family="{ff}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}" {extra}>{esc(s)}</text>')

GRAIN = ('<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix type="saturate" values="0"/></filter>')

def frame(w, h, body, title, desc):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t d"><title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>')
    marks = "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
                    f'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>'
                    for i, c in (("ah", PAPER), ("ahi", INK), ("ahr", PINK), ("aht", TEAL)))
    return (head + f"<defs><style>{font_css(body)}</style>{GRAIN}{marks}</defs>"
            f'<rect width="{w}" height="{h}" fill="{INK}"/>'
            f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity="0.09"/>' + body + "</svg>\n")

def pill(x, y, w, h, label, bg=PINK, fg=INK, size=15, ls=3):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{bg}"/>'
            + text(x + 14, y + h / 2 + size * 0.36, label, "Space Mono Bold", size, fg, ls=ls))

def label_pill(x, y, label):
    return pill(x, y, round(tw(label, "Space Mono Bold", 15, 3) + 42), 34, label)

def sticker(x, y, label, size=15, rot=-1.4, fill=MUST, shadow=SH_MUST, fg=INK, h=38, ls=2, pad=15):
    w = tw(label, "Space Mono Bold", size, ls) + 2 * pad
    return (f'<g transform="rotate({rot} {x + w/2:.0f} {y + h/2:.0f})">'
            f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" fill="{shadow}" transform="translate(0 6)"/>'
            f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" fill="{fill}"/>'
            + text(x + pad, y + h / 2 + size * 0.36, label, "Space Mono Bold", size, fg, ls=ls) + "</g>")

def step_pill(x, y, label, fill, fg=INK, shadow=None, size=17, h=44, pad=20, stroke=INK, dash=""):
    w = round(tw(label, "Archivo Black", size, 1) + 2 * pad)
    sh = f'<rect x="{x+4}" y="{y+5}" width="{w}" height="{h}" rx="{h/2:g}" fill="{shadow}"/>' if shadow else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (sh + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2:g}" fill="{fill}" stroke="{stroke}" stroke-width="3"{d}/>'
            + text(x + w / 2, y + h / 2 + size * 0.36, label, "Archivo Black", size, fg, "middle", ls=1)), w

def chip(x, y, label, fill=PAPER, fg=INK, size=13, h=30, pad=12, w=None, stroke=INK, rx=4, fam="Space Mono Bold"):
    w = w or round(tw(label, fam, size) + 2 * pad)
    st = f' stroke="{stroke}" stroke-width="3"' if stroke else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st}/>'
            + text(x + pad, y + h / 2 + size * 0.36, label, fam, size, fg)), w

def coal_card(x, y, w, h, shadow, rot=0, dash=False):
    """Open group: close it with '</g>'."""
    border = (f' stroke="{PAPER}" stroke-width="3" stroke-dasharray="9 6"' if dash else "")
    return (f'<g transform="rotate({rot} {x + w/2:g} {y + h/2:g})">'
            f'<rect x="{x+6}" y="{y+7}" width="{w}" height="{h}" rx="5" fill="{shadow}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{COAL}"{border}/>')

def arrow(x1, y1, x2, y2, marker="ah", color=PAPER, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="3"{d} marker-end="url(#{marker})"/>')

def path_arrow(d, color=PAPER, marker="ah", dash=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="3"{da} stroke-linejoin="round" marker-end="url(#{marker})"/>'

def tick(cx, cy, color=TEAL, r=12):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{cx-5} {cy} L{cx-1} {cy+4} L{cx+6} {cy-4}" fill="none" stroke="{INK}" stroke-width="3" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')

def cross(cx, cy, color=PINK, r=12):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{cx-4} {cy-4} L{cx+4} {cy+4} M{cx+4} {cy-4} L{cx-4} {cy+4}" stroke="{INK}" stroke-width="3" '
            f'stroke-linecap="round"/>')

def badge(cx, cy, n, color):
    return (f'<circle cx="{cx}" cy="{cy}" r="19" fill="{color}" stroke="{INK}" stroke-width="3"/>'
            + text(cx, cy + 7, n, "Archivo Black", 20, INK, "middle"))

STAR = '<path d="M50 4 C54 38 62 46 96 50 C62 54 54 62 50 96 C46 62 38 54 4 50 C38 46 46 38 50 4 Z"/>'

def star(x, y, s, color):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{color}">{STAR}</g>'
