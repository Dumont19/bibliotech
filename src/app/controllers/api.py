"""Controller: rotas REST. Não contém regra de negócio."""
from flask import Blueprint, jsonify, request

from ..errors import ErroNegocio
from ..models import emprestimo, leitor, livro

api = Blueprint("api", __name__)


def corpo():
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        raise ErroNegocio("Envie os dados em formato JSON.")
    return dados


@api.get("/resumo")
def resumo():
    livros, emprestimos = livro.listar(), emprestimo.listar()
    return jsonify(
        titulos=len(livros),
        disponiveis=sum(l["disponiveis"] for l in livros),
        leitores=len(leitor.listar()),
        ativos=sum(e["situacao"] != "devolvido" for e in emprestimos),
        atrasados=sum(e["situacao"] == "atrasado" for e in emprestimos))


@api.get("/livros")
def listar_livros():
    return jsonify(livro.listar(request.args.get("busca", "")))


@api.post("/livros")
def criar_livro():
    return jsonify(livro.salvar(corpo())), 201


@api.put("/livros/<int:item_id>")
def editar_livro(item_id):
    return jsonify(livro.salvar(corpo(), item_id))


@api.delete("/livros/<int:item_id>")
def excluir_livro(item_id):
    livro.excluir(item_id)
    return "", 204


@api.get("/leitores")
def listar_leitores():
    return jsonify(leitor.listar())


@api.post("/leitores")
def criar_leitor():
    return jsonify(leitor.salvar(corpo())), 201


@api.put("/leitores/<int:item_id>")
def editar_leitor(item_id):
    return jsonify(leitor.salvar(corpo(), item_id))


@api.delete("/leitores/<int:item_id>")
def excluir_leitor(item_id):
    leitor.excluir(item_id)
    return "", 204


@api.get("/emprestimos")
def listar_emprestimos():
    return jsonify(emprestimo.listar())


@api.post("/emprestimos")
def criar_emprestimo():
    return jsonify(emprestimo.emprestar(corpo())), 201


@api.post("/emprestimos/<int:item_id>/devolucao")
def devolver(item_id):
    return jsonify(emprestimo.devolver(item_id))
