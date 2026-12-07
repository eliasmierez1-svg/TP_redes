import json
import requests

URL = "https://hp-api.onrender.com/api/characters"
ARCHIVO = "personajes_hp.json"

# 1. Descargar y guardar localmente
respuesta = requests.get(URL)
if respuesta.status_code == 200:
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(respuesta.json(), f, indent=4, ensure_ascii=False)
    print(f"Dataset guardado exitosamente en {ARCHIVO}\n")

# 2. Leer desde disco y analizar estructura para el informe
with open(ARCHIVO, "r", encoding="utf-8") as f:
    personajes = json.load(f)

print(f"Total de objetos (personajes): {len(personajes)}")
print("\nPropiedades y tipos de datos (basado en el primer registro):")
for clave, valor in personajes[0].items():
    print(f"  - {clave}: {type(valor).__name__} (Ejemplo: {valor})")
    
