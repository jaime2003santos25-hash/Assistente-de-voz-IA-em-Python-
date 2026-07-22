from services.speech_to_text import ouvir
from services.ia import perguntar
from services.text_to_speech import falar
from services.logger import registrar
from services.memoria import limpar

print("=" * 50)
print("ASSISTENTE DE VOZ COM GEMINI")
print("Digite ou fale 'sair'")
print("=" * 50)

while True:

    texto = ouvir()

    if not texto:

        print(
            "Não consegui entender."
        )

        continue

    print(
        f"\nVocê disse: {texto}"
    )

    registrar(
        "USUARIO",
        texto
    )

    # Limpar memória
    if texto.lower() in [
        "limpar memória",
        "esquecer conversa"
    ]:

        limpar()

        print(
            "Memória apagada."
        )

        falar(
            "Memória apagada."
        )

        continue

    # Encerrar assistente
    if texto.lower() in [
        "sair",
        "encerrar",
        "fechar",
        "tchau"
    ]:

        falar(
            "Até logo Jayme."
        )

        break

    print(
        "\nPensando..."
    )

    resposta = perguntar(
        texto
    )

    registrar(
        "IA",
        resposta
    )

    print(
        "\nIA:"
    )

    print(
        resposta
    )

    falar(
        resposta
    )