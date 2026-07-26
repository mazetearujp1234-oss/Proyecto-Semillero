import os
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import Chroma
from langchain_google_genai import (
    GoogleGenerativeAIEmbeddings,
    ChatGoogleGenerativeAI,
)
from langchain_classic.chains import RetrievalQA

from src.orchestrator.router import Router

# =====================================
# CARGAR VARIABLES DE ENTORNO
# =====================================
load_dotenv()

# Compatibilidad con tu proyecto actual.
# Si no existe .env utilizará la variable que ya tengas definida.
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# =====================================
# DOCUMENTOS
# =====================================
docs_marca = TextLoader(
    "src/data/01_Manual_de_Marca.txt",
    encoding="utf-8"
).load()

docs_campanas = TextLoader(
    "src/data/02_Guia_Campanas_KPIs.txt",
    encoding="utf-8"
).load()

docs_cumplimiento = TextLoader(
    "src/data/03_Cumplimiento_Publicitario.txt",
    encoding="utf-8"
).load()

# =====================================
# EMBEDDINGS
# =====================================
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=GOOGLE_API_KEY,
)

# =====================================
# VECTOR STORES
# =====================================
vs_marca = Chroma.from_documents(
    docs_marca,
    embeddings,
    collection_name="marca",
)

vs_campanas = Chroma.from_documents(
    docs_campanas,
    embeddings,
    collection_name="campanas",
)

vs_cumplimiento = Chroma.from_documents(
    docs_cumplimiento,
    embeddings,
    collection_name="cumplimiento",
)

# =====================================
# MODELO
# =====================================
llm = ChatGoogleGenerativeAI(
    model="models/gemini-flash-latest",
    google_api_key=GOOGLE_API_KEY,
)

# =====================================
# AGENTES
# =====================================
agente_marca = RetrievalQA.from_chain_type(
    llm,
    retriever=vs_marca.as_retriever()
)

agente_campanas = RetrievalQA.from_chain_type(
    llm,
    retriever=vs_campanas.as_retriever()
)

agente_cumplimiento = RetrievalQA.from_chain_type(
    llm,
    retriever=vs_cumplimiento.as_retriever()
)

# =====================================
# ROUTER
# =====================================
router = Router(
    agente_marca,
    agente_campanas,
    agente_cumplimiento,
)

# =====================================
# ORQUESTADOR
# =====================================
def orquestador(pregunta: str):

    resultado = router.responder(pregunta)

    if resultado["tipo"] == "consulta":
        return resultado["respuesta"]

    return resultado["mensaje"]

# =====================================
# PRUEBAS
# =====================================
if __name__ == "__main__":

    preguntas = [

        "¿Puedo usar el logo de Patito S.A. en fondo oscuro?",

        "¿Qué KPIs debo reportar en una campaña de leads?",

        "¿Puedo enviar email a clientes sin consentimiento?",

        "Quiero hacer una campaña de email usando un logo blanco",

    ]

    for p in preguntas:

        print("=" * 80)
        print("Pregunta:")
        print(p)
        print()

        print(orquestador(p))
        print()