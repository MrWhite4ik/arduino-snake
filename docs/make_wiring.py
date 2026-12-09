"""Generates docs/wiring.svg for arduino-snake. Usage (from the repo root): python3 docs/make_wiring.py docs/wiring.svg"""
import sys

RED, BLUE, GREEN, BLACK, GREY = "#e03131", "#3b5bdb", "#2f9e44", "#212529", "#adb5bd"
COLS = ["A1", "D4", "A5", "D5", "D10", "A4", "D8", "D13"]   # + lines, left -> right
ROWS = ["D9", "A0", "D2", "D12", "D0", "D11", "D7", "D6"]   # - lines, top -> bottom
ROLE = {**{p: RED for p in COLS}, **{p: BLUE for p in ROWS}, "A3": GREEN, "A2": GREEN}
DEAD = {"D3", "D1"}
FONT = "Segoe UI, Roboto, Helvetica, Arial, sans-serif"

out = []
def a(s): out.append(s)
def text(x, y, s, size=12, fill=BLACK, anchor="start", weight="normal"):
    a(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def pill(cx, cy, label, color, w=40):
    a(f'<rect x="{cx - w/2}" y="{cy - 11}" width="{w}" height="22" rx="11" fill="{color}"/>')
    text(cx, cy + 4.5, label, 12, "#fff", "middle", "bold")

W, H = 1000, 800
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">')
a('<defs><filter id="glow" x="-80%" y="-80%" width="260%" height="260%">'
  '<feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
a(f'<rect width="{W}" height="{H}" rx="16" fill="#fbfaf7"/>')

text(40, 52, "Arduino Snake: wiring diagram", 26, BLACK, weight="bold")
text(40, 78, "Same name = connect with one jumper wire. Human friendly? No. Works? Yes :D", 14, "#555")

# ---------- Arduino UNO ----------
a('<rect x="22" y="130" width="46" height="58" rx="4" fill="#ced4da" stroke="#868e96"/>')   # USB jack
a('<rect x="26" y="262" width="40" height="46" rx="4" fill="#343a40"/>')                     # power jack
a('<rect x="40" y="100" width="440" height="240" rx="14" fill="#1c7ed6" stroke="#1864ab" stroke-width="2"/>')
text(260, 222, "Arduino UNO", 24, "#fff", "middle", "bold")
text(260, 244, "USB cable goes to your computer", 12, "#e7f5ff", "middle")

def pin(cx, cy, name, label_y):
    color = ROLE.get(name)
    if name in DEAD:
        a(f'<rect x="{cx-8}" y="{cy-8}" width="16" height="16" rx="2" fill="{GREY}" stroke="#495057"/>')
        a(f'<path d="M{cx-5} {cy-5} L{cx+5} {cy+5} M{cx+5} {cy-5} L{cx-5} {cy+5}" stroke="{BLACK}" stroke-width="2"/>')
    elif color:
        a(f'<rect x="{cx-8}" y="{cy-8}" width="16" height="16" rx="2" fill="{color}" stroke="#fff" stroke-width="2"/>')
    else:
        a(f'<rect x="{cx-8}" y="{cy-8}" width="16" height="16" rx="2" fill="#343a40"/>')
    text(cx, label_y, name, 10, "#fff", "middle", "bold" if (color or name in DEAD) else "normal")

top = ["GND", "D13", "D12", "D11", "D10", "D9", "D8"] + ["D7", "D6", "D5", "D4", "D3", "D2", "D1", "D0"]
for i, name in enumerate(top):
    cx = 110 + 24 * i + (12 if i >= 7 else 0)
    pin(cx, 118, name, 144)
power = ["IO", "RST", "3V3", "5V", "GND", "GND", "VIN"]
for i, name in enumerate(power):
    cx = 150 + 24 * i
    if name == "GND" and i in (4, 5):
        a(f'<rect x="{cx-8}" y="310" width="16" height="16" rx="2" fill="{BLACK}" stroke="#fff" stroke-width="2"/>')
        text(cx, 302, name, 10, "#fff", "middle", "bold")
    else:
        pin(cx, 318, name, 302)
for i, name in enumerate(["A0", "A1", "A2", "A3", "A4", "A5"]):
    pin(340 + 24 * i, 318, name, 302)

# ---------- legend ----------
legend = [
    (RED, "+ line: goes to a matrix column, through a 220 Ω resistor"),
    (BLUE, "− line: goes to a matrix row, plain wire (no resistor)"),
    (GREEN, "button pin"),
    (BLACK, "GND (ground), on the power header"),
    ("dead", "D3 and D1: broken sockets on our clone, so we skipped them"),
]
for i, (c, label) in enumerate(legend):
    y = 384 + 26 * i
    if c == "dead":
        a(f'<rect x="40" y="{y-12}" width="16" height="16" rx="2" fill="{GREY}" stroke="#495057"/>')
        a(f'<path d="M43 {y-9} L53 {y+1} M53 {y-9} L43 {y+1}" stroke="{BLACK}" stroke-width="2"/>')
    else:
        a(f'<rect x="40" y="{y-12}" width="16" height="16" rx="2" fill="{c}"/>')
    text(66, y, label, 13, "#343a40")

# ---------- buttons ----------
text(40, 548, "Buttons", 16, BLACK, weight="bold")
for i, (p, what) in enumerate([("A3", "turn left"), ("A2", "turn right")]):
    y = 586 + 56 * i
    pill(60, y, p, GREEN)
    a(f'<line x1="80" y1="{y}" x2="140" y2="{y}" stroke="{GREEN}" stroke-width="2.5"/>')
    a(f'<circle cx="144" cy="{y}" r="4" fill="#fff" stroke="{BLACK}" stroke-width="2"/>')
    a(f'<circle cx="186" cy="{y}" r="4" fill="#fff" stroke="{BLACK}" stroke-width="2"/>')
    a(f'<line x1="138" y1="{y-12}" x2="192" y2="{y-12}" stroke="{BLACK}" stroke-width="2.5"/>')
    a(f'<line x1="165" y1="{y-12}" x2="165" y2="{y-22}" stroke="{BLACK}" stroke-width="2.5"/>')
    a(f'<line x1="190" y1="{y}" x2="240" y2="{y}" stroke="{BLACK}" stroke-width="2.5"/>')
    pill(264, y, "GND", BLACK, 48)
    text(304, y + 5, f"= {what}", 14, "#343a40", weight="bold")
text(40, 700, "Use two diagonally opposite legs of each button.", 12, "#555")
text(40, 718, "Press a button to start. Each press turns the snake to its own left or right.", 12, "#555")

# ---------- matrix ----------
cx0, cy0, step = 620, 420, 40
text(760, 206, "Columns (+), left → right", 15, RED, "middle", "bold")
text(760, 226, "each one through a 220 Ω resistor (red-red-brown)", 12, "#555", "middle")
for i, p in enumerate(COLS):
    x = cx0 + step * i
    pill(x, 256, p, RED, 38)
    a(f'<line x1="{x}" y1="267" x2="{x}" y2="300" stroke="{RED}" stroke-width="2.5"/>')
    a(f'<rect x="{x-7}" y="300" width="14" height="48" rx="6" fill="#f1dfc0" stroke="#a07d4a"/>')
    for k, band in enumerate(["#e03131", "#e03131", "#8b4513"]):
        a(f'<rect x="{x-7}" y="{310 + 9*k}" width="14" height="4" fill="{band}"/>')
    a(f'<line x1="{x}" y1="348" x2="{x}" y2="396" stroke="{RED}" stroke-width="2.5"/>')

text(538, 372, "Rows (−)", 15, BLUE, "middle", "bold")
text(538, 390, "top → bottom", 12, "#555", "middle")
for j, p in enumerate(ROWS):
    y = cy0 + step * j
    pill(536, y, p, BLUE, 40)
    a(f'<line x1="556" y1="{y}" x2="596" y2="{y}" stroke="{BLUE}" stroke-width="2.5"/>')

a('<rect x="596" y="396" width="328" height="328" rx="8" fill="#1a1b1e" stroke="#000"/>')
snake = {(1, 5), (2, 5), (3, 5), (3, 4), (3, 3), (4, 3)}
food = (6, 1)
for j in range(8):
    for i in range(8):
        x, y = cx0 + step * i, cy0 + step * j
        if (i, j) in snake or (i, j) == food:
            a(f'<circle cx="{x}" cy="{y}" r="14" fill="#ff4d3d" filter="url(#glow)"/>')
        else:
            a(f'<circle cx="{x}" cy="{y}" r="14" fill="#3b1a1a" stroke="#5c2626"/>')
text(760, 752, "8×8 LED matrix (1588BS), seen from the front", 13, "#343a40", "middle", "bold")
text(760, 772, "Which legs are rows and which are columns? See “Build your own” in the README.", 12, "#555", "middle")

a('</svg>')
open(sys.argv[1], "w").write("\n".join(out) + "\n")
