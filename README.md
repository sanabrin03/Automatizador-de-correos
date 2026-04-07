# Automatizador de correos en Gmail

Herramienta en Python para el envío masivo de correos electrónicos a través de los servidores de Google.

## Características
- **Alta Compatibilidad:** Optimizado exclusivamente para Gmail.
- **Personalización Automática:** Saludos dinámicos basados en el nombre del contacto.
- **Soporte de Adjuntos:** Envío automático de todos los archivos en la carpeta `adjuntos`.
- **Seguridad:** Utiliza Contraseñas de Aplicación de Google para proteger tu cuenta principal.

## Guía de Inicio Rápido
1. **Preparar Base de Datos:** Crea un archivo `contactos.csv` con las columnas `Nombre` y `Correo`.
2. **Archivos Adjuntos:** Coloca cualquier documento o imagen en una carpeta llamada `adjuntos`.
3. **Ejecución:**
   - Si eres desarrollador: Ejecuta `python enviador.py`.
   - Si prefieres la versión fácil: Usa el archivo `.exe` generado.

## Requisitos de Google
Para que el script funcione, debes tener activa la **Verificación en 2 pasos** y generar una **Contraseña de Aplicación** específica desde tu cuenta de Google.


*Proyecto desarrollado con fines educativos y de productividad.*