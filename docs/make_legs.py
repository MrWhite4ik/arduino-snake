"""Draws docs/matrix-legs.svg. Usage (from the repo root): python3 docs/make_legs.py docs/matrix-legs.svg"""
import sys
RED, BLUE, GREEN, ORANGE, BLACK = "#e03131", "#3b5bdb", "#2f9e44", "#f08c00", "#212529"
FONT = "Segoe UI, Roboto, Helvetica, Arial, sans-serif"
LEG = {1: "D13", 2: "D12", 3: "D11", 4: "D10", 5: "D9", 6: "D8", 7: "D7", 8: "D6",
       9: "D5", 10: "D4", 11: "A0", 12: "D2", 13: "A1", 14: "D0", 15: "A5", 16: "A4"}
PLUS = {"A1", "D4", "A5", "D5", "D10", "A4", "D8", "D13"}
o = []
def a(s): o.append(s)
def t(x, y, s, size=13, fill=BLACK, anchor="start", weight="normal"):
    a(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def pill(cx, cy, label, color, w=42):
    a(f'<rect x="{cx-w/2}" y="{cy-11}" width="{w}" height="22" rx="11" fill="{color}"/>')
    t(cx, cy + 4.5, label, 12, "#fff", "middle", "bold")
def resistor(x, y1, y2, color):   # vertical wire with a resistor in the middle
    m = (y1 + y2) / 2
    a(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{color}" stroke-width="2.5"/>')
    a(f'<rect x="{x-6}" y="{m-18}" width="12" height="36" rx="5" fill="#f1dfc0" stroke="#a07d4a"/>')
    for k, b in enumerate(["#e03131", "#e03131", "#8b4513"]):
        a(f'<rect x="{x-6}" y="{m-11+8*k}" width="12" height="3.5" fill="{b}"/>')

W, H = 1220, 960
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">')
a(f'<rect width="{W}" height="{H}" fill="#fbfaf7"/>')
t(30, 46, "Matrix legs → UNO pins (our 1588BS build)", 24, weight="bold")
t(30, 72, "Looking down at the matrix from the top. Checked wire by wire on the real board.", 14, "#555")

step, x0 = 52, 200            # leg spacing, x of the leftmost leg column
xs = [x0 + step * i for i in range(8)]
# ---- top edge: legs 16..9, female jumpers, off the breadboard ----
t(30, 118, "Off the breadboard: female jumper wires clipped onto the legs (the side with “1588BS” printed on it)", 14, "#343a40", weight="bold")
for i, x in enumerate(xs):
    leg = 16 - i
    pin = LEG[leg]
    col = RED if pin in PLUS else BLUE
    pill(x, 150, pin, col)
    if pin in PLUS:
        resistor(x, 161, 232, col)
    else:
        a(f'<line x1="{x}" y1="161" x2="{x}" y2="232" stroke="{col}" stroke-width="2.5"/>')
    a(f'<rect x="{x-8}" y="232" width="16" height="30" rx="2" fill="#111"/>')        # female jumper housing
    a(f'<line x1="{x}" y1="262" x2="{x}" y2="282" stroke="#868e96" stroke-width="3"/>')
    t(x, 300, str(leg), 14, BLACK, "middle", "bold")
# ---- matrix body ----
mx, my, mw, mh = x0 - 84, 308, step * 7 + 168, 300
a(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="8" fill="#1a1b1e"/>')
for j in range(8):
    for i in range(8):
        a(f'<circle cx="{mx + 26 + i*(mw-52)/7}" cy="{my + 22 + j*(mh-44)/7}" r="10" fill="#3b1a1a" stroke="#5c2626"/>')
t(mx + mw/2, my + mh/2 + 5, "1588BS (seen from the top)", 13, "#adb5bd", "middle", "bold")
# ---- bottom edge: legs 1..8 into breadboard row A, columns 5..12 ----
by = 640
a(f'<rect x="{x0 - 2*step - 50}" y="{by - 14}" width="{11*step + 100}" height="166" rx="8" fill="#f1f3f5" stroke="#ced4da"/>')
for i, x in enumerate(xs):
    leg = i + 1
    t(x, by - 18 + 0, "", 1)
    a(f'<line x1="{x}" y1="{my+mh}" x2="{x}" y2="{by+8}" stroke="#868e96" stroke-width="3"/>')
    t(x - 14, my + mh + 22, str(leg), 14, GREEN if leg == 1 else BLACK, "middle", "bold")
for r, name in enumerate("ABCDE"):
    y = by + 8 + r * 26
    t(x0 - 2*step - 32, y + 4, name, 12, "#868e96", "middle")
    for c in (-2, -1, 8, 9):
        a(f'<rect x="{x0 + c*step - 3}" y="{y-3}" width="6" height="6" fill="#adb5bd"/>')
    for c in range(9):
        cx = x0 - step + c * step if c else None
    for i, x in enumerate(xs):
        if r == 0:
            a(f'<circle cx="{x}" cy="{y}" r="7" fill="{GREEN if i == 0 else "#495057"}"/>')
        else:
            a(f'<rect x="{x-3}" y="{y-3}" width="6" height="6" fill="#adb5bd"/>')
t(x0 - 2*step - 32, by + 140, "col", 11, "#868e96", "middle")
for c in (-2, -1, 8, 9):
    t(x0 + c*step, by + 140, str(5 + c), 12, "#adb5bd", "middle")
for i, x in enumerate(xs):
    t(x, by + 140, str(5 + i), 12, "#495057", "middle", "bold")
# wires from row E down to the UNO pins
for i, x in enumerate(xs):
    pin = LEG[i + 1]
    col = RED if pin in PLUS else BLUE
    if pin in PLUS:
        resistor(x, by + 152, by + 238, col)
    else:
        a(f'<line x1="{x}" y1="{by+152}" x2="{x}" y2="{by+238}" stroke="{col}" stroke-width="2.5"/>')
    pill(x, by + 250, pin, col)
t(x0 - 26, by + 288, "Legs 1–8 in breadboard row A, columns 5–12 (leg 1 = A5). The legs sit in the middle of the matrix edge, so the matrix overhangs both sides.", 13, "#343a40", weight="bold")

# ---- right panel ----
rx = 760
t(rx, 340, "Legend", 16, weight="bold")
a(f'<rect x="{rx}" y="354" width="16" height="16" rx="3" fill="{RED}"/>'); t(rx + 26, 367, "+ leg: goes through a 220 Ω resistor", 13, "#343a40")
a(f'<rect x="{rx}" y="380" width="16" height="16" rx="3" fill="{BLUE}"/>'); t(rx + 26, 393, "− leg: plain wire, no resistor", 13, "#343a40")
t(rx, 440, "How the legs are numbered", 16, weight="bold")
for k, line in enumerate([
    "Legs 1–8: the edge that goes into the",
    "breadboard, left → right.",
    "Legs 9–16: the opposite edge (the side with",
    "“1588BS” printed on it), right → left.",
    "So leg 16 sits straight across from leg 1.",
]):
    t(rx, 468 + 22 * k, line, 13, "#343a40")
t(rx, 600, "Different matrix?", 14, ORANGE, weight="bold")
t(rx, 622, "Its legs may be in another order.", 13, "#555")
t(rx, 644, "Check its datasheet and test with", 13, "#555")
t(rx, 666, "tools/wiring_check before playing.", 13, "#555")
a('</svg>')
open(sys.argv[1], "w").write("\n".join(o) + "\n")
