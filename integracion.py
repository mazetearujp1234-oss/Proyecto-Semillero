from main import orquestador

def pruebas_integracion():
    preguntas = [
        "¿Puedo usar el logo de Patito S.A. en fondo oscuro?",
        "Qué KPIs debo reportar en una campaña de leads en redes sociales",
        "¿Puedo enviar email a clientes sin consentimiento?"
    ]

    for i, pregunta in enumerate(preguntas, start=1):
        print(f"\n---- PRUEBA {i} ----")
        respuesta = orquestador(pregunta)
        print(f"Pregunta: {pregunta}")
        print(f"Respuesta: {respuesta}\n")

if __name__ == "__main__":
    pruebas_integracion()
