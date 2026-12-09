"""Draws docs/clean-layout.svg: a tidier breadboard layout for the same pins (no code changes).
Usage (from the repo root): python3 docs/make_clean_layout.py docs/clean-layout.svg"""
import sys
RED, BLUE, GREEN, BLACK, GREY, ORANGE = "#e03131", "#3b5bdb", "#2f9e44", "#212529", "#adb5bd", "#f08c00"
FONT = "Segoe UI, Roboto, Helvetica, Arial, sans-serif"
# breadboard column -> (matrix leg, UNO pin, '+' or '-')
LINES = {5: (1, "D13", "+"), 6: (2, "D12", "-"), 7: (3, "D11", "-"), 8: (4, "D10", "+"),
         9: (5, "D9", "-"), 10: (6, "D8", "+"), 11: (7, "D7", "-"), 12: (8, "D6", "-"),
         13: (9, "D5", "+"), 14: (10, "D4", "+"), 15: (11, "A0", "-"), 16: (12, "D2", "-"),
         17: (13, "A1", "+"), 18: (14, "D0", "-"), 19: (15, "A5", "+"), 20: (16, "A4", "+")}
P = 28
def col(c): return 120 + (c - 1) * P
ROWY = {"A": 410, "B": 434, "C": 458, "D": 482, "E": 506, "F": 558, "G": 582, "H": 606, "I": 630, "J": 654}
RAIL_TOP = (362, 378); RAIL_BOT = (690, 706)
UNO_TOP, UNO_BOT = 812, 982
HDR_TOP, HDR_BOT = 830, 964

