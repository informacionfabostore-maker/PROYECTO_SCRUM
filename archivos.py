#Manejo de archivos


import json
import os

RUTA_DATOS = "datos"

def _ruta_completa(nombre_archivo):
    return os.path.join(RUTA_DATOS, nombre_archivo)

def cargar_datos(nombre_archivo):
    ruta = _ruta_completa(nombre_archivo)
    if not os.path.exists(RUTA_DATOS):
        os.makedirs(RUTA_DATOS)
    if not os.path.exists(ruta):
        return []
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read().strip()
            if not contenido:
                return []
            return json.loads(contenido)
    except (json.JSONDecodeError, IOError) as error:
        print(f"  Aviso: no se pudo leer {nombre_archivo} ({error}). Se usará lista vacía.")
        return []

def guardar_datos(nombre_archivo, datos):
    ruta = _ruta_completa(nombre_archivo)
    if not os.path.exists(RUTA_DATOS):
        os.makedirs(RUTA_DATOS)
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        return True
    except IOError as error:
        print(f"  Error al guardar {nombre_archivo}: {error}")
        return False