#!/usr/bin/env python3
"""Workshop-and-pipeline pixel banner for Awesome Craft Salesforce. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "L": ["100", "100", "100", "100", "111"],
    "O": ["010", "101", "101", "101", "010"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""

# Indigo night workshop (original palette, not a product colourway)
wall = ["#0b1020", "#101628", "#161c32", "#1c2240", "#22284a", "#282e54", "#2e345e"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
# floor
r(0, 28, W, 6, "#0a0e1a")
r(0, 28, W, 1, "#3b2a4a")

# Title: CRAFT SALESFORCE
title = "CRAFT SALESFORCE"
tx, ty = 18, 2


def glyph(ch, x, y, col="#eef2ff"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#eef2ff")

# Status LEDs under the title
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#93c5fd", "#c4b5fd", "#fde68a", "#6ee7b7"][i % 4]
    r(x, 8, 1, 1, col, cls)

# Workbench
r(2, 26, 96, 2, "#312e4a")
r(2, 28, 96, 5, "#1a1730")
r(2, 28, 96, 1, "#4c4670")

# Left: a kanban / pipeline board of deal cards (not a product logo)
r(4, 12, 22, 14, "#141228")
r(4, 12, 22, 1, "#93c5fd")
# three columns
r(6, 14, 5, 10, "#1e1a36")
r(12, 14, 5, 10, "#1e1a36")
r(18, 14, 5, 10, "#1e1a36")
# cards
r(7, 15, 3, 2, "#312e81", "pulse")
r(7, 18, 3, 2, "#1e3a5f")
r(13, 15, 3, 2, "#5b21b6", "glow")
r(13, 18, 3, 2, "#312e81")
r(13, 21, 3, 2, "#1e3a5f")
r(19, 15, 3, 2, "#6ee7b7", "glow2")
r(19, 18, 3, 2, "#065f46")

# Centre: CLI terminal + a small org box
r(30, 12, 30, 14, "#0b1020")
r(30, 12, 30, 1, "#c4b5fd")
r(30, 12, 1, 14, "#312e4a")
r(59, 12, 1, 14, "#312e4a")
r(30, 25, 30, 1, "#312e4a")
# prompt lines
r(33, 15, 2, 1, "#6ee7b7", "led")
r(36, 15, 16, 1, "#93c5fd")
r(33, 17, 2, 1, "#6ee7b7", "led2")
r(36, 17, 12, 1, "#c4b5fd")
r(33, 19, 2, 1, "#fde68a")
r(36, 19, 18, 1, "#a5b4fc")
r(33, 21, 8, 1, "#6ee7b7", "led3")
r(42, 21, 10, 1, "#64748b")
r(33, 23, 4, 1, "#64748b")

# Right: a record grid and a couple of linked nodes
r(64, 12, 32, 10, "#12101c")
r(64, 12, 32, 1, "#93c5fd")
# header
r(66, 14, 6, 1, "#93c5fd", "led")
r(74, 14, 8, 1, "#c4b5fd", "led2")
r(84, 14, 8, 1, "#6ee7b7", "led3")
# rows
for i, y in enumerate((16, 18, 20)):
    r(66, y, 26, 1, "#1e1a36" if i % 2 == 0 else "#16122c")
    r(67, y, 4 if i != 2 else 6, 1, "#818cf8" if i < 2 else "#64748b")

# org box on the bench
r(70, 23, 14, 3, "#1e1a36")
r(70, 23, 14, 1, "#fde68a")
r(72, 24, 3, 1, "#6ee7b7", "glow")
r(76, 24, 6, 1, "#93c5fd")

# Status bar
out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#c4b5fd">'
    f"&gt; scratch org ready, tests 128/128"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-salesforce.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
