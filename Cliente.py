import json
import requests

# En Etapa 3 usa localhost; en Etapa 5 cámbialo a la IP del Host Servidor (ej. "http://192.168.1.15:8000")
BASE_URL = "http://127.0.0.1:8000"

def mostrar_respuesta(respuesta):
    print(f"\n[Código HTTP: {respuesta.status_code}]")
    try:
        datos = respuesta.json()
        print(json.dumps(datos, indent=4, ensure_ascii=False))
    except ValueError:
        print(respuesta.text)

def opcion_resumen():
    resp = requests.get(f"{BASE_URL}/get_data")
    mostrar_respuesta(resp)

def opcion_buscar_nombre():
    nombre = input("Ingrese el nombre del personaje: ").strip()
    resp = requests.get(f"{BASE_URL}/search_character", params={"name": nombre})
    mostrar_respuesta(resp)

def opcion_buscar_varitas():
    madera = input("Madera (Enter para omitir): ").strip() or None
    nucleo = input("Núcleo (Enter para omitir): ").strip() or None
    largo_str = input("Largo mínimo en pulgadas (Enter para omitir): ").strip()
    min_length = float(largo_str) if largo_str else None

    params = {}
    if madera:
        params["wood"] = madera
    if nucleo:
        params["core"] = nucleo
    if min_length is not None:
        params["min_length"] = min_length

    resp = requests.get(f"{BASE_URL}/search_wands", params=params)
    mostrar_respuesta(resp)

def opcion_reporte_demografico():
    resp = requests.get(f"{BASE_URL}/demographic_report")
    mostrar_respuesta(resp)

def opcion_reporte_generacional():
    inicio = int(input("Año de inicio (ej. 1975): "))
    fin = int(input("Año de fin (ej. 1985): "))
    resp = requests.get(f"{BASE_URL}/generation_report", params={"anio_inicio": inicio, "anio_fin": fin})
    mostrar_respuesta(resp)

def opcion_agregar_personaje():
    # Si creaste el endpoint GET /opciones_personaje, las traemos y mostramos obligatoriamente
    resp_op = requests.get(f"{BASE_URL}/opciones_personaje")
    if resp_op.status_code == 200:
        op = resp_op.json()
        print("\n--- OPCIONES DISPONIBLES ---")
        print("Cualidades:", ", ".join(op["cualidades"]))
        print("Patronus:  ", ", ".join(op["patronus"]))
        print("----------------------------")

    nombre = input("Nombre del personaje: ").strip()
    genero = input("Género (male/female): ").strip()
    especie = input("Especie (ej. human, giant, half-giant): ").strip()
    madera = input("Madera de la varita: ").strip()
    nucleo = input("Núcleo de la varita: ").strip()
    largo_str = input("Largo de la varita (Enter para omitir): ").strip()
    largo = float(largo_str) if largo_str else None
    anio_str = input("Año de nacimiento (Enter para omitir): ").strip()
    anio = int(anio_str) if anio_str else None

    cualidades = [
        c.strip().lower()
        for c in input("Cualidades separadas por coma: ").split(",")
        if c.strip()
    ]
    patronus = input("Patronus: ").strip().lower()
    grupo = input("Grupo (hogwartsStudent / hogwartsStaff / otro): ").strip()

    payload = {
        "name": nombre,
        "gender": genero,
        "species": especie,
        "wand_wood": madera,
        "wand_core": nucleo,
        "wand_length": largo,
        "yearOfBirth": anio,
        "cualidades": cualidades,
        "patronus": patronus,
        "grupo": grupo
    }

    # Nota: En Etapa 4 agregaremos auth=(usuario, password) aquí
    resp = requests.post(f"{BASE_URL}/add_character", json=payload)
    mostrar_respuesta(resp)

def opcion_eliminar_personaje():
    id_personaje = input("Ingrese el ID (UUID) del personaje a eliminar: ").strip()
    # Nota: En Etapa 4 agregaremos auth=(usuario, password) aquí
    resp = requests.delete(f"{BASE_URL}/delete_character", params={"id": id_personaje})
    mostrar_respuesta(resp)

def menu():
    while True:
        print("\n" + "=" * 42)
        print("   CLIENTE API - UNIVERSO HARRY POTTER")
        print("=" * 42)
        print("1. Ver resumen de la base de datos (GET)")
        print("2. Buscar personaje por nombre (GET)")
        print("3. Buscar varitas por especificaciones (GET)")
        print("4. Ver reporte demográfico por casa (GET)")
        print("5. Buscar por generación / año de nacimiento (GET)")
        print("6. Crear nuevo personaje - Sombrero Seleccionador (POST)")
        print("7. Eliminar personaje por ID (DELETE)")
        print("0. Salir")
        print("=" * 42)

        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                opcion_resumen()
            elif opcion == "2":
                opcion_buscar_nombre()
            elif opcion == "3":
                opcion_buscar_varitas()
            elif opcion == "4":
                opcion_reporte_demografico()
            elif opcion == "5":
                opcion_reporte_generacional()
            elif opcion == "6":
                opcion_agregar_personaje()
            elif opcion == "7":
                opcion_eliminar_personaje()
            elif opcion == "0":
                print("Saliendo del cliente...")
                break
            else:
                print("Opción inválida. Intente nuevamente.")
        except requests.exceptions.ConnectionError:
            print(f"\n[ERROR] No se pudo conectar con el servidor en {BASE_URL}. Verifica que Uvicorn esté corriendo.")
        except ValueError:
            print("\n[ERROR] Ingresaste un dato numérico con formato inválido.")

if __name__ == "__main__":
    menu()
