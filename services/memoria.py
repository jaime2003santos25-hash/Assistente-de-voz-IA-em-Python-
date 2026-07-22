historico = []

def adicionar(mensagem):

    historico.append(mensagem)

    if len(historico) > 20:
        historico.pop(0)

def obter():

    return "\n".join(historico)

def limpar():

    historico.clear()