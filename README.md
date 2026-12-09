# Arduino Snake (8x8 LED matrix, 2 buttons)

Snake on an Arduino UNO clone (CH340 USB, COM3) driving a bare **1588BS** 8x8 LED matrix
directly from 16 pins, with 2 push buttons for turn-left / turn-right steering.

<p align="center"><img src="docs/snake.gif" alt="Snake running on the 8x8 LED matrix, steered with a push button" width="300"></p>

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
