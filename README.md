# PATITO IA

Asistente inteligente para campañas de marketing desarrollado con LangChain, Google Gemini, ChromaDB y FastAPI.

---

# Tecnologías utilizadas

- Python 3.11
- LangChain
- Google Gemini
- ChromaDB
- FastAPI
- Uvicorn

---

# Instalación

## 1. Descargar el proyecto

Clonar el repositorio o descomprimir el archivo ZIP.

```bash
git clone <repositorio>
```

---

## 2. Crear el entorno virtual

```bash
python -m venv .venv
```

---

## 3. Activar el entorno virtual

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

---

## 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 5. Configurar la API Key

Crear un archivo llamado `.env` en la raíz del proyecto con el siguiente contenido:

```text
GOOGLE_API_KEY=TU_API_KEY
```

---

## 6. Ejecutar la aplicación

Puede ejecutarse de cualquiera de las siguientes formas:

```bash
python app.py
```

o

```bash
uvicorn app:app --reload
```

---

## 7. Abrir la documentación Swagger

Abrir el navegador y acceder a:

```
http://127.0.0.1:8000/docs
```

Desde Swagger se pueden probar todos los endpoints de la API.

---

# Arquitectura del sistema

El sistema está compuesto por tres agentes especializados que consultan diferentes bases documentales:

- Agente de Marca
- Agente de Campañas
- Agente de Cumplimiento Publicitario

Un orquestador analiza automáticamente cada pregunta del usuario y la dirige al agente más adecuado. La recuperación de información se realiza mediante ChromaDB y los documentos son procesados utilizando Google Gemini a través de LangChain.

---

# Funcionalidades

- Consulta del Manual de Marca.
- Consulta de KPIs para campañas de marketing.
- Consulta de lineamientos de Cumplimiento Publicitario.
- Orquestación automática de preguntas.
- API REST desarrollada con FastAPI.
- Documentación automática mediante Swagger.
- Recuperación de información mediante ChromaDB.
- Generación de respuestas utilizando Google Gemini.

---

# Ejemplos de consultas

- ¿Puedo usar el logo de Patito S.A. en fondo oscuro?
- ¿Qué KPIs debo reportar en una campaña de leads?
- ¿Puedo enviar email a clientes sin consentimiento?
- Quiero hacer una campaña de email usando un logo blanco.

---

# Estructura del proyecto

```text
PatitoIA/
│
├── app.py
├── main.py
├── config.py
├── generar_embeddings.py
├── integracion.py
├── test_orquestador.py
├── requirements.txt
├── requirements-dev.txt
├── README.md
├── .env
│
├── src/
│   ├── agents/
│   │   └── accion.py
│   │
│   ├── data/
│   │   ├── 01_Manual_de_Marca.txt
│   │   ├── 02_Guia_Campanas_KPIs.txt
│   │   └── 03_Cumplimiento_Publicitario.txt
│   │
│   └── orchestrator/
│       └── router.py
```

---


# Integrantes

**Integrantes del grupo:**

- AVILA MOREIRA JUAN PABLO
- FERRIN VEGA JOHN ERICK
- MACIAS RONQUILLO DAVIS ALEXANDER

Proyecto académico desarrollado utilizando LangChain, Google Gemini, ChromaDB y FastAPI.
# Link del video: https://drive.google.com/file/d/1VyzntL_tY5cQHmeUP_ObZOvvr7OvFIZ5/view?usp=sharing
