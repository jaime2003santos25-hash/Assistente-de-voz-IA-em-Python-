import asyncio
import edge_tts
import os
import uuid
import re

from playsound import playsound
from config import VOICE

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

ASSETS_DIR = os.path.join(
    BASE_DIR,
    "assets"
)

os.makedirs(
    ASSETS_DIR,
    exist_ok=True
)

def limpar_texto(texto):

    texto = re.sub(
        r"\*\*(.*?)\*\*",
        r"\1",
        texto
    )

    texto = re.sub(
        r"\*(.*?)\*",
        r"\1",
        texto
    )

    texto = re.sub(
        r"#+",
        "",
        texto
    )

    texto = re.sub(
        r"`+",
        "",
        texto
    )

    texto = re.sub(
        r"[_\[\]\(\)]",
        "",
        texto
    )

    texto = texto.replace(
        "•",
        "-"
    )

    return texto.strip()

async def gerar_audio(
    texto,
    arquivo_audio
):

    comunicacao = edge_tts.Communicate(
        text=texto,
        voice=VOICE
    )

    await comunicacao.save(
        arquivo_audio
    )

def falar(texto):

    texto = limpar_texto(
        texto
    )

    nome_arquivo = (
        f"{uuid.uuid4()}.mp3"
    )

    arquivo_audio = os.path.join(
        ASSETS_DIR,
        nome_arquivo
    )

    asyncio.run(
        gerar_audio(
            texto,
            arquivo_audio
        )
    )

    playsound(
        arquivo_audio
    )

    try:
        os.remove(
            arquivo_audio
        )
    except Exception:
        pass