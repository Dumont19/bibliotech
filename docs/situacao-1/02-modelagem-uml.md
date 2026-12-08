# 2. Modelagem UML

## Casos de uso
![Casos de uso](diagramas/casos-de-uso.png)

| Caso de uso | Fluxo principal | Exceções |
|---|---|---|
| Manter livros / leitores | Preencher formulário e salvar; editar ou excluir pela lista | Campo inválido, duplicidade, exclusão com histórico |
| Registrar empréstimo | Selecionar livro e leitor; confirmar | RN03 a RN06 |
| Registrar devolução | Clicar em Devolver no empréstimo ativo | Empréstimo já devolvido |

## Classes
As classes representam o modelo de domínio. Na implementação, cada uma é um módulo Python em `app/models`, com as operações em funções.

![Classes](diagramas/classes.png)

## Sequência: registrar empréstimo
![Sequência](diagramas/sequencia-emprestimo.png)

## Atividades: registrar empréstimo
![Atividades](diagramas/atividades.png)
