import os

from google import genai


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):

    """Consulta a la API de Gemini para obtener una accion correctiva en campo."""

    clave_api = os.environ.get("GEMINI_API_KEY")

    

    if not clave_api:

        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."


    try:

        cliente_ia = genai.Client(api_key=clave_api)

        

        prompt = (

            f"Actua como un ingeniero agronómo especialista en exportacion en Lambayeque, Peru. con 20 años de experiencia en la industria de exportacion de arandanos, y que estas como asistente de un operario de la planta de exportacion de arandanos."

            f"Una camara frigorifica reporta: Lote={lote}, Temperatura={temperatura}°C, "

            f"Humedad={humedad}%, Estado={estado_alerta}. "
            
            f"ten en cuenta que la humedad es un factor secundario, y que la temperatura es el factor principal para determinar la calidad de exportacion.",
            
            f"Reglas estrictas de planta (NO las cuestiones): <4.0°C es CONGELAMIENTO; 4.0°C-6.0°C es ÓPTIMO; >6.0°C es DESCOMPOSICIÓN. Aceptando el estado reportado como válido, y que el operario necesita una recomendacion tecnica inmediata para tomar accion en campo, ",
            
            f"Redacta en maximo 2 oraciones cortas la accion correctiva inmediata que el operario debe tomar en campo para corregir la temperatura de la camara frigorifica, y que esta accion sea segura y efectiva para evitar la descomposicion o congelamiento del lote de exportacion."

        )


        respuesta = cliente_ia.models.generate_content(

            model="gemini-3.5-flash-lite",  

            contents=prompt

        )

        return respuesta.text.strip()


    except Exception as error:

        return f"No se pudo conectar con el servicio de IA: {str(error)}"
