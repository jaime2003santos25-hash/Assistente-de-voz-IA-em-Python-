from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

resposta = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Responda apenas: Olá Jayme"
)

print(resposta.text)