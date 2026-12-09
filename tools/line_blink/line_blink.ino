// Calibration, safe for 220-ohm resistors: never more than 3 dots of a row lit at the same instant
// (3 x ~11 mA = 33 mA per pin, under the 40 mA limit). Same sequence as before:
//   all dots blink TWICE  -> the 8 "+" lines one by one (3 s each)
//   all dots blink ONCE   -> the 8 "-" lines one by one (3 s each)
const byte PLUS[8]  = {13, 10, 8, 5, 4, A1, A5, A4};
const byte MINUS[8] = {12, 11, 9, 7, 6, A0, 2, 0};
const byte MAX_ON = 3;
byte fb[8];
byte row = 0, slot = 0;
unsigned long lastUs = 0;

void refresh() {
  if (micros() - lastUs < 400) return;
  lastUs = micros();
  digitalWrite(MINUS[row], HIGH);
  for (byte p = 0; p < 8; p++) digitalWrite(PLUS[p], LOW);
  if (++slot >= 3) { slot = 0; row = (row + 1) % 8; }
  byte seen = 0, lit = 0;                  // light only the dots that belong to this slot
  for (byte p = 0; p < 8; p++) {
    if (!bitRead(fb[row], p)) continue;
    if (seen / MAX_ON == slot) { digitalWrite(PLUS[p], HIGH); lit++; }
    seen++;
  }
  if (lit) digitalWrite(MINUS[row], LOW);
}
void fill(byte v) { for (byte m = 0; m < 8; m++) fb[m] = v; }
void hold(unsigned long ms) { unsigned long t = millis(); while (millis() - t < ms) refresh(); }
void blink(byte times) { for (byte i = 0; i < times; i++) { fill(0xFF); hold(350); fill(0); hold(350); } }

void setup() {
  for (byte i = 0; i < 8; i++) {
    pinMode(PLUS[i], OUTPUT);  digitalWrite(PLUS[i], LOW);
    pinMode(MINUS[i], OUTPUT); digitalWrite(MINUS[i], HIGH);
  }
}
void loop() {
  blink(2); hold(600);
  for (byte k = 0; k < 8; k++) { fill(1 << k); hold(3000); fill(0); hold(500); }
  blink(1); hold(600);
  for (byte k = 0; k < 8; k++) { fill(0); fb[k] = 0xFF; hold(3000); fill(0); hold(500); }
  hold(1500);
}
