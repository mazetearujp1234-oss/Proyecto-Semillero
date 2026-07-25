import gradio as gr
import requests

# URL de tu FastAPI real
URL_ASK = "http://127.0.0.1:8000/ask"
URL_REGISTRAR = "http://127.0.0.1:8000/registrar"


def realizar_consulta(pregunta):
    """Maneja las consultas enviadas al Router (Orquestador)."""
    if not pregunta.strip():
        return "Por favor, escriba una consulta válida."

    try:
        # Llama a tu endpoint /ask
        respuesta = requests.post(URL_ASK, json={"pregunta": pregunta})

        if respuesta.status_code == 200:
            data = respuesta.json()
            return f"🤖 [Sistema Orquestador]\n\n{data.get('respuesta', '')}"
        else:
            return f"❌ Error en la API: Código {respuesta.status_code}"

    except Exception as e:
        return f"⚠️ Error de conexión: {str(e)}. ¿Está corriendo tu FastAPI en el puerto 8000?"


def procesar_registro(nombre, objetivo, canal, publico, presupuesto, fecha_inicio, fecha_fin, consentimiento,
                      confirmar):
    """Envía los datos al Agente de Acción para registrar la campaña."""

    # Prepara el JSON exacto que espera tu modelo Pydantic 'Campania'
    datos_campania = {
        "nombre": nombre,
        "objetivo": objetivo,
        "canal": canal,
        "publico": publico,
        "presupuesto": presupuesto,
        "fecha_inicio": fecha_inicio,
        "fecha_fin": fecha_fin,
        "consentimiento": consentimiento,
        "confirmar": confirmar
    }

    try:
        respuesta = requests.post(URL_REGISTRAR, json=datos_campania)

        if respuesta.status_code == 200:
            data = respuesta.json()

            if data.get("ok"):
                return f"✅ ¡Éxito! {data.get('mensaje')}\nID Generado: {data.get('id')}"
            else:
                # Mostrar si faltan datos o si pide confirmación
                mensaje = f"⚠️ Atención: {data.get('mensaje')}\n"
                if "faltantes" in data:
                    mensaje += f"Faltan los siguientes campos: {', '.join(data['faltantes'])}"
                return mensaje
        else:
            return f"❌ Error en la API: Código {respuesta.status_code}"

    except Exception as e:
        return f"⚠️ Error de conexión: {str(e)}"


# ==========================================
# DISEÑO DE LA INTERFAZ DE USUARIO (UI)
# ==========================================
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🤖 Plataforma de Marketing - PATITO S.A")
    gr.Markdown("Asistente inteligente para consultas de lineamientos y registro automatizado de campañas.")

    # --------------------------------------------------
    # PESTAÑA 1: CONSULTAS (Puntos 3 y 6)
    # --------------------------------------------------
    with gr.Tab("💬 Chat "):
        gr.Markdown("### Módulo de Consultas")
        gr.Markdown("Consulte sobre el Manual de Marca, KPIs o Cumplimiento. El orquestador dirigirá su consulta.")

        with gr.Row():
            with gr.Column(scale=1):
                entrada_chat = gr.Textbox(
                    label="Escriba su consulta y presione ENTER",
                    placeholder="Ej: ¿Cuáles son los colores primarios?",
                    lines=1
                )
            with gr.Column(scale=1):
                salida_chat = gr.Textbox(
                    label="Respuesta del Agente",
                    interactive=False,
                    lines=8
                )

        # Al presionar Enter, se envía la consulta
        entrada_chat.submit(
            fn=realizar_consulta,
            inputs=[entrada_chat],
            outputs=[salida_chat]
        )

    # --------------------------------------------------
    # PESTAÑA 2: REGISTRO (Punto 5 - Agente de Acción)
    # --------------------------------------------------
    with gr.Tab("📄 Registro de Campañas"):
        gr.Markdown("### Agente de Acción (Validación y Registro)")
        gr.Markdown(
            "Llene los datos de la campaña. El Agente de Acción validará la información y la registrará en el archivo local.")

        with gr.Row():
            # Formulario de entrada
            with gr.Column(scale=1):
                nombre = gr.Textbox(label="Nombre de la campaña", placeholder="Ej: Campaña Verano")
                objetivo = gr.Textbox(label="Objetivo", placeholder="Ej: Leads")
                canal = gr.Textbox(label="Canal", placeholder="Ej: Email")
                publico = gr.Textbox(label="Público", placeholder="Ej: 25-35 años")
                presupuesto = gr.Textbox(label="Presupuesto ($)", placeholder="Ej: 1000")

                with gr.Row():
                    fecha_inicio = gr.Textbox(label="Fecha Inicio", placeholder="YYYY-MM-DD")
                    fecha_fin = gr.Textbox(label="Fecha Fin", placeholder="YYYY-MM-DD")

                consentimiento = gr.Radio(choices=["Sí", "No", ""], label="Consentimiento (Requerido para Email)")
                confirmar = gr.Checkbox(label="✅ Confirmar registro de campaña")

                boton_registrar = gr.Button("Validar y Registrar", variant="primary")

            # Salida del registro
            with gr.Column(scale=1):
                salida_registro = gr.Textbox(
                    label="Respuesta del Agente de Acción",
                    interactive=False,
                    lines=10
                )

        # Acción del botón
        boton_registrar.click(
            fn=procesar_registro,
            inputs=[nombre, objetivo, canal, publico, presupuesto, fecha_inicio, fecha_fin, consentimiento, confirmar],
            outputs=[salida_registro]
        )

if __name__ == "__main__":
    demo.launch()