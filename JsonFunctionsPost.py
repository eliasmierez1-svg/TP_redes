import json
import uuid
import random

ARCHIVO_JSON = "personajes_hp.json"

CUALIDADES_POR_CASA = {
    "Gryffindor": ["valiente", "audaz", "caballeroso", "decidido"],
    "Slytherin": ["astuto", "ambicioso", "ingenioso", "determinado"],
    "Ravenclaw": ["inteligente", "creativo", "sabio", "curioso"],
    "Hufflepuff": ["leal", "justo", "compasivo", "respetuoso", "honesto", "paciente"]
}

PATRONUS_POR_CASA = {
    "Gryffindor": ["ciervo", "leon", "fenix", "caballo"],
    "Slytherin": ["serpiente", "dragon", "basilisco", "pantera"],
    "Ravenclaw": ["aguila", "cuervo", "buho", "cisne"],
    "Hufflepuff": ["tejon", "perro", "nutria", "oso"]
}

def calcular_casa(cualidades_usuario: list, patronus_usuario: str, varita_nucleo: str) -> str:
    puntajes = {"Gryffindor": 0, "Slytherin": 0, "Ravenclaw": 0, "Hufflepuff": 0}

    for c in cualidades_usuario:
        c_limpia = c.strip().lower()
        for casa, lista_cualidades in CUALIDADES_POR_CASA.items():
            if c_limpia in lista_cualidades:
                puntajes[casa] += 2

    p_limpio = (patronus_usuario or "").strip().lower()
    for casa, lista_patronus in PATRONUS_POR_CASA.items():
        if p_limpio in lista_patronus:
            puntajes[casa] += 2

    nucleo = (varita_nucleo or "").strip().lower()
    if "phoenix" in nucleo or "fenix" in nucleo:
        puntajes["Gryffindor"] += 1
    elif "dragon" in nucleo:
        puntajes["Slytherin"] += 1
    elif "unicorn" in nucleo or "unicornio" in nucleo:
        puntajes["Hufflepuff"] += 1
        puntajes["Ravenclaw"] += 1

    max_puntos = max(puntajes.values())
    mejores_casas = [casa for casa, pts in puntajes.items() if pts == max_puntos]
    return random.choice(mejores_casas)

def agregar_personaje(datos):
    with open(ARCHIVO_JSON, "r", encoding="utf-8") as f:
        personajes = json.load(f)

    casa_asignada = calcular_casa(datos.cualidades, datos.patronus, datos.wand_core)

    nuevo_personaje = {
        "id": str(uuid.uuid4()),
        "name": datos.name,
        "alternate_names": [],
        "species": datos.species,
        "gender": datos.gender,
        "house": casa_asignada,
        "dateOfBirth": None,
        "yearOfBirth": datos.yearOfBirth,
        "wizard": True,
        "ancestry": "",
        "eyeColour": "",
        "hairColour": "",
        "wand": {
            "wood": datos.wand_wood,
            "core": datos.wand_core,
            "length": datos.wand_length
        },
        "patronus": datos.patronus,
        "hogwartsStudent": (datos.grupo == "hogwartsStudent"),
        "hogwartsStaff": (datos.grupo == "hogwartsStaff"),
        "actor": "",
        "alive": True,
        "image": ""
    }

    personajes.append(nuevo_personaje)

    with open(ARCHIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(personajes, f, indent=4, ensure_ascii=False)

    return {
        "mensaje": f"¡El Sombrero Seleccionador asignó a {datos.name} a {casa_asignada}!",
        "personaje": nuevo_personaje
    }

