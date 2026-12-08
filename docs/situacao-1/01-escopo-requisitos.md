# 1. Escopo e requisitos

## Problema
Bibliotecas pequenas (escola, bairro, associação) controlam acervo e empréstimos em caderno ou planilha, o que gera livros perdidos, atrasos sem acompanhamento e dúvida sobre a disponibilidade.

## Solução
BiblioTech: aplicação web para o(a) bibliotecário(a) cadastrar livros e leitores, emprestar, devolver e acompanhar atrasos.

**Fora do escopo:** login e perfis, multas, reservas, notificações por e-mail.

## Requisitos funcionais
| ID | Requisito |
|---|---|
| RF01 | Cadastrar, editar, listar e excluir livros |
| RF02 | Buscar livros por título, autor ou ISBN |
| RF03 | Cadastrar, editar, listar e excluir leitores |
| RF04 | Registrar empréstimo com prazo de 14 dias |
| RF05 | Registrar devolução |
| RF06 | Exibir painel com totais e atrasos |

## Regras de negócio
| ID | Regra |
|---|---|
| RN01 | ISBN único, com 10 ou 13 caracteres |
| RN02 | E-mail do leitor único e em formato válido |
| RN03 | Só há empréstimo se existir exemplar disponível |
| RN04 | Máximo de 3 empréstimos ativos por leitor |
| RN05 | Leitor com atraso não faz novo empréstimo |
| RN06 | Leitor não retira dois exemplares do mesmo livro |
| RN07 | Livro ou leitor com histórico não pode ser excluído |
| RN08 | Quantidade não pode ficar abaixo do número de exemplares emprestados |

## Requisitos não funcionais
| ID | Requisito |
|---|---|
| RNF01 | Interface responsiva, utilizável em celular |
| RNF02 | Mensagens de erro em português |
| RNF03 | Arquitetura MVC |
| RNF04 | Banco relacional popular e de manutenção simples (SQLite) |
| RNF05 | Consultas parametrizadas e saída sem interpretação de HTML |

## Decisões desta revisão (KaiZen)
| Item | Decisão | Motivo |
|---|---|---|
| Escopo | Foco em acervo, leitores e empréstimos | Entregar um fluxo completo e testado |
| Regras | RN04 a RN08 explicitadas | Evitar estados inconsistentes |
| Modelagem | Regras concentradas nos models | Controller sem lógica de negócio |
| Dados | Disponibilidade calculada, não armazenada | Evitar redundância |

## Críticas dos colegas ao planejamento
Preencher com as sugestões efetivamente recebidas.

| Colega | Data | Sugestão | Adotada? Por quê |
|---|---|---|---|
| | | | |
| | | | |
