# equipos.py
from archivos import cargar_datos, guardar_datos

ARCHIVO_EQUIPOS = "equipos.json"

def registrar_equipo():
    print("\n--- Registrar nuevo equipo ---")
    equipos = cargar_datos(ARCHIVO_EQUIPOS)

    codigo = input("Código del equipo: ").strip()
    if not codigo:
        print("  Error: el código no puede estar vacío.")
        return

    if any(e["codigo"].lower() == codigo.lower() for e in equipos):
        print(f"  Error: ya existe un equipo con el código '{codigo}'.")
        return

    tipo = input("Tipo (Laptop, Tablet, Proyector, etc.): ").strip()
    marca = input("Marca: ").strip()
    modelo = input("Modelo: ").strip()

    if not tipo or not marca or not modelo:
        print("  Error: todos los campos son obligatorios.")
        return

    nuevo_equipo = {
        "codigo": codigo, "tipo": tipo, "marca": marca,
        "modelo": modelo, "estado": "Disponible",
    }
    equipos.append(nuevo_equipo)

    if guardar_datos(ARCHIVO_EQUIPOS, equipos):
        print(f"  Equipo '{codigo}' registrado correctamente.")

def listar_equipos():
    print("\n--- Listado de equipos ---")
    equipos = cargar_datos(ARCHIVO_EQUIPOS)

    if not equipos:
        print("  No hay equipos registrados todavía.")
        return

    print(f"{'Código':<10} {'Tipo':<12} {'Marca':<12} {'Modelo':<15} {'Estado':<12}")
    print("-" * 63)
    for equipo in equipos:
        print(f"{equipo['codigo']:<10} {equipo['tipo']:<12} {equipo['marca']:<12} "
              f"{equipo['modelo']:<15} {equipo['estado']:<12}")

def buscar_equipo(codigo):
    equipos = cargar_datos(ARCHIVO_EQUIPOS)
    for equipo in equipos:
        if equipo["codigo"].lower() == codigo.lower():
            return equipo
    return None

def actualizar_estado_equipo(codigo, nuevo_estado):
    equipos = cargar_datos(ARCHIVO_EQUIPOS)
    for equipo in equipos:
        if equipo["codigo"].lower() == codigo.lower():
            equipo["estado"] = nuevo_estado
            guardar_datos(ARCHIVO_EQUIPOS, equipos)
            return True
    return False