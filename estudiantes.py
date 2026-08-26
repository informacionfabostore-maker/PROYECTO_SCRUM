from archivos import cargar_datos, guardar_datos

ARCHIVO_ESTUDIANTES = "estudiantes.json"

def _correo_valido(correo):
    if "@" not in correo:
        return False
    usuario, _, dominio = correo.partition("@")
    return bool(usuario) and "." in dominio and not dominio.startswith(".")

def registrar_estudiante():
    print("\n--- Registrar nuevo estudiante ---")
    estudiantes = cargar_datos(ARCHIVO_ESTUDIANTES)

    documento = input("Documento: ").strip()
    if not documento:
        print("  Error: el documento no puede estar vacío.")
        return

    if any(e["documento"] == documento for e in estudiantes):
        print(f"  Error: ya existe un estudiante con el documento '{documento}'.")
        return

    nombre = input("Nombre completo: ").strip()
    correo = input("Correo: ").strip()
    programa = input("Programa académico: ").strip()

    if not nombre or not correo or not programa:
        print("  Error: todos los campos son obligatorios.")
        return

    if not _correo_valido(correo):
        print("  Error: el correo no tiene un formato válido.")
        return

    nuevo_estudiante = {
        "documento": documento, "nombre": nombre,
        "correo": correo, "programa": programa,
    }
    estudiantes.append(nuevo_estudiante)

    if guardar_datos(ARCHIVO_ESTUDIANTES, estudiantes):
        print(f"  Estudiante '{nombre}' registrado correctamente.")

def buscar_estudiante(documento):
    estudiantes = cargar_datos(ARCHIVO_ESTUDIANTES)
    for estudiante in estudiantes:
        if estudiante["documento"] == documento:
            return estudiante
    return Nonefrom archivos import cargar_datos, guardar_datos

ARCHIVO_ESTUDIANTES = "estudiantes.json"

def _correo_valido(correo):
    if "@" not in correo:
        return False
    usuario, _, dominio = correo.partition("@")
    return bool(usuario) and "." in dominio and not dominio.startswith(".")

def registrar_estudiante():
    print("\n--- Registrar nuevo estudiante ---")
    estudiantes = cargar_datos(ARCHIVO_ESTUDIANTES)

    documento = input("Documento: ").strip()
    if not documento:
        print("  Error: el documento no puede estar vacío.")
        return

    if any(e["documento"] == documento for e in estudiantes):
        print(f"  Error: ya existe un estudiante con el documento '{documento}'.")
        return

    nombre = input("Nombre completo: ").strip()
    correo = input("Correo: ").strip()
    programa = input("Programa académico: ").strip()

    if not nombre or not correo or not programa:
        print("  Error: todos los campos son obligatorios.")
        return

    if not _correo_valido(correo):
        print("  Error: el correo no tiene un formato válido.")
        return

    nuevo_estudiante = {
        "documento": documento, "nombre": nombre,
        "correo": correo, "programa": programa,
    }
    estudiantes.append(nuevo_estudiante)

    if guardar_datos(ARCHIVO_ESTUDIANTES, estudiantes):
        print(f"  Estudiante '{nombre}' registrado correctamente.")

def buscar_estudiante(documento):
    estudiantes = cargar_datos(ARCHIVO_ESTUDIANTES)
    for estudiante in estudiantes:
        if estudiante["documento"] == documento:
            return estudiante
    return None