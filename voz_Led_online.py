import serial
import time
import requests
import speech_recognition as sr
import pyaudio

# Configuración del puerto serial
try:
    ser = serial.Serial('COM9', 9600, timeout=1)
    time.sleep(2)
    print("Conexión establecida con Arduino")
except serial.SerialException as e:
    print(f"Error al conectar con Arduino: {e}")
    ser = None

def classify(text):
    """Clasifica el texto usando la API de Machine Learning for Kids"""
    key = "7c904390-5f5a-11f0-956b-8fce67ed1d2b19815531-417e-40ba-9489-5682001f3a0a"
    url = "https://machinelearningforkids.co.uk/api/scratch/"+ key + "/classify"

    try:
        response = requests.get(url, params={ "data" : text }, timeout=10)
        if response.ok:
            responseData = response.json()
            topMatch = responseData[0]
            return topMatch
        else:
            print(f"Error en la API: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")
        return None

def listen_to_microphone():
    """Escucha el micrófono y retorna el texto reconocido"""
    r = sr.Recognizer()
    
    # Configurar el micrófono
    try:
        with sr.Microphone() as source:
            print("Ajustando para ruido ambiental...")
            r.adjust_for_ambient_noise(source, duration=1)
            print("Di la palabra a clasificar:")
            
            # Configurar parámetros de reconocimiento
            r.energy_threshold = 4000  # Sensibilidad del micrófono
            r.dynamic_energy_threshold = True
            r.pause_threshold = 0.8  # Pausa para detectar fin de frase
            
            try:
                audio = r.listen(source, timeout=5, phrase_time_limit=3)
                print("Procesando audio...")
                
                # Intentar reconocer con Google Speech Recognition
                palabra = r.recognize_google(audio, language="es-ES")
                print(f"Has dicho: {palabra}")
                return palabra
                
            except sr.WaitTimeoutError:
                print("No se detectó audio en el tiempo límite")
                return None
            except sr.UnknownValueError:
                print("No se pudo entender el audio")
                return None
            except sr.RequestError as e:
                print(f"Error al solicitar resultados del servicio de reconocimiento de voz: {e}")
                return None
                
    except Exception as e:
        print(f"Error con el micrófono: {e}")
        return None

def control_actuadores(command, confidence):
    """Controla los actuadores (LED, bocina, motores) según el comando recibido"""
    if not ser:
        print("Arduino no conectado")
        return
        
    if confidence > 70:
        # Comandos para LED
        if command == "Enciende_luz":
            ser.write("Enciende_luz\n".encode())
            ser.flush()
            time.sleep(0.1)
            print("LED ENCENDIDO")
        elif command == "Apaga_luz":
            ser.write("Apaga_luz\n".encode())
            ser.flush()
            time.sleep(0.1)
            print("LED APAGADO")
        
        # Comandos para bocina
        elif command == "Enciende_bocina":
            ser.write("Enciende_bocina\n".encode())
            ser.flush()
            time.sleep(0.1)
            print("BOCINA ENCENDIDA")
        elif command == "Apaga_bocina":
            ser.write("Apaga_bocina\n".encode())
            ser.flush()
            time.sleep(0.1)
            print("BOCINA APAGADA")
        
        # Comandos para motores
        elif command == "Adelante_motor":
            ser.write("Adelante_motor\n".encode())
            ser.flush()
            time.sleep(0.1)
            print("MOTORES HACIA ADELANTE")
        elif command == "Atras_motor":
            ser.write("Atras_motor\n".encode())
            ser.flush()
            time.sleep(0.1)
            print("MOTORES HACIA ATRÁS")
        elif command == "Detener_motor":
            ser.write("Detener_motor\n".encode())
            ser.flush()
            time.sleep(0.1)
            print("MOTORES DETENIDOS")
        else:
            print(f"Comando no reconocido: {command}")
    else:
        print(f"Confianza insuficiente ({confidence}%) para ejecutar acción")

def main():
    """Función principal del programa"""
    print("=== Sistema de Control por Voz ===")
    print("Comandos disponibles:")
    print("- LED: 'Enciende_luz', 'Apaga_luz'")
    print("- Bocina: 'Enciende_bocina', 'Apaga_bocina'")
    print("- Motores: 'Adelante_motor', 'Atras_motor', 'Detener_motor'")
    print("Presiona Ctrl+C para salir")
    
    try:
        while True:
            # Escuchar el micrófono
            palabra = listen_to_microphone()
            
            if palabra:
                # Clasificar la palabra
                demo = classify(palabra)
                
                if demo is not None:
                    label = demo.get("class_name", "Desconocido")
                    confidence = demo.get("confidence", 0)
                    print(f"Resultado: '{label}' con {confidence}% de confianza")
                    
                    # Controlar los actuadores
                    control_actuadores(label, confidence)
                else:
                    print("No se pudo obtener una clasificación del modelo.")
            
            print("\n" + "="*50 + "\n")
            
    except KeyboardInterrupt:
        print("\nPrograma terminado por el usuario")
    except Exception as e:
        print(f"Error inesperado: {e}")
    finally:
        if ser:
            ser.close()
            print("Conexión con Arduino cerrada")

if __name__ == "__main__":
    main()


