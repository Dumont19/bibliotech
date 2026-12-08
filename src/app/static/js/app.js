// View (lado cliente): consome a API REST e desenha as telas.
const $ = (s) => document.querySelector(s);
let temporizador;

function avisar(msg, tipo = "ok") {
  const a = $("#aviso");
  a.textContent = msg;
  a.className = tipo;
  clearTimeout(temporizador);
  temporizador = setTimeout(() => (a.className = ""), 4000);
}

async function api(url, metodo = "GET", dados) {
  let r;
  try {
    r = await fetch("/api" + url, {
      method: metodo,
      headers: dados ? { "Content-Type": "application/json" } : {},
      body: dados ? JSON.stringify(dados) : undefined,
    });
  } catch {
    throw new Error("Sem conexão com o servidor.");
  }
  if (r.status === 204) return null;
  const corpo = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(corpo.erro || "Erro inesperado.");
  return corpo;
}

// textContent em todas as células evita injeção de HTML (XSS).
function tabela(id, cabecalho, linhas) {
  const t = $(id);
  t.replaceChildren();
  const th = t.createTHead().insertRow();
  cabecalho.forEach((c) => th.appendChild(document.createElement("th")).textContent = c);
  const corpo = t.createTBody();
  if (!linhas.length) {
    const td = corpo.insertRow().insertCell();
    td.colSpan = cabecalho.length;
    td.textContent = "Nenhum registro encontrado.";
  }
  linhas.forEach((celulas) => {
    const tr = corpo.insertRow();
    celulas.forEach((c) => {
      const td = tr.insertCell();
      if (Array.isArray(c)) td.append(...c);
      else if (c instanceof Node) td.append(c);
      else td.textContent = c ?? "—";
    });
  });
}

function botao(texto, acao, classe = "") {
  const b = document.createElement("button");
  b.type = "button";
  b.textContent = texto;
  b.className = classe;
  b.onclick = () => acao().catch((e) => avisar(e.message, "falha"));
  return b;
}

function preencher(form, item) {
  for (const campo of form.querySelectorAll("[name]")) campo.value = item[campo.name] ?? "";
  window.scrollTo(0, 0);
}

function acoes(form, recurso, item) {
  return [
    botao("Editar", async () => preencher($(form), item)),
    botao("Excluir", async () => {
      if (!confirm("Confirma a exclusão?")) return;
      await api(`/${recurso}/${item.id}`, "DELETE");
      avisar("Registro excluído.");
      await carregar();
    }, "perigo"),
  ];
}

const data = (iso) => (iso ? iso.split("-").reverse().join("/") : "—");

async function carregarLivros() {
  const livros = await api("/livros?busca=" + encodeURIComponent($("#busca").value));
  tabela("#tab-livros", ["Título", "Autor", "ISBN", "Ano", "Disponíveis", "Ações"],
    livros.map((l) => [l.titulo, l.autor, l.isbn, l.ano,
      `${l.disponiveis} de ${l.quantidade}`, acoes("#form-livro", "livros", l)]));
}

function opcoes(nome, itens, rotulo) {
  const s = $(`#form-emprestimo [name=${nome}]`);
  s.replaceChildren(new Option("Selecione...", ""),
    ...itens.map((i) => new Option(rotulo(i), i.id)));
}

async function carregar() {
  const [resumo, livros, leitores, emprestimos] = await Promise.all(
    ["/resumo", "/livros", "/leitores", "/emprestimos"].map((u) => api(u)));

  $("#cartoes").replaceChildren(...[
    ["Títulos", resumo.titulos], ["Exemplares disponíveis", resumo.disponiveis],
    ["Leitores", resumo.leitores], ["Empréstimos ativos", resumo.ativos],
    ["Atrasados", resumo.atrasados],
  ].map(([rotulo, valor]) => {
    const d = document.createElement("div");
    d.className = "cartao";
    d.append(Object.assign(document.createElement("strong"), { textContent: valor }), rotulo);
    return d;
  }));

  await carregarLivros();
  tabela("#tab-leitores", ["Nome", "E-mail", "Ações"],
    leitores.map((l) => [l.nome, l.email, acoes("#form-leitor", "leitores", l)]));
  opcoes("livro_id", livros, (l) => `${l.titulo} (${l.disponiveis} disp.)`);
  opcoes("leitor_id", leitores, (l) => l.nome);
  tabela("#tab-emprestimos",
    ["Livro", "Leitor", "Retirada", "Prazo", "Devolução", "Situação", "Ações"],
    emprestimos.map((e) => {
      const situacao = Object.assign(document.createElement("span"),
        { textContent: e.situacao, className: e.situacao });
      const devolver = e.data_devolucao ? "—" : botao("Devolver", async () => {
        await api(`/emprestimos/${e.id}/devolucao`, "POST");
        avisar("Devolução registrada.");
        await carregar();
      });
      return [e.titulo, e.leitor, data(e.data_emprestimo), data(e.data_prevista),
        data(e.data_devolucao), situacao, devolver];
    }));
}

function ligarFormulario(id, recurso, mensagem) {
  const form = $(id);
  form.onsubmit = async (ev) => {
    ev.preventDefault();
    const dados = Object.fromEntries(new FormData(form));
    const itemId = dados.id;
    delete dados.id;
    const enviar = ev.submitter;
    enviar.disabled = true; // evita duplo clique
    try {
      await api(`/${recurso}${itemId ? "/" + itemId : ""}`, itemId ? "PUT" : "POST", dados);
      form.reset();
      avisar(mensagem);
      await carregar();
    } catch (e) {
      avisar(e.message, "falha");
    } finally {
      enviar.disabled = false;
    }
  };
  // Campos ocultos não voltam ao padrão com reset().
  form.onreset = () => { if (form.elements.id) form.elements.id.value = ""; };
}

document.querySelectorAll("nav button").forEach((b) => (b.onclick = () => {
  document.querySelectorAll("nav button").forEach((x) => x.classList.toggle("ativa", x === b));
  document.querySelectorAll("main section").forEach((s) => (s.hidden = s.id !== b.dataset.aba));
}));

ligarFormulario("#form-livro", "livros", "Livro salvo.");
ligarFormulario("#form-leitor", "leitores", "Leitor salvo.");
ligarFormulario("#form-emprestimo", "emprestimos", "Empréstimo registrado.");
$("#busca").oninput = () => carregarLivros().catch((e) => avisar(e.message, "falha"));
carregar().catch((e) => avisar(e.message, "falha"));
