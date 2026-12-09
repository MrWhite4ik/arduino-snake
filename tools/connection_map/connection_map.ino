// Raw connectivity dump: for every pair of the 16 matrix lines, does current flow a -> b?
// Uses only the weak internal pull-ups (~0.1 mA). Prints at 115200.
const byte P[16] = {13, 12, 11, 10, 9, 8, 7, 6, 5, 4, A0, 2, A1, 0, A5, A4};   // UNO pins for matrix pins 1..16
const char* const N[16] = {"D13","D12","D11","D10","D9","D8","D7","D6","D5","D4","A0","D2","A1","D0","A5","A4"};
bool res[16][16];

void releaseAll() { for (byte i = 0; i < 16; i++) pinMode(P[i], INPUT); }

bool conducts(byte hi, byte lo) {
  releaseAll();
  pinMode(P[lo], OUTPUT); digitalWrite(P[lo], LOW);
  pinMode(P[hi], INPUT_PULLUP);
  delay(3);
  bool r = digitalRead(P[hi]) == LOW;
  releaseAll();
  return r;
}

void setup() {
  releaseAll();
  for (byte a = 0; a < 16; a++) for (byte b = 0; b < 16; b++) res[a][b] = (a != b) && conducts(a, b);
  Serial.begin(115200);
  delay(300);
  Serial.println();
  Serial.println(F("=== RAW DUMP: row = pulled-up line (+), col = line held LOW (-), X = current flows ==="));
  Serial.print(F("          "));
  for (byte b = 0; b < 16; b++) { Serial.print(b + 1 < 10 ? " " : ""); Serial.print(b + 1); Serial.print(' '); }
  Serial.println();
  for (byte a = 0; a < 16; a++) {
    Serial.print(F("pin ")); if (a + 1 < 10) Serial.print(' '); Serial.print(a + 1); Serial.print(' ');
    Serial.print(N[a]); if (strlen(N[a]) < 3) Serial.print(' ');
    for (byte b = 0; b < 16; b++) Serial.print(a == b ? "  \\" : (res[a][b] ? "  X" : "  ."));
    Serial.println();
  }
  Serial.println(F("=== END ==="));
}
void loop() {}
