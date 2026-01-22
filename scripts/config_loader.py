"""
Nombre: config_loader.py
Descripción: Carga y validación de rutas externas para las fuentes
Autor: Miller López
"""

import json
import os
import logging
from typing import Dict, Any

def cargar_config_avicena() -> Dict[str, Any]:
    """
    Lee la configuración de Avicena y valida la existencia del directorio
    """
    # Obtenemos la ruta de la carpeta donde vive este script
    base_path = os.path.dirname(__file__)
    # Construimos la ruta hacia el JSON (scripts/settings/config_rutas.json)
    ruta_json = os.path.join(base_path, "settings", "config_rutas.json")

    try:
        with open(ruta_json, 'r', encoding='utf-8') as f:
            config = json.load(f)

            # Validación de la ruta
            ruta_avicena = config['fuentes']['avicena']['directorio']
            
            if not os.path.exists(ruta_avicena):
                logging.error(f"RUTA NO ACCESIBLE: {ruta_avicena}")
                print(f"Alerta: No se puede acceder a la carpeta de Avicena: {ruta_avicena}")
            else:
                logging.info("Configuración de Avicena cargada  y validada correctamente.")

            return config
    except FileNotFoundError:
        print(f"Error inesperado: No se encontro el archivo {ruta_json}")
    except Exception as e:
        print(f"Error inesperado al cargar la configuración: {e}")
        raise

# Variable global para importar en los notebooks
CONFIG_SISTEMA = cargar_config_avicena()