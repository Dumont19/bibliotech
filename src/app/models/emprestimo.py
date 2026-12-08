"""Model Empréstimo: concentra as regras de negócio."""
from datetime import date, timedelta

from ..database import get_db
from ..errors import Conflito, ErroNegocio, NaoEncontrado
from . import leitor, livro
from .validacao import inteiro

PRAZO_DIAS = 14
LIMITE_POR_LEITOR = 3


def listar(hoje=None):
    hoje = (hoje or date.today()).isoformat()
    sql = """
    SELECT e.*, l.titulo, r.nome AS leitor,
           CASE WHEN e.data_devolucao IS NOT NULL THEN 'devolvido'
                WHEN e.data_prevista < ? THEN 'atrasado'
                ELSE 'ativo' END AS situacao
    FROM emprestimo e
    JOIN livro l  ON l.id = e.livro_id
    JOIN leitor r ON r.id = e.leitor_id
    ORDER BY e.data_devolucao IS NOT NULL, e.data_prevista, e.id
    """
    return [dict(r) for r in get_db().execute(sql, (hoje,))]


def emprestar(dados, hoje=None):
    hoje = hoje or date.today()
    livro_id = inteiro(dados.get("livro_id"), "Livro", 1, 10**9)
    leitor_id = inteiro(dados.get("leitor_id"), "Leitor", 1, 10**9)
    db = get_db()
    with db:
        db.execute("BEGIN IMMEDIATE")  # impede emprestar o último exemplar duas vezes
        obra = livro.obter(livro_id)
        leitor.obter(leitor_id)
        ativos = db.execute(
            "SELECT livro_id, data_prevista FROM emprestimo "
            "WHERE leitor_id=? AND data_devolucao IS NULL", (leitor_id,)).fetchall()
        if any(a["data_prevista"] < hoje.isoformat() for a in ativos):
            raise Conflito("Leitor com devolução atrasada não pode fazer novo empréstimo.")
        if len(ativos) >= LIMITE_POR_LEITOR:
            raise Conflito(f"Limite de {LIMITE_POR_LEITOR} empréstimos ativos atingido.")
        if any(a["livro_id"] == livro_id for a in ativos):
            raise Conflito("Este leitor já está com um exemplar deste livro.")
        if obra["disponiveis"] < 1:
            raise Conflito("Não há exemplares disponíveis deste livro.")
        novo = db.execute(
            "INSERT INTO emprestimo (livro_id,leitor_id,data_emprestimo,data_prevista) "
            "VALUES (?,?,?,?)",
            (livro_id, leitor_id, hoje.isoformat(),
             (hoje + timedelta(days=PRAZO_DIAS)).isoformat())).lastrowid
    return next(e for e in listar(hoje) if e["id"] == novo)


def devolver(emprestimo_id, hoje=None):
    hoje = hoje or date.today()
    db = get_db()
    linha = db.execute("SELECT * FROM emprestimo WHERE id=?", (emprestimo_id,)).fetchone()
    if linha is None:
        raise NaoEncontrado("Empréstimo não encontrado.")
    if linha["data_devolucao"]:
        raise Conflito("Este empréstimo já foi devolvido.")
    if hoje.isoformat() < linha["data_emprestimo"]:
        raise ErroNegocio("A devolução não pode ser anterior ao empréstimo.")
    with db:
        db.execute("UPDATE emprestimo SET data_devolucao=? WHERE id=?",
                   (hoje.isoformat(), emprestimo_id))
    return next(e for e in listar(hoje) if e["id"] == emprestimo_id)
