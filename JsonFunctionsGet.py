import json
import uuid

def resumen_datos(archivo="personajes_hp.json"):
    """
    Función para leer un archivo JSON y generar un resumen de los datos.
    
    Parámetros:
    archivo (str): Ruta del archivo JSON a analizar.
    
    Retorna:
    dict: Resumen de los datos con el total de objetos y las propiedades con sus tipos de datos.
    """
    with open(archivo, "r", encoding="utf-8") as f:
        personajes = json.load(f)

    resumen = {
        "total_objetos": len(personajes),
        "propiedades": {}
    }

    if personajes:
        for clave, valor in personajes[0].items():
            resumen["propiedades"][clave] = {
                "tipo": type(valor).__name__,
                "ejemplo": valor
            }
    return resumen


def busqueda_por_nombre(nombre_buscado=None):
    """
    Función para buscar un personaje por su nombre en una lista de personajes.
    
    Parámetros:
    personajes (list): Lista de diccionarios que representan personajes.
    nombre_buscado (str): Nombre del personaje a buscar.
    
    Retorna:
    dict o None: Diccionario del personaje encontrado o None si no se encuentra.
    """
    with open("personajes_hp.json", "r", encoding="utf-8") as f:
        personajes = json.load(f)

    encontrados = [
        p for p in personajes 
        if nombre_buscado.lower() in p.get("name", "").lower()
    ]
    return encontrados


def buscar_varitas(madera=None, nucleo=None, min_largo=None):
    with open("personajes_hp.json", "r", encoding="utf-8") as f:
        personajes = json.load(f)

    resultados = []
    for p in personajes:
        varita = p.get("wand") or {}
        largo = varita.get("length")
        
        if madera and madera.lower() not in (varita.get("wood") or "").lower():
            continue
        if nucleo and nucleo.lower() not in (varita.get("core") or "").lower():
            continue
        if min_largo is not None and (largo is None or float(largo) < min_largo):
            continue
            
        resultados.append({
            "nombre": p["name"],
            "varita": varita
        })
    return resultados


def reporte_demografico_casas():
    with open("personajes_hp.json", "r", encoding="utf-8") as f:
        personajes = json.load(f)

    reporte = {}
    for p in personajes:
        casa = p.get("house") or "Sin casa"
        if casa not in reporte:
            reporte[casa] = {"total": 0, "vivos": 0, "estudiantes": 0, "profesores": 0}
        
        reporte[casa]["total"] += 1
        if p.get("alive"):
            reporte[casa]["vivos"] += 1
        if p.get("hogwartsStudent"):
            reporte[casa]["estudiantes"] += 1
        if p.get("hogwartsStaff"):
            reporte[casa]["profesores"] += 1

    # Calculamos porcentaje de supervivencia por casa
    for casa, datos in reporte.items():
        datos["tasa_supervivencia_%"] = round((datos["vivos"] / datos["total"]) * 100, 1)

    return reporte

def buscar_por_generacion(anio_inicio: int, anio_fin: int):
    with open("personajes_hp.json", "r", encoding="utf-8") as f:
        personajes = json.load(f)

    filtrados = [
        {
            "name": p["name"],
            "yearOfBirth": p["yearOfBirth"],
            "edad_en_2026": 2026 - p["yearOfBirth"] if p.get("alive") else "Fallecido",
            "house": p.get("house") or "Sin casa"
        }
        for p in personajes
        if isinstance(p.get("yearOfBirth"), int) and anio_inicio <= p["yearOfBirth"] <= anio_fin
    ]
    return sorted(filtrados, key=lambda x: x["yearOfBirth"])

