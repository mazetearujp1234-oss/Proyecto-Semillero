from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

from main import orquestador
from src.agents.accion import AgenteAccion

app = FastAPI(
    title="PATITO IA",
    description="Asistente inteligente para campañas de marketing.",
    version="1.0"
)


class Pregunta(BaseModel):
    pregunta: str


class Campania(BaseModel):
    nombre: str
    objetivo: str
    canal: str
    publico: str
    presupuesto: str
    fecha_inicio: str
    fecha_fin: str
    consentimiento: str = ""
    confirmar: bool = False


agente_accion = AgenteAccion()


@app.get("/")
def inicio():
    return {
        "mensaje": "PATITO IA funcionando correctamente."
    }


@app.post("/ask")
def preguntar(datos: Pregunta):

    respuesta = orquestador(datos.pregunta)

    return {
        "pregunta": datos.pregunta,
        "respuesta": respuesta
    }


@app.post("/registrar")
def registrar(datos: Campania):

    datos_dict = datos.dict()

    confirmar = datos_dict.pop("confirmar")

    return agente_accion.registrar(
        datos_dict,
        confirmar=confirmar
    )


if __name__ == "__main__":

    uvicorn.run(
        "app:app",
        host="127.0.0.1",
        port=8000
    )