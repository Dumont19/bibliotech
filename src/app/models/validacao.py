from ..errors import ErroNegocio


def texto(dados, campo, rotulo, maximo=200):
    valor = str(dados.get(campo) or "").strip()
    if not valor:
        raise ErroNegocio(f"O campo {rotulo} é obrigatório.")
    if len(valor) > maximo:
        raise ErroNegocio(f"O campo {rotulo} aceita no máximo {maximo} caracteres.")
    return valor


def inteiro(valor, rotulo, minimo, maximo):
    try:
        numero = int(str(valor).strip())
    except ValueError:
        raise ErroNegocio(f"O campo {rotulo} deve ser um número inteiro.")
    if not minimo <= numero <= maximo:
        raise ErroNegocio(f"O campo {rotulo} deve estar entre {minimo} e {maximo}.")
    return numero
