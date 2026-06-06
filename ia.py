import google.generativeai as genai

API_KEY = "AQ.Ab8RN6K31pp2eCEo5XpN-"

genai.configure(api_key=API_KEY)

modelo = genai.GenerativeModel("models/gemini-1.5-pro")
respuesta = modelo.generate_content("¿Cuál es la capital de Francia?")

print (respuesta.text)

# Default personality prompt; customize as needed
PERSONALITY = "Eres feliz, conciso y amable asi como amar las explosiones."


def generar_respuesta(historial, mensaje_usuario):
    # Construir prompt a partir de la personalidad, historial y mensaje del usuario
    historial_texto = "\n".join(historial) if historial else ""
    prompt = (
        PERSONALITY
        + "\nHistorial de conversación:\n"
        + historial_texto
        + "\nUsuario: "
        + mensaje_usuario
        + "\nRespuesta:"
    )
    return prompt
   


