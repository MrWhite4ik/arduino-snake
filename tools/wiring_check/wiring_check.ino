// 1) Connectivity of all 16 lines (weak pull-ups only).
// 2) Resistor check on the - lines: pull an analog + line up weakly, hold one - line LOW,
//    and measure the + line's voltage. A - line that still has a 1k resistor reads ~100 mV higher.
const byte P[16] = {13, 12, 11, 10, 9, 8, 7, 6, 5, 4, A0, 2, A1, 0, A5, A4};
const char* const N[16] = {"D13","D12","D11","D10","D9","D8","D7","D6","D5","D4","A0","D2","A1","D0","A5","A4"};
const byte PLUS[8]  = {0, 3, 5, 8, 9, 12, 14, 15};   // indexes of + lines
const byte MINUS[8] = {1, 2, 4, 6, 7, 10, 11, 13};   // indexes of - lines
const byte SENSE[3] = {12, 14, 15};                  // A1, A5, A4 (analog + lines)

void releaseAll() { for (byte i = 0; i < 16; i++) pinMode(P[i], INPUT); }
bool conducts(byte hi, byte lo) {
  releaseAll(); pinMode(P[lo], OUTPUT); digitalWrite(P[lo], LOW); pinMode(P[hi], INPUT_PULLUP);
  delay(3); bool r = digitalRead(P[hi]) == LOW; releaseAll(); return r;
}
long senseMv(byte plus, byte minus) {
  releaseAll(); pinMode(P[minus], OUTPUT); digitalWrite(P[minus], LOW); pinMode(P[plus], INPUT_PULLUP);
  delay(5); long s = 0; for (byte k = 0; k < 32; k++) s += analogRead(P[plus]);
  releaseAll(); return s * 5000L / (1023L * 32);
}
void setup() {
  releaseAll();
  byte ok = 0; byte bad[64][2]; byte nb = 0;
  for (byte a = 0; a < 8; a++) for (byte b = 0; b < 8; b++) {
    if (conducts(PLUS[a], MINUS[b])) ok++; else if (nb < 64) { bad[nb][0] = PLUS[a]; bad[nb][1] = MINUS[b]; nb++; }
  }
  byte stray = 0;
  for (byte a = 0; a < 16; a++) for (byte b = 0; b < 16; b++) if (a != b && conducts(a, b)) stray++;
  stray -= ok;
  long mv[3][8];
  for (byte s = 0; s < 3; s++) for (byte m = 0; m < 8; m++) mv[s][m] = senseMv(SENSE[s], MINUS[m]);
  Serial.begin(115200); delay(300);
  Serial.println(); Serial.println(F("=== RESISTOR FIX CHECK ==="));
  Serial.print(F("LED crossings found: ")); Serial.print(ok); Serial.println(F(" / 64"));
  for (byte i = 0; i < nb; i++) { Serial.print(F("  missing: ")); Serial.print(N[bad[i][0]]); Serial.print(F(" x ")); Serial.println(N[bad[i][1]]); }
  Serial.print(F("Unexpected connections: ")); Serial.println(stray);
  Serial.println(F("+ line voltage (mV) when each - line is held low:"));
  Serial.print(F("        "));
  for (byte m = 0; m < 8; m++) { Serial.print(N[MINUS[m]]); Serial.print(F("\t")); }
  Serial.println();
  for (byte s = 0; s < 3; s++) {
    Serial.print(N[SENSE[s]]); Serial.print(F("\t"));
    for (byte m = 0; m < 8; m++) { Serial.print(mv[s][m]); Serial.print(F("\t")); }
    Serial.println();
  }
  Serial.println(F("=== END ==="));
}
void loop() {}
