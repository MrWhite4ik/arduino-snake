// Orientation test: shows a diagonal line from one corner to the opposite corner.
// Hold a button: the button on A3 adds the left column, the button on A2 adds the right column.
// Safe for 220-ohm resistors: never more than 3 dots of a row lit at the same instant.
const byte COL_PIN[8] = {13, 10, 8, 5, 4, A1, A5, A4};   // + lines, columns left -> right
const byte ROW_PIN[8] = {12, 11, 9, 7, 6, A0, 2, 0};     // - lines in wiring order
const byte BTN_A = A3, BTN_B = A2;
const byte MAX_ON = 3;
byte fb[8];                    // fb[row] bit c = column c lit
byte row = 0, slot = 0;
unsigned long lastUs = 0;

void refresh() {
  if (micros() - lastUs < 400) return;
  lastUs = micros();
  digitalWrite(ROW_PIN[row], HIGH);
  for (byte c = 0; c < 8; c++) digitalWrite(COL_PIN[c], LOW);
  if (++slot >= 3) { slot = 0; row = (row + 1) % 8; }
  byte seen = 0, lit = 0;
  for (byte c = 0; c < 8; c++) {
    if (!bitRead(fb[row], c)) continue;
    if (seen / MAX_ON == slot) { digitalWrite(COL_PIN[c], HIGH); lit++; }
    seen++;
  }
  if (lit) digitalWrite(ROW_PIN[row], LOW);
}
void setup() {
  for (byte i = 0; i < 8; i++) {
    pinMode(COL_PIN[i], OUTPUT); digitalWrite(COL_PIN[i], LOW);
    pinMode(ROW_PIN[i], OUTPUT); digitalWrite(ROW_PIN[i], HIGH);
  }
  pinMode(BTN_A, INPUT_PULLUP); pinMode(BTN_B, INPUT_PULLUP);
}
void loop() {
  for (byte r = 0; r < 8; r++) {
    fb[r] = 0; for (byte c = 0; c < 8; c++) if (r <= c) fb[r] |= 1 << c;   // staircase: + line c lights c+1 dots
  }
  refresh();
}
