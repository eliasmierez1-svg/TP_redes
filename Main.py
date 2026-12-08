from fastapi import FastAPI, status
from pydantic import BaseModel
from typing import List, Optional
import JsonFunctionsGet, JsonFunctionsPost, JsonFunctionsDelete

app = FastAPI()

class PersonajeInput(BaseModel):
    name: str
    gender: str
    species: str
    wand_wood: Optional[str] = ""
    wand_core: Optional[str] = ""
    wand_length: Optional[float] = None
    yearOfBirth: Optional[int] = None
    cualidades: List[str] = []
    patronus: Optional[str] = ""
    grupo: str = "otro" 

@app.get("/get_data")
def get_data():
    return JsonFunctionsGet.resumen_datos()

@app.get("/search_character")
def search_character(name: str):
    return JsonFunctionsGet.busqueda_por_nombre(name)

@app.get("/search_wands")
def search_wands(wood: str = None, core: str = None, min_length: float = None):
    return JsonFunctionsGet.buscar_varitas(wood, core, min_length)

@app.get("/demographic_report")
def demographic_report():
    return JsonFunctionsGet.reporte_demografico_casas()

@app.get("/generation_report")
def generation_report(anio_inicio: int, anio_fin: int):
    return JsonFunctionsGet.buscar_por_generacion(anio_inicio, anio_fin)

@app.post("/add_character", status_code=status.HTTP_201_CREATED)
def add_character(datos: PersonajeInput):
    # Ahora le pasas 'datos' (que viene del JSON HTTP) en lugar de usar input()
    return JsonFunctionsPost.agregar_personaje(datos)

@app.get("/opciones_personaje")
def obtener_opciones():
    return {
        "cualidades": [c for lista in JsonFunctionsPost.CUALIDADES_POR_CASA.values() for c in lista],
        "patronus": [p for lista in JsonFunctionsPost.PATRONUS_POR_CASA.values() for p in lista]
    }

@app.delete("/delete_character")
def delete_character(id: str):
    return JsonFunctionsDelete.eliminar_personaje_por_id(id)
