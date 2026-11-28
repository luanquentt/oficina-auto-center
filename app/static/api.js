/* Funções compartilhadas pelas telas: chamadas à API e exibição de erros. */

async function requisitar(metodo, url, corpo) {
  const opcoes = { method: metodo, headers: {} };
  if (corpo !== undefined) {
    opcoes.headers["Content-Type"] = "application/json";
    opcoes.body = JSON.stringify(corpo);
  }

  let resposta;
  try {
    resposta = await fetch(url, opcoes);
  } catch (_) {
    throw { mensagem: "Não foi possível conectar ao servidor.", campos: {} };
  }

  if (resposta.status === 204) return null;

  const dados = await resposta.json().catch(() => ({}));
  if (!resposta.ok) {
    throw {
      mensagem: dados.erro || "Erro inesperado.",
      campos: dados.campos || {},
    };
  }
  return dados;
}

const api = {
  listarVeiculos: () => requisitar("GET", "/api/veiculos"),
  obterVeiculo: (id) => requisitar("GET", `/api/veiculos/${id}`),
  criarVeiculo: (v) => requisitar("POST", "/api/veiculos", v),
  atualizarVeiculo: (id, v) => requisitar("PUT", `/api/veiculos/${id}`, v),
  excluirVeiculo: (id) => requisitar("DELETE", `/api/veiculos/${id}`),

  listarOrdens: (veiculoId) => requisitar("GET", `/api/veiculos/${veiculoId}/ordens`),
  criarOrdem: (veiculoId, o) => requisitar("POST", `/api/veiculos/${veiculoId}/ordens`, o),
  atualizarOrdem: (id, o) => requisitar("PUT", `/api/ordens/${id}`, o),
  excluirOrdem: (id) => requisitar("DELETE", `/api/ordens/${id}`),
};

function parametroUrl(nome) {
  return new URLSearchParams(window.location.search).get(nome);
}

function limparErros(formulario, caixaErros) {
  caixaErros.hidden = true;
  caixaErros.textContent = "";
  formulario.querySelectorAll(".invalido").forEach((el) => el.classList.remove("invalido"));
  formulario.querySelectorAll(".msg-campo").forEach((el) => (el.textContent = ""));
}

function mostrarErros(formulario, caixaErros, erro) {
  caixaErros.textContent = erro.mensagem;
  caixaErros.hidden = false;
  Object.entries(erro.campos || {}).forEach(([campo, mensagem]) => {
    const entrada = formulario.elements[campo];
    const aviso = formulario.querySelector(`[data-erro="${campo}"]`);
    if (entrada) entrada.classList.add("invalido");
    if (aviso) aviso.textContent = mensagem;
  });
}

function lerFormulario(formulario) {
  const dados = {};
  new FormData(formulario).forEach((valor, campo) => (dados[campo] = valor));
  return dados;
}

function celula(texto, classe) {
  const td = document.createElement("td");
  if (classe === "placa") {
    const chapa = document.createElement("span");
    chapa.className = "chapa";
    chapa.textContent = texto;
    td.append(chapa);
  } else {
    td.textContent = texto;
  }
  if (classe) td.className = classe;
  return td;
}

function botao(texto, classes, aoClicar) {
  const el = document.createElement("button");
  el.type = "button";
  el.className = `botao pequeno ${classes || ""}`.trim();
  el.textContent = texto;
  el.addEventListener("click", aoClicar);
  return el;
}

function formatarMoeda(valor) {
  return Number(valor).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
}

function formatarData(iso, vazio = "—") {
  if (!iso) return vazio;
  const [ano, mes, dia] = iso.split("-");
  return `${dia}/${mes}/${ano}`;
}

/* Máscara dd/mm/aaaa: o usuário digita só números e as barras entram sozinhas. */
function aplicarMascaraData(campo) {
  campo.addEventListener("input", () => {
    const numeros = campo.value.replace(/\D/g, "").slice(0, 8);
    const partes = [numeros.slice(0, 2), numeros.slice(2, 4), numeros.slice(4, 8)];
    campo.value = partes.filter(Boolean).join("/");
  });
}
