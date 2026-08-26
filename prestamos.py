from datetime import date

from archivos import cargar_datos, guardar_datos
from equipos import buscar_equipo, actualizar_estado_equipo
from estudiantes import buscar_estudiante

ARCHIVO_PRESTAMOS = "prestamos.json"

def registrar_prestamo():
    """HU04 - parte de validación (Desarrollador 2)."""
    print("\n--- Registrar préstamo ---")

    documento = input("Documento del estudiante: ").strip()
    estudiante = buscar_estudiante(documento)
    if not estudiante:
        print(f"  Error: no existe un estudiante con el documento '{documento}'. "
              f"Regístralo primero.")
        return

    codigo = input("Código del equipo: ").strip()
    equipo = buscar_equipo(codigo)
    if not equipo:
        print(f"  Error: no existe un equipo con el código '{codigo}'.")
        return

    if equipo["estado"] != "Disponible":
        print(f"  Error: el equipo '{codigo}' no está disponible actualmente "
              f"(estado: {equipo['estado']}).")
        return

    # TODO (Dev3): guardar el préstamo en prestamos.json y actualizar
    # el estado del equipo a "Prestado". Pendiente de integrar.
    print("  Validación superada. Falta completar el guardado del préstamo.")