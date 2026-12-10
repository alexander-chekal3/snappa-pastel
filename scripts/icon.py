"""Draws the Snappa Pastel icon: a tuxedo cat on a pastel purple tile.

Usage: python3 scripts/icon.py images/icon.svg   (then export a 256x256 PNG to images/icon.png)
"""
import sys

out_html = sys.argv[1]

bg, fg = "#1a1a1a", "#d0d6f0"
red, orange, yellow, green = "#ff9eab", "#f8b080", "#e9d299", "#a4e09c"
cyan, blue, purple = "#90dcd0", "#94c0ff", "#c4b5ff"
cat = bg  # the cat is the theme's own background colour

def tri(pts):
    return "M" + " L".join(f"{x},{y}" for x, y in pts) + " Z"

ear_l = [(52, 136), (62, 44), (120, 98)]
ear_r = [(256 - x, y) for x, y in ear_l]
in_l = [(68, 64), (61, 104), (100, 86)]
in_r = [(256 - x, y) for x, y in in_l]

parts = []
parts.append(f'<rect x="8" y="8" width="240" height="240" rx="56" fill="{purple}"/>')
# head
for e in (ear_l, ear_r):
    parts.append(f'<path d="{tri(e)}" fill="{cat}" stroke="{cat}" stroke-width="18" stroke-linejoin="round"/>')
parts.append(f'<ellipse cx="128" cy="160" rx="88" ry="68" fill="{cat}"/>')
# tuxedo markings: blaze between the eyes, muzzle and chin, clipped to the head
white = "#f3f1f9"
head_clip = ('<clipPath id="head">'
             + "".join(f'<path d="{tri(e)}" stroke="#000" stroke-width="18" stroke-linejoin="round"/>' for e in (ear_l, ear_r))
             + '<ellipse cx="128" cy="160" rx="88" ry="68"/></clipPath>')
parts.insert(0, f"<defs>{head_clip}</defs>")
parts.append('<g clip-path="url(#head)">'
             f'<path d="M121,112 Q128,106 135,112 L146,168 L110,168 Z" fill="{white}" stroke="{white}" stroke-width="6" stroke-linejoin="round"/>'
             f'<circle cx="110" cy="188" r="27" fill="{white}"/>'
             f'<circle cx="146" cy="188" r="27" fill="{white}"/>'
             f'<ellipse cx="128" cy="210" rx="32" ry="24" fill="{white}"/>'
             '</g>')
# inner ears
for e in (in_l, in_r):
    parts.append(f'<path d="{tri(e)}" fill="{red}" stroke="{red}" stroke-width="8" stroke-linejoin="round"/>')
# eyes: odd-eyed, green + blue
for cx, col in ((96, green), (160, blue)):
    parts.append(f'<ellipse cx="{cx}" cy="150" rx="19" ry="22" fill="{col}"/>')
    parts.append(f'<ellipse cx="{cx}" cy="151" rx="6.5" ry="15" fill="{cat}"/>')
    parts.append(f'<circle cx="{cx+7}" cy="141" r="4.5" fill="#ffffff"/>')
# nose + mouth
parts.append(f'<path d="M117,176 L139,176 L128,187 Z" fill="{red}" stroke="{red}" stroke-width="6" stroke-linejoin="round"/>')
parts.append(f'<path d="M128,188 v5 M128,193 q-8,9 -17,2 M128,193 q8,9 17,2" fill="none" stroke="{cat}" stroke-width="4" stroke-linecap="round"/>')
# whiskers start at the white muzzle edge so the colours sit on black
wl = [((84, 180), (46, 170), cyan), ((83, 189), (44, 189), yellow), ((84, 198), (48, 208), orange)]
for (x0, y0), (x1, y1), c in wl:
    parts.append(f'<path d="M{x0},{y0} L{x1},{y1}" stroke="{c}" stroke-width="5" stroke-linecap="round"/>')
    parts.append(f'<path d="M{256-x0},{y0} L{256-x1},{y1}" stroke="{c}" stroke-width="5" stroke-linecap="round"/>')

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">'
       + "".join(parts) + "</svg>")
with open(out_html, "w") as f:
    if out_html.endswith(".svg"):
        f.write(svg + "\n")
    else:
        f.write(f"<!doctype html><html><head><style>html,body{{margin:0;background:transparent}}</style></head><body>{svg}</body></html>")
print("ok")
