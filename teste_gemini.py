from google import genai
from config import GEMINI_API_KEY

try:
    client = genai.Client(api_key=GEMINI_API_KEY)

    resposta = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Responda apenas: Olá Jayme"
    )

    print(resposta.text)

except Exception as e:
    print("Erro:", e)