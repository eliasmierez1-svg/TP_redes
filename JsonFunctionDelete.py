import json

ARCHIVO_JSON = "personajes_hp.json"

def eliminar_personaje_por_id(id_buscado: str, archivo: str = ARCHIVO_JSON):
    with open(archivo, "r", encoding="utf-8") as f:
        personajes = json.load(f)

    for indice, personaje in enumerate(personajes):
        if personaje.get("id") == id_buscado:
            eliminado = personajes.pop(indice)
            
            # Persistimos la lista actualizada en el archivo JSON
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump(personajes, f, indent=4, ensure_ascii=False)
                
            return eliminado

    return None
