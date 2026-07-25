import pytest
from main import orquestador

def test_marca():
    respuesta = orquestador("¿Puedo usar el logo de Patito S.A. en fondo oscuro?")
    assert "logo" in respuesta.lower() or "versión blanca" in respuesta.lower()

def test_campanas():
    respuesta = orquestador("Qué KPIs debo reportar en una campaña de leads en redes sociales")
    assert "kpi" in respuesta.lower() or "leads" in respuesta.lower()

def test_cumplimiento():
    respuesta = orquestador("¿Puedo enviar email a clientes sin consentimiento?")
    assert "no" in respuesta.lower() or "consentimiento" in respuesta.lower()
