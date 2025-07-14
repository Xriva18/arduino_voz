#!/usr/bin/env python3
"""
Script de prueba para verificar el funcionamiento del micrófono y reconocimiento de voz
"""

import speech_recognition as sr
import pyaudio

def test_microphone():
    """Prueba básica del micrófono"""
    print("=== Prueba del Micrófono ===")
    
    try:
        # Listar micrófonos disponibles
        print("Micrófonos disponibles:")
        for index, name in enumerate(sr.Microphone.list_microphone_names()):
            print(f"  {index}: {name}")
        
        # Crear reconocedor
        r = sr.Recognizer()
        
        # Probar con micrófono por defecto
        with sr.Microphone() as source:
            print(f"\nUsando micrófono: {source.device_index}")
            
            # Ajustar para ruido ambiental
            print("Ajustando para ruido ambiental...")
            r.adjust_for_ambient_noise(source, duration=2)
            
            print("Di algo para probar el micrófono:")
            print("(Presiona Ctrl+C para salir)")
            
            try:
                # Escuchar audio
                audio = r.listen(source, timeout=5, phrase_time_limit=3)
                print("Audio capturado, procesando...")
                
                # Intentar reconocer
                text = r.recognize_google(audio, language="es-ES")
                print(f"Texto reconocido: '{text}'")
                return True
                
            except sr.WaitTimeoutError:
                print("No se detectó audio en el tiempo límite")
                return False
            except sr.UnknownValueError:
                print("No se pudo entender el audio")
                return False
            except sr.RequestError as e:
                print(f"Error en el servicio de reconocimiento: {e}")
                return False
                
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_pyaudio():
    """Prueba básica de PyAudio"""
    print("=== Prueba de PyAudio ===")
    
    try:
        p = pyaudio.PyAudio()
        
        # Listar dispositivos de audio
        print("Dispositivos de audio:")
        for i in range(p.get_device_count()):
            device_info = p.get_device_info_by_index(i)
            max_input_channels = device_info.get('maxInputChannels', 0)
            if isinstance(max_input_channels, (int, float)) and max_input_channels > 0:  # Solo dispositivos de entrada
                print(f"  {i}: {device_info['name']}")
        
        p.terminate()
        print("PyAudio funciona correctamente")
        return True
        
    except Exception as e:
        print(f"Error con PyAudio: {e}")
        return False

def main():
    """Función principal de pruebas"""
    print("Sistema de Pruebas para Reconocimiento de Voz\n")
    
    # Probar PyAudio
    pyaudio_ok = test_pyaudio()
    print()
    
    # Probar micrófono
    if pyaudio_ok:
        mic_ok = test_microphone()
    else:
        print("PyAudio no funciona, no se puede probar el micrófono")
        mic_ok = False
    
    # Resumen
    print("\n" + "="*50)
    print("RESUMEN DE PRUEBAS:")
    print(f"PyAudio: {'✓ OK' if pyaudio_ok else '✗ ERROR'}")
    print(f"Micrófono: {'✓ OK' if mic_ok else '✗ ERROR'}")
    
    if pyaudio_ok and mic_ok:
        print("\n✓ Todo funciona correctamente!")
        print("Puedes ejecutar 'python voz_Led_online.py' para usar el sistema completo.")
    else:
        print("\n⚠ Hay problemas que necesitan resolverse:")
        if not pyaudio_ok:
            print("- Instala PyAudio: pip install pyaudio")
            print("- En Windows: pip install pipwin && pipwin install pyaudio")
        if not mic_ok:
            print("- Verifica que el micrófono esté conectado y funcionando")
            print("- Verifica los permisos del micrófono en tu sistema")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPrueba interrumpida por el usuario")
    except Exception as e:
        print(f"\nError inesperado: {e}") 