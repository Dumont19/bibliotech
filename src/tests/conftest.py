import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import create_app  # noqa: E402


@pytest.fixture
def app(tmp_path):
    return create_app(str(tmp_path / "teste.db"))


@pytest.fixture
def cliente(app):
    return app.test_client()


@pytest.fixture
def novo_livro(cliente):
    def criar(isbn="9788535902778", quantidade=1, titulo="Dom Casmurro"):
        return cliente.post("/api/livros", json={
            "isbn": isbn, "titulo": titulo, "autor": "Autor", "quantidade": quantidade})
    return criar


@pytest.fixture
def novo_leitor(cliente):
    def criar(email="a@exemplo.com"):
        return cliente.post("/api/leitores", json={"nome": "Pessoa", "email": email})
    return criar
