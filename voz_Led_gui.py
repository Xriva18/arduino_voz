import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
import serial
import time
import requests
import speech_recognition as sr
import threading
import queue
from PIL import Image, ImageTk
import os

# Configurar el tema de customtkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ControlVozGUI:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Sistema de Control por Voz - Arduino")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Variables de control
        self.escuchando = False
        self.ser = None
        self.audio_queue = queue.Queue()
        
        # Configurar el puerto serial
        self.configurar_arduino()
        
        # Crear la interfaz
        self.crear_interfaz()
        
        # Iniciar el thread de procesamiento de audio
        self.audio_thread = threading.Thread(target=self.procesar_audio, daemon=True)
        self.audio_thread.start()
    
    def configurar_arduino(self):
        """Configura la conexión con Arduino"""
        try:
            self.ser = serial.Serial('COM9', 9600, timeout=1)
            time.sleep(2)
            self.estado_arduino = "Conectado"
        except serial.SerialException as e:
            self.estado_arduino = "Desconectado"
            self.ser = None
            print(f"Error al conectar con Arduino: {e}")
    
    def crear_interfaz(self):
        """Crea la interfaz gráfica principal"""
        # Frame principal
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título
        titulo = ctk.CTkLabel(main_frame, text="🎤 Sistema de Control por Voz", 
                             font=ctk.CTkFont(size=24, weight="bold"))
        titulo.pack(pady=20)
        
        # Frame de estado
        estado_frame = ctk.CTkFrame(main_frame)
        estado_frame.pack(fill="x", padx=20, pady=10)
        
        # Estado de Arduino
        self.estado_label = ctk.CTkLabel(estado_frame, 
                                        text=f"Arduino: {self.estado_arduino}",
                                        font=ctk.CTkFont(size=14))
        self.estado_label.pack(side="left", padx=10, pady=10)
        
        # Botón de reconexión
        reconectar_btn = ctk.CTkButton(estado_frame, text="🔄 Reconectar Arduino", 
                                      command=self.reconectar_arduino, width=150)
        reconectar_btn.pack(side="right", padx=10, pady=10)
        
        # Frame de control principal
        control_frame = ctk.CTkFrame(main_frame)
        control_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Botón de grabación
        self.grabar_btn = ctk.CTkButton(control_frame, text="🎤 Iniciar Grabación", 
                                       command=self.toggle_grabacion,
                                       font=ctk.CTkFont(size=16, weight="bold"),
                                       height=60)
        self.grabar_btn.pack(pady=20)
        
        # Indicador de estado de grabación
        self.indicador_grabacion = ctk.CTkLabel(control_frame, text="⏸️ Listo para grabar",
                                               font=ctk.CTkFont(size=14))
        self.indicador_grabacion.pack(pady=10)
        
        # Indicador de estado de comando
        self.estado_comando = ctk.CTkLabel(control_frame, text="",
                                          font=ctk.CTkFont(size=12))
        self.estado_comando.pack(pady=5)
        
        # Frame de resultados
        resultados_frame = ctk.CTkFrame(control_frame)
        resultados_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título de resultados
        ctk.CTkLabel(resultados_frame, text="📊 Resultados de Clasificación", 
                     font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        
        # Texto reconocido
        self.texto_reconocido = ctk.CTkTextbox(resultados_frame, height=60)
        self.texto_reconocido.pack(fill="x", padx=20, pady=5)
        
        # Resultado de clasificación
        self.resultado_clasificacion = ctk.CTkTextbox(resultados_frame, height=80)
        self.resultado_clasificacion.pack(fill="x", padx=20, pady=5)
        
        # Frame de comandos disponibles
        comandos_frame = ctk.CTkFrame(main_frame)
        comandos_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkLabel(comandos_frame, text="🎯 Comandos Disponibles", 
                     font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        
        # Grid de comandos
        comandos_grid = ctk.CTkFrame(comandos_frame)
        comandos_grid.pack(fill="x", padx=20, pady=10)
        
        comandos = [
            ("💡 LED", "Enciende_luz", "Apaga_luz"),
            ("🔊 Bocina", "Enciende_bocina", "Apaga_bocina"),
            ("🚗 Motores", "Adelante_motor", "Atras_motor", "Detener_motor")
        ]
        
        for i, (categoria, *comandos_cat) in enumerate(comandos):
            # Categoría
            ctk.CTkLabel(comandos_grid, text=categoria, 
                        font=ctk.CTkFont(size=12, weight="bold")).grid(row=i, column=0, padx=10, pady=5, sticky="w")
            
            # Comandos
            for j, comando in enumerate(comandos_cat):
                ctk.CTkLabel(comandos_grid, text=f"• {comando}", 
                            font=ctk.CTkFont(size=10)).grid(row=i, column=j+1, padx=10, pady=5, sticky="w")
        
        # Frame de logs
        logs_frame = ctk.CTkFrame(main_frame)
        logs_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        ctk.CTkLabel(logs_frame, text="📝 Logs del Sistema", 
                     font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        
        self.logs_text = ctk.CTkTextbox(logs_frame, height=120)
        self.logs_text.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Agregar log inicial
        self.agregar_log("Sistema iniciado correctamente")
    
    def reconectar_arduino(self):
        """Reconecta con Arduino"""
        try:
            if self.ser:
                self.ser.close()
            
            self.ser = serial.Serial('COM9', 9600, timeout=1)
            time.sleep(2)
            self.estado_arduino = "Conectado"
            self.estado_label.configure(text=f"Arduino: {self.estado_arduino}")
            self.agregar_log("Arduino reconectado exitosamente")
            messagebox.showinfo("Éxito", "Arduino reconectado correctamente")
        except serial.SerialException as e:
            self.estado_arduino = "Desconectado"
            self.estado_label.configure(text=f"Arduino: {self.estado_arduino}")
            self.agregar_log(f"Error al reconectar Arduino: {e}")
            messagebox.showerror("Error", f"No se pudo conectar con Arduino: {e}")
    
    def toggle_grabacion(self):
        """Alterna el estado de grabación"""
        if not self.escuchando:
            self.escuchando = True
            self.grabar_btn.configure(text="⏹️ Detener Grabación")
            self.indicador_grabacion.configure(text="🎤 Grabando...")
            self.agregar_log("Iniciando grabación de voz")
            
            # Iniciar thread de grabación
            threading.Thread(target=self.grabar_audio, daemon=True).start()
        else:
            self.escuchando = False
            self.grabar_btn.configure(text="🎤 Iniciar Grabación")
            self.indicador_grabacion.configure(text="⏸️ Listo para grabar")
            self.agregar_log("Grabación detenida")
    
    def grabar_audio(self):
        """Grabación continua de audio"""
        r = sr.Recognizer()
        
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=1)
                r.energy_threshold = 4000
                r.dynamic_energy_threshold = True
                r.pause_threshold = 0.8
                
                while self.escuchando:
                    try:
                        audio = r.listen(source, timeout=1, phrase_time_limit=3)
                        self.audio_queue.put(audio)
                    except sr.WaitTimeoutError:
                        continue
                    except Exception as e:
                        self.agregar_log(f"Error en grabación: {e}")
                        break
        except Exception as e:
            self.agregar_log(f"Error con el micrófono: {e}")
    
    def procesar_audio(self):
        """Procesa el audio de la cola"""
        r = sr.Recognizer()
        
        while True:
            try:
                audio = self.audio_queue.get(timeout=1)
                
                # Reconocer audio
                try:
                    palabra = r.recognize_google(audio, language="es-ES")
                    self.root.after(0, self.actualizar_texto_reconocido, palabra)
                    self.agregar_log(f"Audio reconocido: {palabra}")
                    
                    # Clasificar
                    resultado = self.clasificar_texto(palabra)
                    if resultado:
                        self.root.after(0, self.actualizar_clasificacion, resultado)
                        self.root.after(0, self.ejecutar_comando, resultado)
                    
                except sr.UnknownValueError:
                    self.agregar_log("Audio no reconocido")
                except sr.RequestError as e:
                    self.agregar_log(f"Error en reconocimiento: {e}")
                    
            except queue.Empty:
                continue
            except Exception as e:
                self.agregar_log(f"Error procesando audio: {e}")
    
    def clasificar_texto(self, texto):
        """Clasifica el texto usando la API"""
        key = "7c904390-5f5a-11f0-956b-8fce67ed1d2b19815531-417e-40ba-9489-5682001f3a0a"
        url = f"https://machinelearningforkids.co.uk/api/scratch/{key}/classify"
        
        try:
            response = requests.get(url, params={"data": texto}, timeout=10)
            if response.ok:
                responseData = response.json()
                return responseData[0] if responseData else None
            else:
                self.agregar_log(f"Error en API: {response.status_code}")
                return None
        except requests.exceptions.RequestException as e:
            self.agregar_log(f"Error de conexión: {e}")
            return None
    
    def actualizar_texto_reconocido(self, texto):
        """Actualiza el texto reconocido en la interfaz"""
        self.texto_reconocido.delete("1.0", "end")
        self.texto_reconocido.insert("1.0", texto)
        
        # Mostrar confirmación de comando reconocido
        self.estado_comando.configure(text=f"✅ Comando reconocido: '{texto}'")
        self.root.after(2000, self.limpiar_estado_comando)  # Limpiar después de 2 segundos
    
    def actualizar_clasificacion(self, resultado):
        """Actualiza el resultado de clasificación en la interfaz"""
        label = resultado.get("class_name", "Desconocido")
        confidence = resultado.get("confidence", 0)
        
        self.resultado_clasificacion.delete("1.0", "end")
        self.resultado_clasificacion.insert("1.0", 
            f"Comando: {label}\nConfianza: {confidence}%")
    
    def ejecutar_comando(self, resultado):
        """Ejecuta el comando en Arduino"""
        command = resultado.get("class_name", "")
        confidence = resultado.get("confidence", 0)
        
        if not self.ser:
            self.agregar_log("Arduino no conectado")
            return
        
        if confidence > 70:
            comandos = {
                "Enciende_luz": "💡 LED ENCENDIDO",
                "Apaga_luz": "💡 LED APAGADO",
                "Enciende_bocina": "🔊 BOCINA ENCENDIDA",
                "Apaga_bocina": "🔊 BOCINA APAGADA",
                "Adelante_motor": "🚗 MOTORES HACIA ADELANTE",
                "Atras_motor": "🚗 MOTORES HACIA ATRÁS",
                "Detener_motor": "🚗 MOTORES DETENIDOS"
            }
            
            if command in comandos:
                # Mostrar estado de espera
                self.estado_comando.configure(text="⏳ Ejecutando comando...")
                
                try:
                    self.ser.write(f"{command}\n".encode())
                    self.ser.flush()
                    time.sleep(0.1)
                    
                    # Mostrar confirmación de acción completada
                    self.estado_comando.configure(text=f"✅ {comandos[command]}")
                    self.agregar_log(comandos[command])
                    
                    # Limpiar estado después de 3 segundos
                    self.root.after(3000, self.limpiar_estado_comando)
                    
                except Exception as e:
                    self.estado_comando.configure(text="❌ Error ejecutando comando")
                    self.agregar_log(f"Error enviando comando: {e}")
                    # Limpiar error después de 3 segundos
                    self.root.after(3000, self.limpiar_estado_comando)
            else:
                self.estado_comando.configure(text="❌ Comando no reconocido")
                self.agregar_log(f"Comando no reconocido: {command}")
                # Limpiar error después de 3 segundos
                self.root.after(3000, self.limpiar_estado_comando)
        else:
            self.estado_comando.configure(text=f"⚠️ Confianza insuficiente ({confidence}%)")
            self.agregar_log(f"Confianza insuficiente ({confidence}%) para ejecutar acción")
            # Limpiar advertencia después de 3 segundos
            self.root.after(3000, self.limpiar_estado_comando)
    
    def limpiar_estado_comando(self):
        """Limpia el estado del comando"""
        self.estado_comando.configure(text="")
    
    def agregar_log(self, mensaje):
        """Agrega un mensaje al log"""
        timestamp = time.strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {mensaje}\n"
        
        self.logs_text.insert("end", log_entry)
        self.logs_text.see("end")
    
    def ejecutar(self):
        """Ejecuta la aplicación"""
        self.root.mainloop()

if __name__ == "__main__":
    app = ControlVozGUI()
    app.ejecutar() 