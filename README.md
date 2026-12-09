# Arduino Snake (8x8 LED matrix, 2 buttons)

Snake on an Arduino UNO clone (CH340 USB, COM3) driving a bare **1588BS** 8x8 LED matrix
directly from 16 pins, with 2 push buttons for turn-left / turn-right steering.

<p align="center"><img src="docs/snake.gif" alt="Snake running on the 8x8 LED matrix, steered with a push button" width="300"></p>

## Build your own

Fair warning: this design is **not very human friendly**. The pin numbers look random because
they are. We plugged each matrix leg into whatever UNO socket was closest, skipped two broken
sockets, and then fixed the order in code instead of moving wires around. It's messy, but it works :D

The good news: you don't need to copy our exact wiring. As long as every row and every column
reaches *some* free pin, you can sort out the order afterwards by editing two lines of code.

### What you need

- Arduino UNO (a cheap clone is fine) and a USB cable
- 8x8 red LED matrix (ours is a **1588BS**)
- 8 × **220 Ω** resistors (red-red-brown). 1 kΩ (brown-black-red) also works, just dimmer.
- 2 push buttons
- A breadboard and about 20 jumper wires

### Wiring diagram

<p align="center"><img src="docs/wiring.svg" alt="Wiring diagram: 8 UNO pins go through 220 ohm resistors to the matrix columns, 8 UNO pins go straight to the matrix rows, and two buttons connect A3 and A2 to GND" width="100%"></p>

### Matrix legs (if you have a 1588BS too)

Here's exactly which leg of our matrix goes to which UNO pin. 8 legs sit in the breadboard and the other 8 hang off
the edge with female jumper wires clipped straight onto them.

<p align="center"><img src="docs/matrix-legs.svg" alt="Top view of the 1588BS matrix: legs 1 to 8 sit in breadboard row A, columns 5 to 12, and go to D13, D12, D11, D10, D9, D8, D7 and D6. Legs 9 to 16 on the opposite edge have clip-on wires to D5, D4, A0, D2, A1, D0, A5 and A4. Legs 1, 4, 6, 9, 10, 13, 15 and 16 go through 220 ohm resistors" width="100%"></p>

| Legs | UNO pin, in leg order |
|---|---|
| 1–8 | D13, D12, D11, D10, D9, D8, D7, D6 |
| 9–16 | D5, D4, A0, D2, A1, D0, A5, A4 |

We simply went down the UNO header in order. A0 and A1 stand in for D3 and D1 (dead on our board), and A5 and A4
cover the last two legs. Same 1588BS? Copy this and you've done steps 1–3 below.

### Step by step

1. **Find your matrix's + legs and − legs** (skip this if you copied the 1588BS leg map above). A matrix has 16 legs: 8 are the + side (LED anodes) and
   8 are the − side (cathodes). Look up the datasheet for your exact model, because the leg order differs
   between models. Ours didn't match the popular 1088AS chart at all. The code treats the + legs as
   columns. If yours turn out to be rows, just turn the matrix 90°.
2. **Wire the 8 columns** (the + side) to `A1 D4 A5 D5 D10 A4 D8 D13`, each one through its own
   220 Ω resistor.
3. **Wire the 8 rows** (the − side) to `D9 A0 D2 D12 D0 D11 D7 D6` with plain wires, no resistors.
4. **Wire the buttons.** Use two diagonally opposite legs of each button: one leg to `A3` or `A2`,
   the other to a `GND` pin on the UNO.
5. **Check before you light anything up.** Upload `tools/wiring_check`, open the Serial Monitor at
   115200 baud, and press reset. You want `LED crossings found: 64 / 64` and `Unexpected connections: 0`.
   If you get `0 / 64` and `64` unexpected, your + and − sides are swapped.
6. **Upload `snake/snake.ino`** and press a button to play.

If the picture comes out mirrored, upside down or scrambled, don't rewire anything. Change the order of
the pins in `COL_PIN` and `ROW_PIN` near the top of `snake.ino` until it looks right.
`tools/line_order` draws a staircase that makes this easy to see.

Don't change `MAX_ON = 3`. With 220 Ω resistors, lighting a whole row at once would pull more current
than an UNO pin can safely give. The code lights at most 3 dots per row at a time, faster than your eye can see.

### Want tidier wiring? (clean v2 layout)

Our board works, but it's a jungle of wires. Here's a cleaner way to build **the same circuit with the same parts
and the same pins**, so `snake.ino` needs no changes. We haven't rebuilt ours this way yet. The pins are the
ones verified above, so only the physical layout is new.

