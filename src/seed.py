"""Carrega dados fictícios de demonstração (só em banco vazio)."""
from datetime import date, timedelta

from app import create_app
from app.models import emprestimo, leitor, livro

with create_app().app_context():
    if livro.listar():
        raise SystemExit("Banco já possui dados; nada foi alterado.")
    obras = [("9788535902778", "Dom Casmurro", "Machado de Assis", 1899, 3),
             ("9788520923252", "A Hora da Estrela", "Clarice Lispector", 1977, 2),
             ("9788501012074", "Vidas Secas", "Graciliano Ramos", 1938, 1)]
    ids = [livro.salvar(dict(zip(("isbn", "titulo", "autor", "ano", "quantidade"), o)))["id"]
           for o in obras]
    ana = leitor.salvar({"nome": "Leitora Exemplo", "email": "leitora@exemplo.com"})["id"]
    beto = leitor.salvar({"nome": "Leitor Demonstração", "email": "leitor@exemplo.com"})["id"]
    emprestimo.emprestar({"livro_id": ids[0], "leitor_id": ana})
    emprestimo.emprestar({"livro_id": ids[2], "leitor_id": beto},
                         hoje=date.today() - timedelta(days=20))
    print("Dados de demonstração carregados.")
