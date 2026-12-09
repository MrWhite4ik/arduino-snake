// Measures how much current each + line passes, using 30-microsecond pulses (harmless).
// A0 (a - line) is held LOW; the ADC reads A0's own voltage, which rises with the current.
// ~1k resistor -> small reading.  No resistor -> reading many times bigger.
const byte PLUS[8]  = {13, 10, 8, 5, 4, A1, A5, A4};
const char* const PN[8] = {"D13","D10","D8","D5","D4","A1","A5","A4"};
const byte MINUS[8] = {12, 11, 9, 7, 6, A0, 2, 0};

int pulseRead(byte plusPin) {
  ADMUX = (1 << REFS0) | 0;                    // AVcc reference, channel 0 = A0
  digitalWrite(plusPin, HIGH);
  delayMicroseconds(4);
  ADCSRA |= (1 << ADSC);                       // start conversion, sample taken ~12 us later
  delayMicroseconds(26);
  digitalWrite(plusPin, LOW);                  // pulse over (~30 us total)
  while (ADCSRA & (1 << ADSC)) {}
  return ADC;
}
void setup() {
  for (byte i = 0; i < 8; i++) { pinMode(PLUS[i], OUTPUT); digitalWrite(PLUS[i], LOW); pinMode(MINUS[i], INPUT); }
  pinMode(A0, OUTPUT); digitalWrite(A0, LOW);
  analogRead(A0);                              // initialise the ADC
  long sum[8];
  for (byte p = 0; p < 8; p++) {
    sum[p] = 0;
    for (byte k = 0; k < 16; k++) { sum[p] += pulseRead(PLUS[p]); delay(5); }
  }
  for (byte i = 0; i < 8; i++) pinMode(PLUS[i], INPUT);
  pinMode(A0, INPUT);
  Serial.begin(115200); delay(300);
  Serial.println(); Serial.println(F("=== + LINE CURRENT CHECK (A0 voltage while pulsing, mV) ==="));
  for (byte p = 0; p < 8; p++) {
    long mv = sum[p] * 5000L / (1023L * 16);
    Serial.print(PN[p]); Serial.print(F("\t")); Serial.print(mv); Serial.println(F(" mV"));
  }
  Serial.println(F("=== END ==="));
}
void loop() {}
