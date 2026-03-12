"""
Módulo principal de la aplicación.

Este módulo es el punto de entrada de la aplicación de gestión de posts con MongoDB.
Configura el logging, inicializa la interfaz gráfica con Tkinter y ejecuta el bucle principal.
"""

import os  # Importar módulo para operaciones del sistema operativo
import tkinter as tk  # Importar Tkinter para la interfaz gráfica
import logging  # Importar logging para registros de eventos
from Vista.main_view import MainView  # Importar la vista principal

# Crear directorio para logs si no existe
os.makedirs("logs", exist_ok=True)

# Configurar logging básico
logging.basicConfig(
    level=logging.DEBUG,  # Nivel de logging: DEBUG
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",  # Formato de los mensajes
    datefmt="%d/%m/%Y - %H:%M:%S",  # Formato de fecha y hora
    handlers=[
        logging.FileHandler("logs/app.log", mode="a"),  # Handler para archivo de log
        logging.StreamHandler()  # Handler para consola
    ]
)

logger = logging.getLogger(__name__)  # Logger para este módulo

APPNAME = "Entrega SI: MongoDB"  # Nombre de la aplicación


def main():
    """
    Función principal de la aplicación.

    Inicializa el logging, crea la ventana raíz de Tkinter, instancia MainView,
    y ejecuta el bucle principal de la aplicación.
    Maneja excepciones durante la inicialización y ejecución.
    """
    logger.debug("Inicializando aplicación...")

    try:
        # Crear la ventana raíz de Tkinter
        root = tk.Tk()
        root.title(APPNAME)
        logger.info("Root cargado correctamente.")
    except Exception:
        logger.exception("ERROR CARGANDO ROOT")
        return

    try:
        # Instanciar la vista principal
        MainView(root)
        logger.info("MainView cargado correctamente.")
    except Exception:
        logger.exception("ERROR CARGANDO MAINVIEW")
        return

    logger.info(f"Ejecutando {APPNAME}...")

    try:
        # Ejecutar el bucle principal de Tkinter
        root.mainloop()
    except Exception:
        logger.exception("ERROR DURANTE EJECUCIÓN DE LA APLICACIÓN")
    finally:
        logger.info("Aplicación cerrada.")
        print("|v| Juan S.G. Castellanos |v|.")
        
if __name__ == "__main__":
    main()