<p align="center"><img src="docs/clean-layout.svg" alt="Clean breadboard layout: matrix legs in columns 5 to 20, eight resistors lying flat across the middle gap, digital wires dropping straight down to the UNO header in order, buttons across the gap at columns 23 to 29, one ground wire to the rail, and the analog and button wires tied into one bundle around the side of the UNO" width="100%"></p>

What makes it cleaner:

- **The clip-on legs (9–16) go into columns 13–20.** All 16 matrix lines then sit in columns 5–20 in the same order
  as the UNO's digital header, so 12 wires drop straight down to their pin without crossing.
- **Resistors lie flat across the middle gap** (row E to row F), all in one line. No resistor legs in the air.
- **One ground wire** goes from the − rail to the UNO, and both buttons connect to that rail.
- **The 6 wires for the UNO's other edge** (A0, A1, A4, A5 and the two buttons) go around the side as one tied bundle.
- **Everything is taped to one base** (cardboard is fine), so the matrix can't slide out by one hole. That happened to us twice.

Two things to check on your breadboard: some long boards split the − rail in the middle, and cheap UNO clones can
have dead sockets (ours has two). If the GND next to D13 doesn't work, use a GND on the power header.
After wiring, `tools/wiring_check` should say `64 / 64`.

### How to play

- Press any button to start.
- Each press turns the snake to **its own** left or right (two quick presses make a U-turn).
- Eat the blinking dot to grow and speed up.
- After a crash, your score shows as dots (one per food). Press a button to play again.

## Wiring (measured on this build, not from a datasheet)

The 1588BS pinout is **not** the common 1088AS one, and the matrix pins reach the UNO in a
scrambled order. This table was measured with `tools/line_order`:

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Columns, left → right (**+ lines**, 220 Ω each) | A1 | D4 | A5 | D5 | D10 | A4 | D8 | D13 |
| Rows, top → bottom (**− lines**, no resistor) | D9 | A0 | D2 | D12 | D0 | D11 | D7 | D6 |

- Buttons: **A3** and **A2** to GND (internal pull-ups). `SWAP_BUTTONS` in `snake.ino` flips them.
  Each button uses diagonal legs: one leg to A3/A2, the opposite leg **straight to a GND pin on the UNO's
  POWER header**. The breadboard rails aren't connected to GND on this build.
- The UNO's **D3 and D1 header sockets don't make contact** on this board. Don't use them.
- D0 is a matrix row. The Serial Monitor can't be used while the game runs.

## Current safety rule

Every + line has a **220 Ω** resistor (red-red-brown) and no − line has one. That's about 11 mA per dot.
A row pin would carry 8 × 11 = 88 mA if a whole row lit at once, and the limit is 40 mA. So every sketch here
**lights at most 3 dots of a row at the same instant** (`MAX_ON = 3`). Keep that in any new code,
or go back to 1 kΩ resistors (brown-black-red).

## Uploading from WSL

The Arduino IDE 2 bundles a CLI:

```bash
LOCALAPPDATA_WSL="$(wslpath "$(cmd.exe /c 'echo %LOCALAPPDATA%' 2>/dev/null | tr -d '\r')")"
CLI="$LOCALAPPDATA_WSL/Programs/arduino-ide/resources/app/lib/backend/resources/arduino-cli.exe"
# the sketch folder must be on the Windows side (e.g. %TEMP%), then:
"$CLI" compile --fqbn arduino:avr:uno --upload -p COM3 'C:\path\to\snake'
```

Or open `snake/snake.ino` in the Arduino IDE (board: Arduino Uno, port: COM3) and press Upload.

## Tools

All run on the same wiring and report over USB at 115200 baud unless noted.

| Sketch | What it does |
|---|---|
| `tools/wiring_check` | Counts the 64 LED crossings, finds stray connections, compares − lines for leftover resistors |
| `tools/current_check` | 30 µs pulses on each + line, so resistor values can be compared (about 220 mV = 220 Ω, 48 mV = 1 kΩ, ~0 = 10 kΩ or open) |
| `tools/connection_map` | Raw 16×16 map of which lines conduct to which |
| `tools/line_order` | Staircase picture: one photo shows each row's and column's position (count the lit dots) |
| `tools/line_blink` | Lights each line in turn (no serial) |

The tools use weak pull-ups or microsecond pulses, so they're safe even with miswired resistors.
`line_blink`, `line_order` and `snake` drive real current, so check `wiring_check` first.
