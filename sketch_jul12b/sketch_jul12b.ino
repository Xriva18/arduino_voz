const int LED_PIN = 5;  
void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  if (Serial.available() > 0) {
    char c = Serial.read();
    if (c == 'H') digitalWrite(LED_PIN, HIGH);
    if (c == 'L') digitalWrite(LED_PIN, LOW);
  }
}
