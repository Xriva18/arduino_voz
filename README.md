# Sistema de Control de LED por Voz

Este proyecto permite controlar un LED conectado a Arduino mediante comandos de voz en español.

## Características

- Reconocimiento de voz en tiempo real usando Google Speech Recognition
- Clasificación de comandos usando Machine Learning for Kids API
- Control de LED a través de Arduino
- Interfaz en español
- Manejo robusto de errores

## Requisitos

- Python 3.7 o superior
- Arduino con LED conectado
- Micrófono funcional
- Conexión a internet

## Instalación

### 1. Instalar dependencias automáticamente

Ejecuta el script de instalación:

```bash
python install_dependencies.py
```

### 2. Instalación manual (si la automática falla)

```bash
pip install pyserial==3.5
pip install SpeechRecognition==3.10.0
pip install requests==2.31.0
```

Para PyAudio en Windows (si hay problemas):
```bash
pip install pipwin
pipwin install pyaudio
```

Para PyAudio en Linux:
```bash
sudo apt-get install python3-pyaudio
pip install pyaudio
```

## Configuración del Arduino

### Hardware necesario:
- Arduino (cualquier modelo)
- LED
- Resistencia de 220Ω
- Cables de conexión

### Conexión:
- LED positivo (ánodo) → Pin 13 de Arduino
- LED negativo (cátodo) → Resistencia de 220Ω → GND

### Código Arduino:
Sube el archivo `sketch_jul12b/sketch_jul12b.ino` a tu Arduino.

## Uso

### 1. Conectar Arduino
Asegúrate de que tu Arduino esté conectado al puerto COM9 (o cambia el puerto en el código).

### 2. Ejecutar el programa
```bash
python voz_Led_online.py
```

### 3. Comandos de voz
- **"Enciende luz"** - Enciende el LED
- **"Apaga luz"** - Apaga el LED

## Funcionamiento

1. El programa ajusta automáticamente el micrófono para el ruido ambiental
2. Escucha comandos de voz en español
3. Envía el audio a Google Speech Recognition
4. Clasifica el texto usando Machine Learning for Kids
5. Si la confianza es >70%, ejecuta el comando en Arduino

## Solución de problemas

### Error de micrófono
- Verifica que el micrófono esté conectado y funcionando
- Asegúrate de que PyAudio esté instalado correctamente
- En Windows, prueba usar `pipwin install pyaudio`

### Error de conexión con Arduino
- Verifica que el puerto COM sea correcto
- Asegúrate de que el Arduino esté conectado
- Cambia el puerto en la línea 8 del código si es necesario

### Error de reconocimiento de voz
- Verifica tu conexión a internet
- Habla claramente y cerca del micrófono
- Asegúrate de usar los comandos exactos: "Enciende luz" o "Apaga luz"

## Archivos del proyecto

- `voz_Led_online.py` - Programa principal
- `install_dependencies.py` - Script de instalación
- `requirements.txt` - Lista de dependencias
- `sketch_jul12b/sketch_jul12b.ino` - Código Arduino
- `led.py` - Control básico de LED
- `api_text.ipynb` - Pruebas de la API de clasificación

## Personalización

Para agregar nuevos comandos:
1. Entrena tu modelo en Machine Learning for Kids
2. Actualiza la clave API en la función `classify()`
3. Agrega los nuevos comandos en la función `control_led()`

## Licencia

Este proyecto es de uso educativo y experimental. 