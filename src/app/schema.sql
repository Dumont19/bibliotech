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
