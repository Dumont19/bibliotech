class ErroNegocio(Exception):
    """Violação de regra de negócio, devolvida ao usuário como mensagem."""
    status = 400


class NaoEncontrado(ErroNegocio):
    status = 404


class Conflito(ErroNegocio):
    status = 409
