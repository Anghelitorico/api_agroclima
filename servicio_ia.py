import os

from google import genai


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):
    """Consulta a la API de Gemini para obtener una acción correctiva en campo."""

    clave_api = os.environ.get("GEMINI_API_KEY")

    if not clave_api:
        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."

    try:
        cliente_ia = genai.Client(api_key=clave_api)

        prompt = (
            "Actúa como un ingeniero agrónomo especialista en exportación "
            "de arándanos en Lambayeque, Perú.\n\n"

            "REGLAS ESTRICTAS DE PLANTA (NO LAS CUESTIONES):\n"
            "- Temperatura inferior a 4.0°C: CONGELAMIENTO.\n"
            "- Temperatura entre 4.0°C y 6.0°C: ÓPTIMO.\n"
            "- Temperatura superior a 6.0°C: DESCOMPOSICIÓN.\n\n"

            "REGLA FUNDAMENTAL:\n"
            "El estado de alerta recibido desde el sistema POO es la "
            "única autoridad. No debes recalcularlo, modificarlo ni "
            "contradecirlo bajo ninguna circunstancia. Tu función es "
            "únicamente comunicar una recomendación técnica coherente "
            "con el estado recibido.\n\n"

            "DATOS DEL SENSOR:\n"
            f"Lote: {lote}\n"
            f"Temperatura: {temperatura}°C\n"
            f"Humedad: {humedad}%\n"
            f"Estado calculado por el sistema: {estado_alerta}\n\n"

            "INSTRUCCIÓN:\n"
            "Redacta una recomendación técnica inmediata para el operario, "
            "en un máximo de 2 oraciones cortas. "
            "No contradigas el estado reportado."
        )

        respuesta = cliente_ia.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return respuesta.text.strip()

    except Exception as error:
        return f"No se pudo conectar con el servicio de IA: {str(error)}"