"""Model Livro: validação e persistência."""
import sqlite3

from ..database import get_db
from ..errors import Conflito, ErroNegocio, NaoEncontrado
from .validacao import inteiro, texto

SELECT = """
SELECT l.*, l.quantidade - (SELECT COUNT(*) FROM emprestimo e
        WHERE e.livro_id = l.id AND e.data_devolucao IS NULL) AS disponiveis
FROM livro l
"""


def listar(busca=""):
    termo = f"%{busca.strip()}%"
    sql = SELECT + " WHERE titulo LIKE ? OR autor LIKE ? OR isbn LIKE ? ORDER BY titulo"
    return [dict(r) for r in get_db().execute(sql, (termo, termo, termo))]


def obter(livro_id):
    linha = get_db().execute(SELECT + " WHERE l.id = ?", (livro_id,)).fetchone()
    if linha is None:
        raise NaoEncontrado("Livro não encontrado.")
    return dict(linha)


def _validar(dados):
    isbn = texto(dados, "isbn", "ISBN").replace("-", "").replace(" ", "")
    if not (len(isbn) in (10, 13) and isbn[:-1].isdigit() and isbn[-1] in "0123456789X"):
        raise ErroNegocio("ISBN inválido: informe 10 ou 13 dígitos.")
    ano = dados.get("ano")
    ano = None if ano in (None, "") else inteiro(ano, "Ano", 1450, 2100)
    return (isbn, texto(dados, "titulo", "Título"), texto(dados, "autor", "Autor"),
            ano, inteiro(dados.get("quantidade", 1), "Quantidade", 1, 999))


def salvar(dados, livro_id=None):
    valores = _validar(dados)
    if livro_id is not None:
        atual = obter(livro_id)
        emprestados = atual["quantidade"] - atual["disponiveis"]
        if valores[4] < emprestados:
            raise Conflito(f"Há {emprestados} exemplar(es) emprestado(s); "
                           "a quantidade não pode ser menor.")
    db = get_db()
    try:
        with db:
            if livro_id is None:
                livro_id = db.execute(
                    "INSERT INTO livro (isbn,titulo,autor,ano,quantidade) VALUES (?,?,?,?,?)",
                    valores).lastrowid
            else:
                db.execute("UPDATE livro SET isbn=?,titulo=?,autor=?,ano=?,quantidade=? "
                           "WHERE id=?", (*valores, livro_id))
    except sqlite3.IntegrityError:
        raise Conflito("Já existe um livro com este ISBN.")
    return obter(livro_id)


def excluir(livro_id):
    obter(livro_id)
    db = get_db()
    try:
        with db:
            db.execute("DELETE FROM livro WHERE id=?", (livro_id,))
    except sqlite3.IntegrityError:
        raise Conflito("Livro com histórico de empréstimos não pode ser excluído.")
