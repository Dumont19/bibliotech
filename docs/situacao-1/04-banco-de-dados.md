# 4. Banco de dados

**SGBD:** SQLite 3. Popular, sem servidor para administrar, em arquivo único e com integridade referencial.

## Projeto conceitual
![DER conceitual](diagramas/der-conceitual.png)

## Projeto lógico
![DER lógico](diagramas/der-logico.png)

- livro(**id**, isbn, titulo, autor, ano, quantidade)
- leitor(**id**, nome, email)
- emprestimo(**id**, livro_id → livro, leitor_id → leitor, data_emprestimo, data_prevista, data_devolucao)

## Normalização
- **1FN:** todos os atributos são atômicos e não há grupos repetidos. O autor é tratado como um texto único (simplificação de escopo).
- **2FN:** as chaves primárias são simples, logo não há dependência parcial.
- **3FN:** não há dependência transitiva. Título e nome não são copiados para `emprestimo`, e a disponibilidade e a situação são calculadas em consulta.

## Projeto físico
```sql
CREATE TABLE IF NOT EXISTS livro (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    isbn        TEXT    NOT NULL UNIQUE,
    titulo      TEXT    NOT NULL,
    autor       TEXT    NOT NULL,
    ano         INTEGER CHECK (ano IS NULL OR ano BETWEEN 1450 AND 2100),
    quantidade  INTEGER NOT NULL DEFAULT 1 CHECK (quantidade >= 1)
);

CREATE TABLE IF NOT EXISTS leitor (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    nome   TEXT NOT NULL,
    email  TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS emprestimo (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    livro_id         INTEGER NOT NULL REFERENCES livro(id)  ON DELETE RESTRICT,
    leitor_id        INTEGER NOT NULL REFERENCES leitor(id) ON DELETE RESTRICT,
    data_emprestimo  TEXT NOT NULL,
    data_prevista    TEXT NOT NULL,
    data_devolucao   TEXT,
    CHECK (data_prevista >= data_emprestimo),
    CHECK (data_devolucao IS NULL OR data_devolucao >= data_emprestimo)
);

CREATE INDEX IF NOT EXISTS ix_emprestimo_livro  ON emprestimo(livro_id);
CREATE INDEX IF NOT EXISTS ix_emprestimo_leitor ON emprestimo(leitor_id);
```

## Dicionário de dados

### Tabela livro
| Coluna | Tipo | Nulo | Restrição | Descrição |
|---|---|---|---|---|
| id | INTEGER | não | PK | Identificador |
| isbn | TEXT | não | UNIQUE | Código ISBN sem hífens |
| titulo | TEXT | não |  | Título da obra |
| autor | TEXT | não |  | Autor da obra |
| ano | INTEGER | sim | CHECK 1450 a 2100 | Ano de publicação |
| quantidade | INTEGER | não | CHECK >= 1; padrão 1 | Total de exemplares |

### Tabela leitor
| Coluna | Tipo | Nulo | Restrição | Descrição |
|---|---|---|---|---|
| id | INTEGER | não | PK | Identificador |
| nome | TEXT | não |  | Nome do leitor |
| email | TEXT | não | UNIQUE | E-mail em minúsculas |

### Tabela emprestimo
| Coluna | Tipo | Nulo | Restrição | Descrição |
|---|---|---|---|---|
| id | INTEGER | não | PK | Identificador |
| livro_id | INTEGER | não | FK livro.id | Livro emprestado |
| leitor_id | INTEGER | não | FK leitor.id | Quem retirou |
| data_emprestimo | TEXT | não | AAAA-MM-DD | Data da retirada |
| data_prevista | TEXT | não | >= data_emprestimo | Prazo de devolução |
| data_devolucao | TEXT | sim | >= data_emprestimo | Vazio enquanto não devolvido |