o = []
def a(s): o.append(s)
def t(x, y, s, size=13, fill=BLACK, anchor="start", weight="normal"):
    a(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def th(x, y, s, size=11, fill=BLACK, anchor="middle", weight="bold"):
    a(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" stroke="#f1f3f5" stroke-width="4" paint-order="stroke">{s}</text>')
def line(x1, y1, x2, y2, c, w=2.5, extra=""):
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>')
def path(d, c, w=2.5):
    a(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def dot(x, y, c, r=5): a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def pill(cx, cy, label, color, w=34):
    a(f'<rect x="{cx-w/2}" y="{cy-9}" width="{w}" height="18" rx="9" fill="{color}"/>')
    t(cx, cy + 4, label, 11, "#fff", "middle", "bold")

W, H = 1480, 1090
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">')
a(f'<rect width="{W}" height="{H}" fill="#fbfaf7"/>')
t(30, 44, "Clean v2 layout: same parts, same pins, no code changes", 24, weight="bold")
t(30, 68, "Top view, not to scale. Every UNO wire drops straight down in header order; the analog and button wires travel as one bundle.", 14, "#555")

# ---------- breadboard ----------
a(f'<rect x="{col(1)-30}" y="345" width="{col(30)-col(1)+60}" height="402" rx="8" fill="#f1f3f5" stroke="#ced4da"/>')
a(f'<rect x="{col(1)-30}" y="518" width="{col(30)-col(1)+60}" height="28" fill="#e9ecef"/>')
for y, lab, c in [(RAIL_TOP[0], "−", BLUE), (RAIL_TOP[1], "+", RED), (RAIL_BOT[0], "−", BLUE), (RAIL_BOT[1], "+", RED)]:
    line(col(1) - 12, y + (8 if lab == "+" else -8), col(30) + 12, y + (8 if lab == "+" else -8), c, 1.2)
    t(col(1) - 20, y + 4, lab, 13, c, "middle", "bold")
    for cc in range(1, 31):
        a(f'<rect x="{col(cc)-2.5}" y="{y-2.5}" width="5" height="5" fill="#ced4da"/>')
for r, y in ROWY.items():
    t(col(1) - 20, y + 4, r, 11, "#868e96", "middle")
    for cc in range(1, 31):
        a(f'<rect x="{col(cc)-2.5}" y="{y-2.5}" width="5" height="5" fill="{GREY}"/>')

# ---------- matrix ----------
mx1, mx2 = col(5) - 18, col(12) + 18
a(f'<rect x="{mx1}" y="196" width="{mx2-mx1}" height="146" rx="6" fill="#1a1b1e"/>')
for j in range(5):
    for i in range(8):
        a(f'<circle cx="{col(5+i)}" cy="{214 + j*27}" r="9" fill="#3b1a1a" stroke="#5c2626"/>')
t((mx1 + mx2) / 2, 190, "", 1)
for i in range(8):                       # legs 1..8 into row A, columns 5..12
    x = col(5 + i)
    line(x, 342, x, ROWY["A"], "#868e96", 3)
    dot(x, ROWY["A"], "#495057", 4.5)
t(mx1 - 8, 400, "legs 1–8", 11, "#495057", "end", "bold")
# legs 16..9 on the far edge, clip-on female jumpers, nested ribbon to row C of columns 13..20
for i in range(8):
    leg = 9 + i
    xl = col(12 - i)                     # leg 9 above column 12 ... leg 16 above column 5
    xc = col(13 + i)
    _, pin, kind = LINES[13 + i]
    c = RED if kind == "+" else BLUE
    line(xl, 196, xl, 184, "#868e96", 3)
    a(f'<rect x="{xl-6}" y="160" width="12" height="24" rx="2" fill="#111"/>')
    y = 150 - i * 8
    path(f"M{xl} 160 L{xl} {y} L{xc} {y} L{xc} {ROWY['C']}", c, 2.2)
    dot(xc, ROWY["C"], c, 4.5)
t(mx1 - 8, 176, "legs 16–9 (clip-on wires,", 11, "#495057", "end", "bold")
t(mx1 - 8, 190, "kept together as a ribbon)", 11, "#495057", "end", "bold")

# ---------- resistors across the gap, UNO wires ----------
def resistor(x):
    line(x, ROWY["E"], x, ROWY["F"], "#8a6d3b", 2)
    a(f'<rect x="{x-6}" y="{ROWY["E"]+12}" width="12" height="28" rx="5" fill="#f1dfc0" stroke="#a07d4a"/>')
    for k, b in enumerate(["#e03131", "#e03131", "#8b4513"]):
        a(f'<rect x="{x-6}" y="{ROWY["E"]+17+7*k}" width="12" height="3" fill="{b}"/>')
    dot(x, ROWY["E"], "#8a6d3b", 3.5); dot(x, ROWY["F"], "#8a6d3b", 3.5)

BUNDLE = []                               # (start x, start y, colour, label, pin column on analog header)
ANALOG_COL = {"A0": 15, "A1": 16, "A2": 17, "A3": 18, "A4": 19, "A5": 20}
for cc, (leg, pin, kind) in LINES.items():
    x = col(cc)
    if kind == "+":
        resistor(x); y0, c = ROWY["J"], RED
    else:
        y0, c = ROWY["E"], BLUE
    dot(x, y0, c, 4)
    if pin.startswith("D"):
        line(x, y0, x, HDR_TOP, c)
    else:
        BUNDLE.append((x, y0, c, pin))

# ---------- buttons across the gap ----------
def button(c1, c2, pin):
    x1, x2 = col(c1), col(c2)
    a(f'<rect x="{x1-10}" y="{ROWY["E"]-10}" width="{x2-x1+20}" height="{ROWY["F"]-ROWY["E"]+20}" rx="4" fill="#495057"/>')
    a(f'<circle cx="{(x1+x2)/2}" cy="{(ROWY["E"]+ROWY["F"])/2}" r="11" fill="#212529" stroke="#868e96"/>')
    for x in (x1, x2):
        for y in (ROWY["E"], ROWY["F"]):
            dot(x, y, "#ced4da", 3)
    dot(x1, ROWY["E"], GREEN, 4); dot(x2, ROWY["F"], BLACK, 4)
    # GND leg: J of column c2 straight down to the bottom - rail
    line(x2, ROWY["J"], x2, RAIL_BOT[0], BLACK); dot(x2, ROWY["J"], BLACK, 4); dot(x2, RAIL_BOT[0], BLACK, 4)
    # signal: from row B of column c1, step left, then down into the bundle
    dot(x1, ROWY["B"], GREEN, 4)
    BUNDLE.append((x1, ROWY["B"], GREEN, pin))
    th((x1 + x2) / 2, ROWY["H"] + 4, "turn left" if pin == "A3" else "turn right", 12, "#343a40")
button(23, 25, "A3")
button(27, 29, "A2")

# GND: bottom - rail (column 4) straight down to the UNO's GND next to D13
line(col(4), RAIL_BOT[0], col(4), HDR_TOP, BLACK); dot(col(4), RAIL_BOT[0], BLACK, 4)

# ---------- the bundle ----------
# lanes above the tie are ordered by source column, lanes below it by analog pin, so nothing crosses
# outside the tied part (inside a bundle the order doesn't matter)
top = sorted(BUNDLE, key=lambda b: -b[0])
bot = sorted(BUNDLE, key=lambda b: -ANALOG_COL[b[3]])
for k, (x, y0, c, pin) in enumerate(top):
    k2 = bot.index((x, y0, c, pin))
    yl = 760 + k * 7                      # lane below the board
    xr1, xr2 = 1000 + k * 7, 1000 + k2 * 7
    yb = 1010 + k2 * 7                    # lane under the UNO
    xp = col(ANALOG_COL[pin])
    start = f"M{x} {y0} L{x-12} {y0} L{x-12} {yl}" if c == GREEN else f"M{x} {y0} L{x} {yl}"
    path(f"{start} L{xr1} {yl} L{xr1} 870 L{xr2} 910 L{xr2} {yb} L{xp} {yb} L{xp} {HDR_BOT}", c, 2.2)
a(f'<rect x="992" y="864" width="{7*len(BUNDLE)+10}" height="52" rx="6" fill="#495057"/>')
for yy in (874, 904):
    a(f'<rect x="988" y="{yy-3}" width="{7*len(BUNDLE)+18}" height="6" rx="2" fill="#212529"/>')
t(1000 + 7 * len(BUNDLE) + 16, 885, "bundle,", 11, "#495057")
t(1000 + 7 * len(BUNDLE) + 16, 900, "tied", 11, "#495057")


# column ruler under the board
for cc in range(1, 31):
    th(col(cc), 740, str(cc), 9.5, "#495057")

# ---------- UNO ----------
a(f'<rect x="{col(1)}" y="{UNO_TOP}" width="{col(22)-col(1)}" height="{UNO_BOT-UNO_TOP}" rx="12" fill="#1c7ed6" stroke="#1864ab" stroke-width="2"/>')
a(f'<rect x="{col(1)-24}" y="{UNO_TOP+30}" width="40" height="52" rx="4" fill="#ced4da" stroke="#868e96"/>')
t((col(1) + col(22)) / 2 + 40, 900, "Arduino UNO", 22, "#fff", "middle", "bold")
t((col(1) + col(22)) / 2 + 40, 922, "taped to the same base as the breadboard", 12, "#e7f5ff", "middle")
def upin(x, y, name, color, label_below):
    if name in ("D3", "D1"):
        a(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="2" fill="{GREY}"/>')
        path(f"M{x-4} {y-4} L{x+4} {y+4} M{x+4} {y-4} L{x-4} {y+4}", BLACK, 2)
    else:
        a(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="2" fill="{color}" stroke="#fff" stroke-width="1.5"/>')
    t(x, y + (20 if label_below else -12), name, 9.5, "#fff", "middle", "bold")
upin(col(4), HDR_TOP, "GND", BLACK, True)
for i, name in enumerate(["D13", "D12", "D11", "D10", "D9", "D8", "D7", "D6", "D5", "D4", "D3", "D2", "D1", "D0"]):
    cc = 5 + i
    kind = LINES[cc][2] if cc in LINES and LINES[cc][1] == name else None
    upin(col(cc), HDR_TOP, name, RED if kind == "+" else BLUE if kind == "-" else "#343a40", True)
for name, cc in ANALOG_COL.items():
    kind = next((v[2] for v in LINES.values() if v[1] == name), None)
    upin(col(cc), HDR_BOT, name, RED if kind == "+" else BLUE if kind == "-" else GREEN, False)

# ---------- right panel ----------
rx = 1110
t(rx, 120, "Build order", 18, weight="bold")
steps = [
    ("1", "Tape the UNO and the breadboard to one base", "(cardboard is fine). Nothing slides any more."),
    ("2", "Matrix legs 1–8 into A5–A12, like now.", ""),
    ("3", "Clip-on wires (legs 9–16) into row C,", "columns 13–20, in leg order. Keep the ribbon."),
    ("4", "8 resistors flat across the middle gap,", "E → F, in columns 5 8 10 13 14 17 19 20."),
    ("5", "Digital wires straight down, in header order:", "+ lines from row J, − lines from row E."),
    ("6", "Buttons across the gap at columns 23–25 and", "27–29. Short black wire from J25 / J29 to the − rail."),
    ("7", "One black wire: − rail → UNO GND next to D13.", "(If that socket is dead, use a GND on the power header.)"),
    ("8", "A0 A1 A4 A5 + both button wires go round the", "UNO's side as one bundle. Tie it together."),
    ("9", "Upload tools/wiring_check → want 64 / 64.", "Then upload snake.ino. No code changes."),
]
y = 152
for n, l1, l2 in steps:
    a(f'<circle cx="{rx+10}" cy="{y-5}" r="10" fill="{ORANGE}"/>'); t(rx + 10, y - 1, n, 11, "#fff", "middle", "bold")
    t(rx + 28, y, l1, 13, "#343a40")
    if l2: t(rx + 28, y + 18, l2, 13, "#555")
    y += 48
y += 10
t(rx, y, "Wire colours (if you have them)", 15, weight="bold"); y += 24
for c, s in [(RED, "warm (red / orange / yellow): + lines"), (BLUE, "cool (blue / green / purple): − lines"),
             (BLACK, "black: GND"), (GREEN, "one extra colour (e.g. white): buttons")]:
    a(f'<rect x="{rx}" y="{y-11}" width="14" height="14" rx="3" fill="{c}"/>'); t(rx + 22, y, s, 13, "#343a40"); y += 22
y += 14
t(rx, y, "Why it's cleaner", 15, weight="bold"); y += 22
for s in ["Wires are short, straight and in order.", "Resistors sit flat, so legs can't touch.",
          "One ground rail instead of two long wires.", "Fixed base: the matrix can't slide."]:
    t(rx, y, "• " + s, 13, "#343a40"); y += 20
a('</svg>')
open(sys.argv[1], "w").write("\n".join(o) + "\n")
