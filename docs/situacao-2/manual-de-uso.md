# Manual de uso

## Instalação local (Python 3.10 ou superior)
```
cd src
python -m venv .venv
.venv\Scripts\activate        (Windows)
source .venv/bin/activate     (Linux ou macOS)
pip install -r requirements.txt
python seed.py                (opcional: dados de demonstração)
python run.py
```
Acesse http://127.0.0.1:5000

## Uso
1. **Livros:** preencha ISBN, título, autor e quantidade; clique em Salvar. Use Editar ou Excluir na lista.
2. **Leitores:** informe nome e e-mail.
3. **Empréstimos:** escolha livro e leitor e clique em Emprestar. Para devolver, clique em Devolver.
4. **Painel:** acompanhe totais e atrasos.

## Arquitetura MVC
| Camada | Local | Responsabilidade |
|---|---|---|
| Model | `app/models` | Validação, regras e SQL |
| View | `app/templates`, `app/static` | Telas e interação |
| Controller | `app/controllers` | Rotas e respostas HTTP |

## Bibliotecas
Flask (web) e pytest (testes). O front-end usa JavaScript puro.

## Publicação no PythonAnywhere
1. Crie uma conta gratuita e abra um console Bash.
2. `git clone URL_DO_SEU_REPOSITORIO bibliotech`
3. `pip3 install --user -r bibliotech/src/requirements.txt`
4. Em Web, escolha Add a new web app, Manual configuration, e a versão do Python.
5. No arquivo WSGI, deixe apenas:
```python
import sys
sys.path.insert(0, "/home/SEU_USUARIO/bibliotech/src")
from run import app as application
```
6. Clique em Reload. Para dados de demonstração: `cd bibliotech/src && python3 seed.py`.

O plano gratuito tem validade de 1 mês por aplicação web: renove no painel para o tutor conseguir acessar.
