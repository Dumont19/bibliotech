"""Testes unitários e de integração (API -> model -> SQLite)."""
from datetime import date, timedelta

import pytest

from app.models import emprestimo


def emprestar(cliente, livro_id, leitor_id):
    return cliente.post("/api/emprestimos", json={"livro_id": livro_id, "leitor_id": leitor_id})


def test_pagina_inicial(cliente):
    assert b"BiblioTech" in cliente.get("/").data


def test_cadastrar_e_buscar_livro(cliente, novo_livro):
    assert novo_livro().status_code == 201
    assert len(cliente.get("/api/livros?busca=casmurro").json) == 1
    assert cliente.get("/api/livros?busca=inexistente").json == []


@pytest.mark.parametrize("campo,valor", [
    ("isbn", "123"), ("titulo", "  "), ("autor", ""),
    ("quantidade", 0), ("quantidade", "abc"), ("ano", 1000)])
def test_validacoes_de_livro(cliente, campo, valor):
    dados = {"isbn": "9788535902778", "titulo": "T", "autor": "A", "quantidade": 1}
    dados[campo] = valor
    resposta = cliente.post("/api/livros", json=dados)
    assert resposta.status_code == 400 and resposta.json["erro"]


def test_isbn_duplicado(novo_livro):
    novo_livro()
    assert novo_livro().status_code == 409


def test_email_invalido_e_duplicado(novo_leitor):
    assert novo_leitor("sem-arroba").status_code == 400
    assert novo_leitor().status_code == 201
    assert novo_leitor("A@exemplo.com").status_code == 409


def test_editar_livro_e_leitor(cliente, novo_livro, novo_leitor):
    livro_id, leitor_id = novo_livro().json["id"], novo_leitor().json["id"]
    r = cliente.put(f"/api/livros/{livro_id}", json={
        "isbn": "9788535902778", "titulo": "Novo", "autor": "A", "quantidade": 4})
    assert r.json["titulo"] == "Novo" and r.json["disponiveis"] == 4
    r = cliente.put(f"/api/leitores/{leitor_id}", json={"nome": "Outro", "email": "o@x.com"})
    assert r.json["nome"] == "Outro"


def test_ciclo_emprestimo_devolucao(cliente, novo_livro, novo_leitor):
    livro_id, leitor_id = novo_livro().json["id"], novo_leitor().json["id"]
    r = emprestar(cliente, livro_id, leitor_id)
    assert r.status_code == 201 and r.json["situacao"] == "ativo"
    prazo = date.fromisoformat(r.json["data_prevista"])
    assert prazo - date.fromisoformat(r.json["data_emprestimo"]) == timedelta(days=14)
    assert cliente.get("/api/livros").json[0]["disponiveis"] == 0
    url = f"/api/emprestimos/{r.json['id']}/devolucao"
    assert cliente.post(url).json["situacao"] == "devolvido"
    assert cliente.post(url).status_code == 409
    assert cliente.get("/api/livros").json[0]["disponiveis"] == 1


def test_sem_exemplar_disponivel(cliente, novo_livro, novo_leitor):
    livro_id = novo_livro().json["id"]
    emprestar(cliente, livro_id, novo_leitor().json["id"])
    r = emprestar(cliente, livro_id, novo_leitor("b@x.com").json["id"])
    assert r.status_code == 409 and "disponíveis" in r.json["erro"]


def test_mesmo_livro_duas_vezes(cliente, novo_livro, novo_leitor):
    livro_id, leitor_id = novo_livro(quantidade=2).json["id"], novo_leitor().json["id"]
    emprestar(cliente, livro_id, leitor_id)
    assert emprestar(cliente, livro_id, leitor_id).status_code == 409


def test_limite_de_tres(cliente, novo_livro, novo_leitor):
    leitor_id = novo_leitor().json["id"]
    ids = [novo_livro(isbn=f"978000000000{i}").json["id"] for i in range(4)]
    for livro_id in ids[:3]:
        assert emprestar(cliente, livro_id, leitor_id).status_code == 201
    assert "Limite" in emprestar(cliente, ids[3], leitor_id).json["erro"]


def test_atraso_bloqueia_novo_emprestimo(app, cliente, novo_livro, novo_leitor):
    primeiro = novo_livro().json["id"]
    segundo = novo_livro(isbn="9788520923252").json["id"]
    leitor_id = novo_leitor().json["id"]
    with app.app_context():
        emprestimo.emprestar({"livro_id": primeiro, "leitor_id": leitor_id},
                             hoje=date.today() - timedelta(days=15))
    assert cliente.get("/api/resumo").json["atrasados"] == 1
    assert "atrasada" in emprestar(cliente, segundo, leitor_id).json["erro"]


def test_quantidade_menor_que_emprestados(cliente, novo_livro, novo_leitor):
    livro_id = novo_livro(quantidade=2).json["id"]
    for email in ("a@x.com", "b@x.com"):
        emprestar(cliente, livro_id, novo_leitor(email).json["id"])
    r = cliente.put(f"/api/livros/{livro_id}", json={
        "isbn": "9788535902778", "titulo": "T", "autor": "A", "quantidade": 1})
    assert r.status_code == 409


def test_exclusao(cliente, novo_livro, novo_leitor):
    livro_id, leitor_id = novo_livro().json["id"], novo_leitor().json["id"]
    emprestar(cliente, livro_id, leitor_id)
    assert cliente.delete(f"/api/livros/{livro_id}").status_code == 409
    assert cliente.delete(f"/api/leitores/{leitor_id}").status_code == 409
    livre = novo_livro(isbn="9788520923252").json["id"]
    assert cliente.delete(f"/api/livros/{livre}").status_code == 204


def test_erros_de_requisicao(cliente):
    assert cliente.post("/api/livros", data="x").status_code == 400
    assert cliente.delete("/api/livros/999").status_code == 404
    assert emprestar(cliente, 999, 999).status_code == 404
    assert cliente.get("/api/nao-existe").status_code == 404
