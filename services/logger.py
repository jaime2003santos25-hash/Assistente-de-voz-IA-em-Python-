from datetime import datetime
from config import LOG_FILE

def registrar(tipo, mensagem):

    data = datetime.now().strftime(
        "%d/%m/%Y %H:%M:%S"
    )

    with open(
        LOG_FILE,
        "a",
        encoding="utf-8"
    ) as arquivo:

        arquivo.write(
            f"[{data}] "
            f"{tipo}: "
            f"{mensagem}\n"
        )