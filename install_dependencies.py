#!/usr/bin/env python3
"""
Script para instalar las dependencias necesarias para el reconocimiento de voz
"""

import subprocess
import sys
import os

def install_package(package):
    """Instala un paquete usando pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✓ {package} instalado correctamente")
        return True
    except subprocess.CalledProcessError:
        print(f"✗ Error al instalar {package}")
        return False

def main():
    print("=== Instalación de Dependencias para Reconocimiento de Voz ===\n")
    
    # Lista de paquetes necesarios
    packages = [
        "pyserial==3.5",
        "SpeechRecognition==3.10.0",
        "pyaudio==0.2.11",
        "requests==2.31.0"
    ]
    
    print("Instalando paquetes...")
    success_count = 0
    
    for package in packages:
        if install_package(package):
            success_count += 1
    
    print(f"\nResumen: {success_count}/{len(packages)} paquetes instalados correctamente")
    
    if success_count == len(packages):
        print("\n✓ Todas las dependencias están instaladas.")
        print("Puedes ejecutar 'python voz_Led_online.py' para usar el sistema de reconocimiento de voz.")
    else:
        print("\n⚠ Algunas dependencias no se pudieron instalar.")
        print("Verifica tu conexión a internet y permisos de administrador.")
        
        # Instrucciones específicas para PyAudio en Windows
        print("\nSi PyAudio no se instala, prueba:")
        print("pip install pipwin")
        print("pipwin install pyaudio")

if __name__ == "__main__":
    main() 