from datetime import datetime
import uuid
import os


class AgenteAccion:

    def __init__(self, archivo_registro="registro_campanas.txt"):
        self.archivo_registro = archivo_registro

    def validar(self, datos: dict):

        requeridos = [
            "nombre",
            "objetivo",
            "canal",
            "publico",
            "presupuesto",
            "fecha_inicio",
            "fecha_fin",
        ]

        faltantes = [
            campo
            for campo in requeridos
            if not datos.get(campo)
        ]

        if datos.get("canal", "").lower() == "email":

            consentimiento = str(
                datos.get("consentimiento", "")
            ).lower()

            if consentimiento not in [
                "si",
                "sí",
                "true",
                "1",
            ]:
                faltantes.append("consentimiento")

        return faltantes

    def existe_registro(self, datos: dict):

        if not os.path.exists(self.archivo_registro):
            return False

        with open(
            self.archivo_registro,
            "r",
            encoding="utf-8"
        ) as archivo:

            contenido = archivo.read().lower()

        nombre = f"nombre: {datos.get('nombre', '')}".lower()
        fecha_inicio = f"fecha_inicio: {datos.get('fecha_inicio', '')}".lower()
        fecha_fin = f"fecha_fin: {datos.get('fecha_fin', '')}".lower()

        return (
            nombre in contenido
            and fecha_inicio in contenido
            and fecha_fin in contenido
        )

    def registrar(
        self,
        datos: dict,
        confirmar=False
    ):

        faltantes = self.validar(datos)

        if faltantes:

            return {
                "ok": False,
                "mensaje": "Faltan datos obligatorios.",
                "faltantes": faltantes,
            }

        if self.existe_registro(datos):

            return {
                "ok": False,
                "mensaje": "La campaña ya fue registrada anteriormente."
            }

        if not confirmar:

            return {
                "ok": False,
                "confirmacion": True,
                "mensaje": (
                    "Todos los datos son válidos. "
                    "¿Confirma el registro? "
                    "Envíe nuevamente la solicitud con "
                    "\"confirmar\": true."
                )
            }

        identificador = (
            f"CAMP-"
            f"{datetime.now().strftime('%Y%m%d')}-"
            f"{uuid.uuid4().hex[:6].upper()}"
        )

        with open(
            self.archivo_registro,
            "a",
            encoding="utf-8"
        ) as archivo:

            archivo.write("=" * 60 + "\n")
            archivo.write(f"ID: {identificador}\n")
            archivo.write(
                f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            )

            for clave, valor in datos.items():
                archivo.write(f"{clave}: {valor}\n")

            archivo.write("=" * 60 + "\n\n")

        return {
            "ok": True,
            "mensaje": "Campaña registrada correctamente.",
            "id": identificador,
        }