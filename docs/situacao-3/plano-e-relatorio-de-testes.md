# Verificação e validação

## Verificação automatizada (executada em 07/12/2026)
19 casos executados com pytest, 19 aprovados. Saída completa em `resultado-pytest.txt`. Cobrem validações, regras de negócio e integração entre API, model e SQLite.

```
cd src && python -m pytest -v
```

## Teste automatizado de interface (Chromium, 07/12/2026)
| Fluxo | Resultado esperado | Obtido |
|---|---|---|
| Salvar livro vazio | Mensagem de campo obrigatório | Conforme |
| Cadastrar, editar e excluir livro | Lista atualizada | Conforme |
| Buscar "casmurro" | Apenas um resultado | Conforme |
| Cadastrar leitor | Mensagem de sucesso | Conforme |
| Emprestar e devolver | Mensagens e situação atualizadas | Conforme |
| Largura de 390 px | Página sem rolagem horizontal | Conforme |

Nenhum erro de JavaScript foi registrado durante esse roteiro.

## Limitações conhecidas
| Limitação | Impacto | Melhoria sugerida |
|---|---|---|
| Sem login | Quem tiver o link pode alterar dados | Autenticação |
| Sem paginação | Listas longas ficam extensas | Paginar a API |
| Data segue o relógio do servidor | Em servidor em UTC, registros à noite podem sair com o dia seguinte | Fixar o fuso America/Sao_Paulo |
| Autor em campo único | Não separa coautores | Tabela de autores |
| Tabelas largas no celular | Exigem rolagem lateral dentro da tabela | Layout em cartões |

## Validação com usuários
Cinco pessoas testam usando `ficha-de-teste.pdf`. Os resultados são registrados no PDF da atividade, e as correções adotadas entram no laudo de qualidade e no histórico do Git.
