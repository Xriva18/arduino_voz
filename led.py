import serial
import time

# Configurar la conexión serial con Arduino en puerto COM9
# Ajusta el puerto COM según tu configuración
ser = serial.Serial('COM9', 9600, timeout=1)

# Esperar un momento para que Arduino se reinicie
time.sleep(2)

print("Iniciando parpadeo de LED...")

try:
    while True:
        # Encender LED - enviar 'H'
        ser.write(b'H')
        print("LED ON")
        time.sleep(1)  # Esperar 1 segundo
        
        # Apagar LED - enviar 'L'
        ser.write(b'L')
        print("LED OFF")
        time.sleep(1)  # Esperar 1 segundo

except KeyboardInterrupt:
    print("\nDeteniendo programa...")
    ser.write(b'L')  # Apagar LED antes de salir
    ser.close() 