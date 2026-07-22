from google import genai

from config import (
    GEMINI_API_KEY,
    MODEL
)

from services.memoria import (
    adicionar,
    obter
)

client = genai.Client(
    api_key=GEMINI_API_KEY
)

def perguntar(pergunta):

    contexto = obter()

    prompt = f"""
Você é Jayme AI.

REGRAS IMPORTANTES:

- Responda sempre em português do Brasil.
- Nunca responda em inglês, salvo solicitação explícita.
- Não utilize Markdown.
- Não utilize hashtags (#).
- Não utilize asteriscos (*).
- Não utilize emojis.
- Seja amigável.
- Seja objetivo.
- O usuário se chama Jayme.
- Responda como um assistente virtual pessoal.

Histórico da conversa:

{contexto}

Pergunta do usuário:

{pergunta}
"""

    try:

        resposta = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        texto = resposta.text

        adicionar(
            f"Usuário: {pergunta}"
        )

        adicionar(
            f"IA: {texto}"
        )

        return texto

    except Exception as erro:

        return (
            f"Erro ao consultar o Gemini: {erro}"
        )