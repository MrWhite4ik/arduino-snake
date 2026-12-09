// SNAKE on a 1588BS 8x8 LED matrix + Arduino UNO, 2 buttons (turn left / turn right)
// Press any button to start. Each press turns the snake to ITS left or right
// (two quick presses = U-turn). Eat the blinking dot to grow and speed up.
// After a crash the snake blinks, then your score shows as dots (one per food).
// Press a button to play again.

// ---------- settings ----------
const bool SWAP_BUTTONS = false;          // true if "left" and "right" feel reversed
const bool WRAP_WALLS = false;            // true = go through a wall, come out the other side
const unsigned int START_STEP_MS = 450;   // ms per move at the start
const unsigned int FASTEST_STEP_MS = 140;
const unsigned int SPEEDUP_MS = 15;       // this much faster per food

// ---------- wiring (measured on this build) ----------
const byte COL_PIN[8] = {A1, 4, A5, 5, 10, A4, 8, 13};   // + lines (220 ohm each), columns left -> right
const byte ROW_PIN[8] = {9, A0, 2, 12, 0, 11, 7, 6};     // - lines, rows top -> bottom
const byte BTN_1 = A3, BTN_2 = A2;
const byte MAX_ON = 3;    // never more than 3 dots of a row at the same instant (keeps each pin under 40 mA)

// ---------- display ----------
byte fb[8];                 // fb[y] bit x = dot at column x, row y
byte scanRow = 0, slot = 0;
unsigned long lastUs = 0;

void refresh() {
  if (micros() - lastUs < 400) return;
  lastUs = micros();
  digitalWrite(ROW_PIN[scanRow], HIGH);
  for (byte c = 0; c < 8; c++) digitalWrite(COL_PIN[c], LOW);
  if (++slot >= 3) { slot = 0; scanRow = (scanRow + 1) % 8; }
  byte seen = 0, lit = 0;
  for (byte c = 0; c < 8; c++) {
    if (!bitRead(fb[scanRow], c)) continue;
    if (seen / MAX_ON == slot) { digitalWrite(COL_PIN[c], HIGH); lit++; }
    seen++;
  }
  if (lit) digitalWrite(ROW_PIN[scanRow], LOW);
}

void plot(byte x, byte y) { bitSet(fb[y], x); }

// ---------- input ----------
const byte B_LEFT = 1, B_RIGHT = 2;
byte held = 0, lastRaw = 0;
unsigned long rawChangedAt = 0;

byte readRaw() {
  byte b = 0;
  bool one = digitalRead(BTN_1) == LOW, two = digitalRead(BTN_2) == LOW;
  if (SWAP_BUTTONS) { bool t = one; one = two; two = t; }
  if (one) b |= B_LEFT;
  if (two) b |= B_RIGHT;
  return b;
}

// Debounced: returns buttons that were just pressed
byte readPresses(unsigned long now) {
  byte raw = readRaw();
  if (raw != lastRaw) { lastRaw = raw; rawChangedAt = now; }
  byte presses = 0;
  if (now - rawChangedAt >= 20 && raw != held) { presses = raw & ~held; held = raw; }
  return presses;
}

// ---------- game ----------
enum State { READY, PLAYING, DYING, SCORE };
State state;
byte sx[64], sy[64];        // snake body, index 0 = head
byte len;
int8_t dx, dy;              // current direction
byte turns[2], turnCount;   // queued turns, one used per move
byte fx, fy;                // food
unsigned int stepMs;
unsigned long lastStep, stateTime;

bool onSnake(byte x, byte y) {
  for (byte i = 0; i < len; i++) if (sx[i] == x && sy[i] == y) return true;
  return false;
}

void placeFood() {
  byte freeCells = 64 - len;
  if (freeCells == 0) return;
  byte k = random(freeCells);
  for (byte y = 0; y < 8; y++)
    for (byte x = 0; x < 8; x++)
      if (!onSnake(x, y)) { if (k == 0) { fx = x; fy = y; return; } k--; }
}

void newGame() {
  len = 3;
  for (byte i = 0; i < len; i++) { sx[i] = 4 - i; sy[i] = 3; }
  dx = 1; dy = 0;
  turnCount = 0;
  stepMs = START_STEP_MS;
  placeFood();
  state = READY;
}

void gameOver(unsigned long now) { state = DYING; stateTime = now; }

void step(unsigned long now) {
  if (turnCount > 0) {
    byte t = turns[0];
    turns[0] = turns[1];
    turnCount--;
    int8_t ndx, ndy;
    if (t == B_LEFT) { ndx = dy;  ndy = -dx; }   // turn to the snake's left
    else             { ndx = -dy; ndy = dx;  }   // turn to the snake's right
    dx = ndx; dy = ndy;
  }
  int nx = sx[0] + dx, ny = sy[0] + dy;
  if (WRAP_WALLS) { nx = (nx + 8) % 8; ny = (ny + 8) % 8; }
  else if (nx < 0 || nx > 7 || ny < 0 || ny > 7) { gameOver(now); return; }

  bool eat = (nx == fx && ny == fy);
  byte body = eat ? len : len - 1;            // the tail moves away unless we grow
  for (byte i = 0; i < body; i++) if (sx[i] == nx && sy[i] == ny) { gameOver(now); return; }

  if (eat) len++;
  for (byte i = len - 1; i > 0; i--) { sx[i] = sx[i - 1]; sy[i] = sy[i - 1]; }
  sx[0] = nx; sy[0] = ny;

  if (eat) {
    if (len == 64) { state = SCORE; stateTime = now; return; }   // board full: you win
    placeFood();
    stepMs = (stepMs > FASTEST_STEP_MS + SPEEDUP_MS) ? stepMs - SPEEDUP_MS : FASTEST_STEP_MS;
  }
}

void draw(unsigned long now) {
  for (byte r = 0; r < 8; r++) fb[r] = 0;
  if (state == SCORE) {
    byte score = len - 3;                       // one dot per food eaten
    for (byte i = 0; i < score; i++) plot(i % 8, i / 8);
    if (score < 64 && (now / 300) % 2) plot(score % 8, score / 8);   // blinking "press to play"
    return;
  }
  if (state != DYING || (now / 200) % 2)
    for (byte i = 0; i < len; i++) plot(sx[i], sy[i]);
  if (state != DYING && (now / 120) % 3) plot(fx, fy);              // food blinks
}

void setup() {
  for (byte i = 0; i < 8; i++) {
    pinMode(COL_PIN[i], OUTPUT); digitalWrite(COL_PIN[i], LOW);
    pinMode(ROW_PIN[i], OUTPUT); digitalWrite(ROW_PIN[i], HIGH);
  }
  pinMode(BTN_1, INPUT_PULLUP);
  pinMode(BTN_2, INPUT_PULLUP);
  newGame();
}

void loop() {
  unsigned long now = millis();
  byte presses = readPresses(now);
  switch (state) {
    case READY:
      if (presses) { randomSeed(micros()); placeFood(); state = PLAYING; lastStep = now; }
      break;
    case PLAYING:
      if ((presses & B_LEFT)  && turnCount < 2) turns[turnCount++] = B_LEFT;
      if ((presses & B_RIGHT) && turnCount < 2) turns[turnCount++] = B_RIGHT;
      if (now - lastStep >= stepMs) { lastStep = now; step(now); }
      break;
    case DYING:
      if (now - stateTime > 1600) { state = SCORE; stateTime = now; }
      break;
    case SCORE:
      if (presses && now - stateTime > 600) newGame();
      break;
  }
  draw(now);
  refresh();
}
