import smtplib
import pandas as pd
import os
import time
from email.message import EmailMessage

def enviar_correos():
    print("AUTOMATIZADOR DE CORREOS")
    
    # 1. Configuración de Credenciales
    usuario = input("📧 Tu correo de Gmail: ").strip()
    clave = input("🔑 Tu Clave de Aplicación (16 letras): ").replace(" ", "").strip()

    # 2. Configuración del Mensaje
    print("\n📝 REDACCIÓN DEL MENSAJE")
    asunto = input("📌 Asunto del correo: ")
    print("💬 Escribe el mensaje (Presiona Enter, luego Ctrl+Z y Enter):")
    cuerpo_base = ""
    while True:
        try:
            linea = input()
            cuerpo_base += linea + "\n"
        except EOFError:
            break

    # 3. Cargar Base de Datos
    try:
        df = pd.read_csv('contactos.csv')
        # Limpieza rápida: eliminar filas donde el correo sea nulo
        df = df.dropna(subset=['Correo'])
    except FileNotFoundError:
        print("❌ Error: No se encontró el archivo 'contactos.csv'.")
        return

    # 4. Conexión al Servidor de Gmail
    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(usuario, clave)
        
        print(f"\n🚀 Iniciando envío a {len(df)} contactos...")
        
        for index, fila in df.iterrows():
            msg = EmailMessage()
            msg['Subject'] = asunto
            msg['From'] = usuario
            msg['To'] = fila['Correo']
            
            # Personalización del mensaje
            nombre = fila['Nombre'] if 'Nombre' in df.columns else "Cliente"
            cuerpo_personalizado = f"Hola {nombre},\n\n{cuerpo_base}"
            msg.set_content(cuerpo_personalizado)

            # 5. Adjuntar archivos (si existe la carpeta)
            if os.path.exists('adjuntos'):
                for archivo in os.listdir('adjuntos'):
                    ruta_archivo = os.path.join('adjuntos', archivo)
                    with open(ruta_archivo, 'rb') as f:
                        contenido = f.read()
                        msg.add_attachment(contenido, maintype='application', 
                                         subtype='octet-stream', filename=archivo)

            # Enviar
            server.send_message(msg)
            print(f" ✅ Enviado a: {fila['Correo']}")
            
            # Pausa de seguridad (1 segundo entre correos)
            time.sleep(1)

        server.quit()
        print("\n✨ ¡Proceso completado con éxito!")

    except Exception as e:
        print(f"\n❌ Error crítico: {e}")

if __name__ == "__main__":
    enviar_correos()