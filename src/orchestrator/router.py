from src.agents.accion import AgenteAccion


class Router:

    def __init__(self, agente_marca, agente_campanas, agente_cumplimiento):
        self.agente_marca = agente_marca
        self.agente_campanas = agente_campanas
        self.agente_cumplimiento = agente_cumplimiento
        self.agente_accion = AgenteAccion()

    def responder(self, pregunta: str):

        pregunta_lower = pregunta.lower()

        respuestas = []
        fuentes = []

        # ==========================
        # AGENTE DE ACCIÓN
        # ==========================
        if "registrar campaña" in pregunta_lower:
            return {
                "tipo": "accion",
                "mensaje": "Para registrar una campaña se requieren los datos obligatorios."
            }

        # ==========================
        # MARCA
        # ==========================
        if any(x in pregunta_lower for x in [
            "logo",
            "marca",
            "color",
            "colores",
            "tipografía"
        ]):

            respuesta = self.agente_marca.invoke(
                {"query": pregunta}
            )["result"]

            respuestas.append(respuesta)
            fuentes.append("Manual de Marca")

        # ==========================
        # CAMPAÑAS
        # ==========================
        if any(x in pregunta_lower for x in [
            "campaña",
            "campañas",
            "kpi",
            "lead",
            "leads",
            "roi",
            "cpl"
        ]):

            respuesta = self.agente_campanas.invoke(
                {"query": pregunta}
            )["result"]

            respuestas.append(respuesta)
            fuentes.append("Guía de Campañas")

        # ==========================
        # CUMPLIMIENTO
        # ==========================
        if any(x in pregunta_lower for x in [
            "consentimiento",
            "email",
            "publicidad",
            "whatsapp",
            "sms"
        ]):

            respuesta = self.agente_cumplimiento.invoke(
                {"query": pregunta}
            )["result"]

            respuestas.append(respuesta)
            fuentes.append("Cumplimiento Publicitario")

        if not respuestas:

            return {
                "tipo": "consulta",
                "respuesta": "No encontré información suficiente.",
                "fuentes": []
            }

        return {
            "tipo": "consulta",
            "respuesta": "\n\n".join(respuestas),
            "fuentes": fuentes
        }