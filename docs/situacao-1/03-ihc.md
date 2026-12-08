# 3. Interface Humano-Computador

## Princípios aplicados
- Navegação única no topo, com a aba atual destacada.
- Retorno imediato: mensagem verde para sucesso e vermelha para erro.
- Prevenção de erros: confirmação antes de excluir e botão desabilitado durante o envio.
- Atraso sinalizado por texto e cor.
- Layout responsivo, com rótulos em todos os campos.

## Mapa conceitual
![Mapa conceitual](diagramas/mapa-conceitual.png)

## Telas
O protótipo evoluiu para a aplicação funcional; as capturas abaixo são do sistema com dados fictícios.

![Painel](../situacao-2/telas/01-painel.png)

![Livros](../situacao-2/telas/02-livros.png)

![Mensagem de erro](../situacao-2/telas/03-erro.png)

![Leitores](../situacao-2/telas/04-leitores.png)

![Empréstimos](../situacao-2/telas/05-emprestimos.png)

## Catálogo de mensagens de erro
| Situação | Mensagem |
|---|---|
| Campo vazio | O campo (nome) é obrigatório. |
| ISBN incorreto | ISBN inválido: informe 10 ou 13 dígitos. |
| ISBN repetido | Já existe um livro com este ISBN. |
| E-mail incorreto | E-mail inválido. |
| Sem exemplar | Não há exemplares disponíveis deste livro. |
| Atraso pendente | Leitor com devolução atrasada não pode fazer novo empréstimo. |
| Limite | Limite de 3 empréstimos ativos atingido. |
| Exclusão bloqueada | Livro com histórico de empréstimos não pode ser excluído. |
| Servidor fora | Sem conexão com o servidor. |
