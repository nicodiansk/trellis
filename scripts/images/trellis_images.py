# trellis_images.py · README images for trellis in nicodiansk Zine style
# Setup: mkdir fonts && cd fonts && npm pack @fontsource/archivo-black @fontsource/space-mono
#   && for f in *.tgz; do tar xzf "$f" --one-top-level="${f%.tgz}"; done ; pip install fonttools brotli
# Run from this folder: python3 trellis_images.py ../../images
# Run: python3 trellis_images.py <out_dir>  → hero-banner-zine.svg, preview-first.svg, the-pact.svg, process-check.svg
import os, sys
from zinelib import *

def mini_card(x, y, w, labels, lines=2, title=None):
    """A paper Trello card: coloured label strips on top, grey text lines."""
    out = (f'<rect x="{x+3}" y="{y+4}" width="{w}" height="{30 + lines*10}" rx="4" fill="rgba(0,0,0,0.5)"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{30 + lines*10}" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    lx = x + 8
    for c in labels:
        out += f'<rect x="{lx}" y="{y+8}" width="26" height="8" rx="4" fill="{c}"/>'
        lx += 30
    if title:
        out += text(x + 8, y + 36, title, "Space Mono Bold", 11, INK)
    else:
        for i in range(lines):
            ww = (w - 16) * (0.6 if i == lines - 1 else 1)
            out += f'<rect x="{x+8}" y="{y+24 + i*10}" width="{ww:.0f}" height="4" rx="2" fill="rgba(7,7,7,0.3)"/>'
    return out

def column(x, y, w, h, name, cards):
    out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{COAL}" stroke="{P30}" stroke-width="2"/>'
           + text(x + 12, y + 24, name, "Space Mono Bold", 12, P60, ls=2))
    cy = y + 36
    for labels, lines in cards:
        out += mini_card(x + 10, cy, w - 20, labels, lines)
        cy += 30 + lines * 10 + 10
    return out

