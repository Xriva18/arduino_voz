// Definición de pines
const int LED_PIN = 9;
const int BOCINA_PIN = 10;
const int MOTOR1_PIN1 = 8;  // Adelante motor 1
const int MOTOR1_PIN2 = 7;  // Atrás motor 1
const int MOTOR2_PIN1 = 2;  // Adelante motor 2
const int MOTOR2_PIN2 = 4;  // Atrás motor 2

// Variables para temporizadores de motores
unsigned long motorStartTime = 0;
bool motorRunning = false;
int motorDirection = 0; // 0 = detenido, 1 = adelante, 2 = atrás
const unsigned long MOTOR_DURATION = 2000; // 3 segundos

void setup() {
  Serial.begin(9600);
  
  // Configurar pines de salida
  pinMode(LED_PIN, OUTPUT);
  pinMode(BOCINA_PIN, OUTPUT);
  pinMode(MOTOR1_PIN1, OUTPUT);
  pinMode(MOTOR1_PIN2, OUTPUT);
  pinMode(MOTOR2_PIN1, OUTPUT);
  pinMode(MOTOR2_PIN2, OUTPUT);
  
  // Inicializar todos los pines en LOW
  digitalWrite(LED_PIN, LOW);
  digitalWrite(BOCINA_PIN, LOW);
  digitalWrite(MOTOR1_PIN1, LOW);
  digitalWrite(MOTOR1_PIN2, LOW);
  digitalWrite(MOTOR2_PIN1, LOW);
  digitalWrite(MOTOR2_PIN2, LOW);
}

void loop() {
  // Verificar si los motores deben detenerse
  if (motorRunning && (millis() - motorStartTime >= MOTOR_DURATION)) {
    stopMotors();
    motorRunning = false;
    motorDirection = 0;
    Serial.println("Motores detenidos automáticamente");
  }
  
  if (Serial.available() > 0) {
    String command = Serial.readString();
    command.trim(); // Eliminar espacios en blanco
    
    // Comandos para LED
    if (command == "Enciende_luz") {
      digitalWrite(LED_PIN, HIGH);
      Serial.println("LED encendido");
    }
    else if (command == "Apaga_luz") {
      digitalWrite(LED_PIN, LOW);
      Serial.println("LED apagado");
    }
    
    // Comandos para bocina
    else if (command == "Enciende_bocina") {
      digitalWrite(BOCINA_PIN, HIGH);
      Serial.println("Bocina encendida");
    }
    else if (command == "Apaga_bocina") {
      digitalWrite(BOCINA_PIN, LOW);
      Serial.println("Bocina apagada");
    }
    
    // Comandos para motores (con temporizador de 3 segundos)
    else if (command == "Adelante_motor") {
      startMotorsForward();
      Serial.println("Motores hacia adelante por 3 segundos");
    }
    else if (command == "Atras_motor") {
      startMotorsBackward();
      Serial.println("Motores hacia atrás por 3 segundos");
    }
    else if (command == "Detener_motor") {
      stopMotors();
      motorRunning = false;
      motorDirection = 0;
      Serial.println("Motores detenidos manualmente");
    }
  }
}

void startMotorsForward() {
  digitalWrite(MOTOR1_PIN1, HIGH);
  digitalWrite(MOTOR2_PIN1, HIGH);
  digitalWrite(MOTOR1_PIN2, LOW);
  digitalWrite(MOTOR2_PIN2, LOW);
  motorStartTime = millis();
  motorRunning = true;
  motorDirection = 1;
}

void startMotorsBackward() {
  digitalWrite(MOTOR1_PIN1, LOW);
  digitalWrite(MOTOR2_PIN1, LOW);
  digitalWrite(MOTOR1_PIN2, HIGH);
  digitalWrite(MOTOR2_PIN2, HIGH);
  motorStartTime = millis();
  motorRunning = true;
  motorDirection = 2;
}

void stopMotors() {
  digitalWrite(MOTOR1_PIN1, LOW);
  digitalWrite(MOTOR1_PIN2, LOW);
  digitalWrite(MOTOR2_PIN1, LOW);
  digitalWrite(MOTOR2_PIN2, LOW);
}
