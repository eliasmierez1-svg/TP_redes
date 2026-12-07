import uuid
import random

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

    # 1. Sumar 2 puntos por cada cualidad que coincida con la lista de cada casa
    for c in cualidades_usuario:
        c_limpia = c.strip().lower()
        for casa, lista_cualidades in CUALIDADES_POR_CASA.items():
            if c_limpia in lista_cualidades:
                puntajes[casa] += 2

    # 2. Sumar 2 puntos según el patronus elegido
    p_limpio = patronus_usuario.strip().lower()
    for casa, lista_patronus in PATRONUS_POR_CASA.items():
        if p_limpio in lista_patronus:
            puntajes[casa] += 2

    # 3. Bonus de 1 punto por núcleo de varita
    nucleo = varita_nucleo.strip().lower()
    if "phoenix" in nucleo or "fenix" in nucleo:
        puntajes["Gryffindor"] += 1
    elif "dragon" in nucleo:
        puntajes["Slytherin"] += 1
    elif "unicorn" in nucleo or "unicornio" in nucleo:
        puntajes["Hufflepuff"] += 1
        puntajes["Ravenclaw"] += 1

    # Elegir la casa con mayor puntaje (desempatando al azar si hay igualdad)
    max_puntos = max(puntajes.values())
    mejores_casas = [casa for casa, pts in puntajes.items() if pts == max_puntos]
    return random.choice(mejores_casas)

def crear_personaje():
    id_personaje = str(uuid.uuid4())
    nombre = input("Ingrese el nombre del personaje: ")
    genero = input("Ingrese el género del personaje (male/female): ")
    varita_madera = input("Ingrese la madera de la varita: ")
    varita_nucleo = input("Ingrese el núcleo de la varita: ")
    varita_largo = float(input("Ingrese el largo de la varita (en pulgadas): "))
    anio_nacimiento = int(input("Ingrese el año de nacimiento del personaje: "))

    # --- Selección de Cualidades con ayuda '?' ---
    todas_cualidades = [c for lista in CUALIDADES_POR_CASA.values() for c in lista]
    entrada_cualidades = input("Ingrese las cualidades separadas por comas (? para ver opciones): ")
    if "?" in entrada_cualidades:
        print("Cualidades posibles:", ", ".join(todas_cualidades))
        entrada_cualidades = input("Ingrese las cualidades separadas por comas: ")
    cualidades = [c.strip().lower() for c in entrada_cualidades.split(",") if c.strip()]

    # --- Selección de Patronus con ayuda '?' ---
    todos_patronus = [p for lista in PATRONUS_POR_CASA.values() for p in lista]
    patronus = input("Ingrese el patronus del personaje (? para ver opciones): ").strip().lower()
    if "?" in patronus:
        print("Patronus posibles:", ", ".join(todos_patronus))
        patronus = input("Ingrese el patronus del personaje: ").strip().lower()

    # --- Grupo (lo mapeamos a los booleanos reales del JSON de Harry Potter) ---
    grupo = input("Ingrese el grupo del personaje (hogwartsStudent/hogwartsStaff/otro): ").strip()
    es_estudiante = (grupo == "hogwartsStudent")
    es_staff = (grupo == "hogwartsStaff")

    # --- El Sombrero Seleccionador asigna la casa ---
    casa_asignada = calcular_casa(cualidades, patronus, varita_nucleo)

    # Armamos el objeto respetando exactamente la estructura del JSON original
    nuevo_personaje = {
        "id": id_personaje,
        "name": nombre,
        "alternate_names": [],
        "species": "human",
        "gender": genero,
        "house": casa_asignada,
        "dateOfBirth": None,
        "yearOfBirth": anio_nacimiento,
        "wizard": True,
        "ancestry": "",
        "eyeColour": "",
        "hairColour": "",
        "wand": {
            "wood": varita_madera,
            "core": varita_nucleo,
            "length": varita_largo
        },
        "patronus": patronus,
        "hogwartsStudent": es_estudiante,
        "hogwartsStaff": es_staff,
        "actor": "",
        "alive": True,
        "image": ""
    }

    print(f"\n¡El Sombrero Seleccionador ha asignado a {nombre} a {casa_asignada}!")
    return nuevo_personaje

print("Bienvenido al sistema de creación de personajes de Harry Potter.")
print("Por favor, ingrese los detalles del personaje que desea crear.")
print("Puede usar '?' para ver las opciones de cualidades y patronus.\n")
nuevo_personaje = crear_personaje()
print(f"\nPersonaje creado con éxito: {nuevo_personaje['name']}")