def lattice(x0, y0, w, h, step=34):
    """A trellis: two sets of diagonal laths."""
    out = []
    for i in range(-h // step - 1, w // step + 2):
        x = x0 + i * step
        out.append(f'<line x1="{x}" y1="{y0}" x2="{x + h}" y2="{y0 + h}"/>')
        out.append(f'<line x1="{x + h}" y1="{y0}" x2="{x}" y2="{y0 + h}"/>')
    return (f'<clipPath id="lat"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="8"/></clipPath>'
            f'<g clip-path="url(#lat)" stroke="rgba(246,189,51,0.16)" stroke-width="5">' + "".join(out) + "</g>")

# ---------- hero ----------
def hero():
    W, H = 1200, 400
    b = [label_pill(60, 44, "◆ CLAUDE SKILL · TRELLO")]
    b.append(text(56, 172, "TRELLIS", "Archivo Black", 96, PAPER, ls=-2))
    b.append(text(60, 218, "Your Trello board, run the way a PM wants it.", "Space Mono", 21, P85))
    b.append(sticker(60, 262, "PREVIEW FIRST · OK BEFORE WRITING · LINKS ALWAYS", size=16, rot=-1.6, h=44))
    b.append(text(60, 362, "4 jobs · 5 labels · the Claude app and Claude Code", "Space Mono", 16, P60))
    # the board, on a trellis
    bx, by, bw, bh = 760, 40, 400, 320
    b.append(lattice(bx - 20, by - 10, bw + 40, bh + 20))
    cw, g = 120, 14
    cols = [("TO DO", [([PINK], 2), ([MUST, ORANGE], 1), ([SKY], 2)]),
            ("DOING", [([RED], 2), ([TEAL], 1)]),
            ("DONE", [([], 1), ([], 2)])]
    for i, (name, cards) in enumerate(cols):
        b.append(column(bx + i * (cw + g), by + 20, cw, 250, name, cards))
    b.append(star(1122, 26, 0.42, PINK))
    b.append(star(724, 290, 0.24, MUST))
    return frame(W, H, "".join(b), "trellis — your Trello board, run the way a PM wants it",
                 "A Claude skill for Trello. Preview first, ok before writing, links always. "
                 "Four jobs and five labels, in the Claude app and Claude Code.")

# ---------- preview first ----------
def preview_first():
    W, H = 1200, 600
    b = [label_pill(40, 34, "◆ HOW IT WRITES")]
    b.append(text(38, 116, "PREVIEW FIRST. CARDS ONLY AFTER YOUR OK.", "Archivo Black", 31, PAPER, ls=-1))
    top = 166
    # 1. stories
    c = coal_card(40, top, 250, 250, SH_PINK, -1.0) + badge(74, top + 36, "1", PINK)
    c += text(104, top + 44, "STORIES", "Archivo Black", 20, PAPER)
    for i, (t, n) in enumerate((("Export orders", "4 criteria"), ("Filter by date", "2 criteria"), ("Add returns", "2 criteria"))):
        y = top + 78 + i * 50
        c += (f'<rect x="56" y="{y}" width="218" height="40" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
              + text(68, y + 17, t, "Space Mono Bold", 13, INK) + text(68, y + 33, n, "Space Mono", 11, INK))
    c += text(56, top + 236, "+ 2 to-dos that aren't stories", "Space Mono", 12, P60)
    b.append(c + "</g>")
    b.append(arrow(298, top + 125, 330, top + 125))
    # 2. preview table
    px, pw = 338, 430
    c = coal_card(px, top, pw, 250, SH_MUST, 0.6) + badge(px + 34, top + 36, "2", MUST)
    c += text(px + 64, top + 44, "THE PREVIEW", "Archivo Black", 20, PAPER)
    hdr = [("#", 0), ("card", 26), ("labels", 196), ("criteria", 300), ("due", 384)]
    for h, dx in hdr:
        c += text(px + 18 + dx, top + 82, h, "Space Mono Bold", 12, P60, ls=1)
    c += f'<line x1="{px+16}" y1="{top+90}" x2="{px+pw-16}" y2="{top+90}" stroke="{P30}" stroke-width="2"/>'
    rows = (("1", "Export orders", [MUST, ORANGE], "4"), ("2", "Filter by date", [MUST], "2"), ("3", "Add returns", [SKY], "2"))
    for i, (n, t, labs, cr) in enumerate(rows):
        y = top + 116 + i * 32
        c += text(px + 18, y, n, "Space Mono Bold", 13, P85) + text(px + 44, y, t, "Space Mono", 13, PAPER)
        for j, col in enumerate(labs):
            c += f'<rect x="{px + 214 + j*32}" y="{y-10}" width="26" height="10" rx="5" fill="{col}"/>'
        c += text(px + 318, y, cr, "Space Mono", 13, PAPER) + text(px + 402, y, "—", "Space Mono", 13, P60)
    c += text(px + 18, top + 228, "to-dos listed apart · missing labels named", "Space Mono", 12, P60)
    b.append(c + "</g>")
    b.append(arrow(px + pw + 8, top + 125, px + pw + 38, top + 125))
    # 3. your ok
    ox = px + pw + 46
    svg, ow = step_pill(ox, top + 103, "OK?", MUST, INK, SH_MUST, size=20, h=46, pad=22)
    b.append(svg)
    b.append(text(ox + ow / 2, top + 176, "you", "Space Mono Bold", 13, MUST, "middle", ls=2))
    b.append(arrow(ox + ow + 8, top + 125, ox + ow + 38, top + 125))
    # 4. the cards
    cx = ox + ow + 46
    b.append(column(cx, top, 1160 - cx, 250, "TO DO", [([MUST, ORANGE], 2), ([MUST], 2), ([SKY], 2)]))
    b.append(text(cx + (1160 - cx) / 2, top + 276, "criteria as a checklist", "Space Mono", 12, P60, "middle"))
    # what it won't do
    y = top + 330
    b.append(text(40, y, "WHAT IT WON'T DO", "Space Mono Bold", 14, P60, ls=3))
    x = 40
    for t in ("create cards you haven't seen", "invent due dates", "turn to-dos into stories", "use unnamed labels", "delete"):
        w = round(tw(t, "Space Mono Bold", 14) + 52)
        b.append(f'<rect x="{x}" y="{y+18}" width="{w}" height="38" rx="19" fill="{COAL}" stroke="{P30}" stroke-width="2"/>'
                 + cross(x + 20, y + 37, PINK, 10) + text(x + 38, y + 42, t, "Space Mono Bold", 14, PAPER))
        x += w + 12
    return frame(W, H, "".join(b), "Preview first: cards only after your ok",
                 "1, stories. 2, a preview table with title, labels, number of criteria and due date; to-dos are listed "
                 "apart and missing labels are named. 3, you say ok. 4, the cards land in the list with their criteria as a "
                 "checklist. It won't create cards you haven't seen, invent due dates, turn to-dos into stories, use unnamed "
                 "labels or delete anything.")

# ---------- the pact ----------
def the_pact():
    W, H = 1200, 520
    b = [label_pill(40, 34, "◆ THE TEAM PACT")]
    b.append(text(38, 116, "FIVE LABELS. ONE STATUS IN THREE LINES.", "Archivo Black", 31, PAPER, ls=-1))
    labels = (("needs-pm", PINK, "a decision or an answer from the PM"),
              ("blocked", RED, "the card can't move: say by what"),
              ("ask-client", MUST, "an answer from the client is needed"),
              ("new-request", SKY, "the client asked for something new"),
              ("risk", ORANGE, "something could go wrong"))
    for i, (n, col, when) in enumerate(labels):
        y = 160 + i * 62
        w = round(tw(n, "Space Mono Bold", 17) + 32)
        b.append(f'<rect x="44" y="{y+5}" width="{w}" height="40" rx="5" fill="rgba(0,0,0,0.55)"/>'
                 f'<rect x="40" y="{y}" width="{w}" height="40" rx="5" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                 + text(56, y + 27, n, "Space Mono Bold", 17, INK))
        b.append(text(240, y + 26, when, "Space Mono", 15, P85))
    b.append(text(40, 486, "Italian names match too: serve-pm · bloccato · chiedere-al-cliente · nuova-richiesta · rischio",
                  "Space Mono", 13, P60))
    # the status comment
    sx, sw = 760, 400
    c = coal_card(sx, 160, sw, 250, SH_TEAL, 1.0)
    c += text(sx + 20, 196, "STATUS, AS A COMMENT", "Space Mono Bold", 13, TEAL, ls=2)
    for i, (k, v) in enumerate((("Done:", "query read"), ("Next:", "a test export"), ("Blocked by:", "test env access"))):
        y = 244 + i * 42
        c += text(sx + 20, y, k, "Space Mono Bold", 17, MUST) + text(sx + 20 + tw(k + " ", "Space Mono Bold", 17), y, v, "Space Mono", 17, PAPER)
    c += text(sx + 20, 384, "one look, and the PM knows", "Space Mono", 13, P60)
    b.append(c + "</g>")
    b.append(sticker(sx + 10, 432, "THE PM SEES ONLY WHAT'S WRITTEN", size=14, rot=-1.4, h=34))
    return frame(W, H, "".join(b), "The team pact: five labels and a status in three lines",
                 "needs-pm: a decision or an answer from the PM. blocked: the card can't move, say by what. ask-client: an "
                 "answer from the client is needed. new-request: the client asked for something new. risk: something could go "
                 "wrong. Italian names match too. Status as a comment: Done, Next, Blocked by.")

# ---------- process check ----------
def process_check():
    W, H = 1200, 470
    b = [label_pill(40, 34, "◆ THE CHECK")]
    b.append(text(38, 116, "ONLY THE EXCEPTIONS. WITH LINKS.", "Archivo Black", 31, PAPER, ls=-1))
    tx, tw_ = 40, 760
    c = coal_card(tx, 156, tw_, 230, SH_PINK, -0.6)
    for h, dx in (("card", 0), ("list", 300), ("rule", 420)):
        c += text(tx + 20 + dx, 192, h, "Space Mono Bold", 12, P60, ls=1)
    c += f'<line x1="{tx+18}" y1="{200}" x2="{tx+tw_-18}" y2="200" stroke="{P30}" stroke-width="2"/>'
    for i, (card, lst, rule) in enumerate((("Filter the export by date", "To Do", "1 · no criteria"),
                                           ("Add returns to the export", "To Do", "2 · no description"),
                                           ("Export orders to Excel", "Doing", "5 · overdue since 25 Nov"))):
        y = 236 + i * 40
        c += (text(tx + 20, y, card, "Space Mono Bold", 15, PAPER)
              + f'<line x1="{tx+20}" y1="{y+5}" x2="{tx + 20 + tw(card, "Space Mono Bold", 15)}" y2="{y+5}" stroke="{TEAL}" stroke-width="2"/>'
              + text(tx + 320, y, lst, "Space Mono", 15, P85) + text(tx + 440, y, rule, "Space Mono", 15, PINK))
    c += text(tx + 20, 364, "The other 2 cards are fine.", "Space Mono", 14, P60)
    b.append(c + "</g>")
    rx = 840
    b.append(text(rx, 176, "THE RULES", "Space Mono Bold", 13, P60, ls=3))
    for i, r in enumerate(("1 · every card has criteria", "2 · every card says what and why", "3 · blocked says by what",
                           "4 · needs-pm doesn't sit", "5 · due dates met or moved", "6 · new requests get seen",
                           "7 · labels are the pact's")):
        b.append(text(rx, 210 + i * 26, r, "Space Mono", 14, P85))
    b.append(sticker(rx, 410, "READ-ONLY · FIXES NOTHING", size=14, rot=-1.2, h=34))
    return frame(W, H, "".join(b), "The process check: only the exceptions, with links",
                 "A table of the cards that break a rule: Filter the export by date, no criteria; Add returns to the export, "
                 "no description; Export orders to Excel, overdue since 25 November. The other cards are fine. Seven rules, "
                 "read-only, fixes nothing.")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn in (("hero-banner-zine.svg", hero), ("preview-first.svg", preview_first),
                     ("the-pact.svg", the_pact), ("process-check.svg", process_check)):
        svg = fn()
        open(f"{out}/{name}", "w", encoding="utf-8").write(svg)
        print(name, len(svg.encode()), "bytes")
