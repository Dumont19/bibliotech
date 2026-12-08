"""Model Leitor."""
import re
import sqlite3

from ..database import get_db
from ..errors import Conflito, ErroNegocio, NaoEncontrado
from .validacao import texto

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def listar():
    return [dict(r) for r in get_db().execute("SELECT * FROM leitor ORDER BY nome")]


def obter(leitor_id):
    linha = get_db().execute("SELECT * FROM leitor WHERE id=?", (leitor_id,)).fetchone()
    if linha is None:
        raise NaoEncontrado("Leitor não encontrado.")
    return dict(linha)


def salvar(dados, leitor_id=None):
    nome = texto(dados, "nome", "Nome", 120)
    email = texto(dados, "email", "E-mail", 120).lower()
    if not EMAIL.match(email):
        raise ErroNegocio("E-mail inválido.")
    if leitor_id is not None:
        obter(leitor_id)
    db = get_db()
    try:
        with db:
            if leitor_id is None:
                leitor_id = db.execute("INSERT INTO leitor (nome,email) VALUES (?,?)",
                                       (nome, email)).lastrowid
            else:
                db.execute("UPDATE leitor SET nome=?, email=? WHERE id=?",
                           (nome, email, leitor_id))
    except sqlite3.IntegrityError:
        raise Conflito("Já existe um leitor com este e-mail.")
    return obter(leitor_id)


def excluir(leitor_id):
    obter(leitor_id)
    db = get_db()
    try:
        with db:
            db.execute("DELETE FROM leitor WHERE id=?", (leitor_id,))
    except sqlite3.IntegrityError:
        raise Conflito("Leitor com histórico de empréstimos não pode ser excluído.")
