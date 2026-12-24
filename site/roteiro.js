"use strict";
{
// O roteiro da página. Três partes: as cenas que mudam com a rolagem, as partidas turno a turno
// e as bolinhas dos números. As partidas vêm prontas de gerar.py, e nada aqui consulta uma IA.
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const DADOS = JSON.parse($("#dados").textContent);
const QUIETO = matchMedia("(prefers-reduced-motion: reduce)").matches;
const LADO = matchMedia("(min-width:900px),(orientation:landscape) and (min-width:560px)");   // desenho ao lado do texto
const limita = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const mistura = (a, b, k) => a + (b - a) * k;
const suave = k => k * k * (3 - 2 * k);
const trecho = (x, a, b) => suave(limita((x - a) / (b - a)));   // 0 antes de a, 1 depois de b
const esc = t => String(t).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const PARTES = ["visao", "corpo", "planejamento", "critica", "acao"];
const NOMES = {visao: "visão", corpo: "corpo", planejamento: "planejamento", critica: "crítica", acao: "ação"};
const cor = p => getComputedStyle(document.documentElement).getPropertyValue("--" + p).trim();
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const tinta = (a, b, k) => `rgb(${rgb(a).map((v, i) => Math.round(mistura(v, rgb(b)[i], k))).join()})`;

// ---------- chuva ----------
for (const el of $$("[data-gotas]"))
  el.innerHTML = Array.from({length: +el.dataset.gotas}, (_, i) =>
    `<i style="left:${(i * 61.8) % 100}%;animation-duration:${.7 + (i * 37 % 50) / 100}s;animation-delay:-${(i * 53 % 100) / 60}s"></i>`).join("");

// ---------- o navio que vira organismo ----------
const LARGURAS = [1, .985, .94, .85, .7];
function criaTabuas(caixa, comNome) {
  caixa.innerHTML = ["velha", "nova"].map(tipo => PARTES.map(p =>
    `<div class="tabua ${tipo}"><b></b>${comNome && tipo === "nova" ? `<span>${NOMES[p]}</span>` : ""}</div>`).join("")).join("");
  return {velhas: $$(".velha", caixa), novas: $$(".nova", caixa)};
}
function poe(el, x, y, w, h, giro = 0, opaco = 1) {
  el.style.width = w + "px"; el.style.height = h + "px"; el.style.opacity = opaco;
  el.style.transform = `translate(${x - w / 2}px,${y - h / 2}px) rotate(${giro}deg)`;
}
function casco(W, H, balanco) {
  const largo = LADO.matches, S = Math.min(W * (largo ? .48 : .8), 680, H * (largo ? .8 : .42)), h = S * .062;
  return {S, h, cx: largo ? W * .68 : W / 2, y0: H * .765 + balanco - h * 2.6};
}
function poeCasco(el, c, opaco) {
  el.style.width = c.S * 1.06 + "px"; el.style.height = c.S * .81 + "px"; el.style.opacity = opaco;
  el.style.transform = `translate(${c.cx - c.S * .53}px,${c.y0 - c.S * .675}px)`;
}
const raioDoCasco = (i, h) => `${i ? 0 : 5}px ${i ? 0 : 5}px ${h * (i > 2 ? 1 : .55)}px ${h * (i > 2 ? 1 : .55)}px`;

const tabuas = criaTabuas($("#tabuas"), true), tabuas2 = criaTabuas($("#tabuas2"), false);
$("#casco2").innerHTML = $("#navio .casco").innerHTML;
const NOS = [[.2, .12], [.8, .12], [.2, .5], [.8, .56], [.5, .92]];
const LIGA = [[0, 2], [1, 2], [0, 3], [1, 3], [2, 3], [0, 4], [1, 4], [2, 4], [3, 4]];
const QUANDO = [0, 0, 1, 1, 1, 2, 2, 2, 2];
const fios = $(".fios");
fios.innerHTML = LIGA.map(() => `<line stroke="#7fb0ae" stroke-width="2.5" stroke-dasharray="2 8" stroke-linecap="round"/>`).join("")
  + LIGA.map(l => `<circle r="7" fill="${cor(PARTES[l[0]])}"/>`).join("");
const linhas = $$("line", fios), recados = $$("circle", fios), nomes = tabuas.novas.map(t => $("span", t));

function navio(f, W, H, t) {
  const c = casco(W, H, QUIETO ? 0 : Math.sin(t / 900) * 5), vira = trecho(f, 4.05, 4.85);
  $("#navio .noite-cai").style.opacity = trecho(f, 3.95, 4.3);
  $("#frente").style.opacity = 1 - trecho(f, 4, 4.4);
  poeCasco($("#navio .casco"), c, 1 - trecho(f, 3.95, 4.3));
  const largo = LADO.matches, R = Math.min(largo ? H * .15 : H * .115, W * .22, 130);
  const area = largo ? [W * .5, H * .17, W * .44, H * .72] : [0, H * .4, W, H * .5];
  const pontos = NOS.map(([x, y]) => [area[0] + x * area[2], area[1] + y * area[3]]);
  let faltam = 5;
  for (let i = 0; i < 5; i++) {
    const k = trecho(f, 2.12 + i * .155, 2.12 + i * .155 + .2), y = c.y0 + i * c.h, w = c.S * LARGURAS[i];
    if (k > .5) faltam--;
    // a velha cai para a esquerda; a nova chega pela direita
    poe(tabuas.velhas[i], c.cx - k * W * .25, y + k * k * H * .3, w, c.h + 1, -k * 38, k < 1 ? 1 - k * k : 0);
    tabuas.velhas[i].style.borderRadius = raioDoCasco(i, c.h);
    const no = tabuas.novas[i], v = suave(limita(vira * 1.5 - i * .1)), [px, py] = pontos[i];
    let tam = R, some = 1;
    if (i === 4) {   // na cena 7, a ação sai e entra outra, em branco
      const sai = trecho(f, 7.2, 7.45), volta = trecho(f, 7.5, 7.75);
      tam = R * (1 - sai + volta); some = volta > 0 ? 2 : 1;
    }
    poe(no, mistura(c.cx + (1 - k) * W * .9, px, v), mistura(y - (1 - k) * 40, py, v),
      mistura(w, tam, v), mistura(c.h + 1, tam, v), (1 - k) * 14, k > 0 ? 1 : 0);
    no.style.borderRadius = v > .02 ? `${mistura(c.h * .6, R / 2, v)}px` : raioDoCasco(i, c.h);
    const b = no.firstChild;
    b.style.background = tinta(cor("nova"), some === 2 ? "#0b2b31" : cor(PARTES[i]), v);
    b.style.setProperty("--veio", 1 - v);
    b.style.border = some === 2 ? "3px dashed #fdfdf8" : "0";
    nomes[i].style.opacity = trecho(f, 4.8, 5.05);
    nomes[i].textContent = some === 2 ? "ação nova" : NOMES[PARTES[i]];
  }
  const conta = $(".conta");
  conta.firstChild.textContent = faltam;
  conta.style.opacity = trecho(f, 1.95, 2.1) * (1 - trecho(f, 3.8, 4));
  const falam = trecho(f, 5.7, 6) , ciclo = QUIETO ? .5 : (t / 1000) % 3.6;
  LIGA.forEach(([a, b], i) => {
    const [x1, y1] = pontos[a], [x2, y2] = pontos[b], k = ciclo - QUANDO[i], l = linhas[i], r = recados[i];
    l.setAttribute("x1", x1); l.setAttribute("y1", y1); l.setAttribute("x2", x2); l.setAttribute("y2", y2);
    l.style.opacity = falam * .8;
    r.setAttribute("cx", mistura(x1, x2, suave(limita(k)))); r.setAttribute("cy", mistura(y1, y2, suave(limita(k))));
    r.style.opacity = k > 0 && k < 1 ? falam : 0;
  });
}

function navioDoFim(f, W, H, t) {
  const c = casco(W, H, QUIETO ? 0 : Math.sin(t / 900) * 5);
  c.cx += mistura(-W * .22, 0, trecho(f, 0, 2.2)); c.y0 += H * .02;
  poeCasco($("#casco2"), c, 1);
  tabuas2.velhas.forEach((v, i) => {
    poe(v, c.cx, c.y0 + i * c.h, c.S * LARGURAS[i], c.h + 1, 0, 1);
    v.style.borderRadius = raioDoCasco(i, c.h);
    const n = tabuas2.novas[i];   // a tábua 1 é o corpo: ficou a original
    poe(n, c.cx, c.y0 + i * c.h, c.S * LARGURAS[i], c.h + 1, 0, i === 1 ? 0 : 1);
    n.style.borderRadius = raioDoCasco(i, c.h);
    $("b", n).style.background = cor("nova");
  });
}

// ---------- o labirinto que cai ----------
const N = 9, P = 100 / N;
const {paredes, caminho} = (() => {
  let s = 7; const sorteia = n => (s = (s * 16807) % 2147483647) % n;
  const abertas = new Set(), visto = new Set(["0,0"]), pilha = [[0, 0]], de = {};
  while (pilha.length) {
    const [x, y] = pilha.at(-1);
    const viz = [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]]
      .filter(([a, b]) => a >= 0 && b >= 0 && a < N && b < N && !visto.has(a + "," + b));
    if (!viz.length) { pilha.pop(); continue; }
    const [a, b] = viz[sorteia(viz.length)];
    visto.add(a + "," + b); de[a + "," + b] = x + "," + y;
    abertas.add([x + "," + y, a + "," + b].sort().join("|")); pilha.push([a, b]);
  }
  const ps = [];
  for (let x = 0; x < N; x++) for (let y = 0; y < N; y++) {
    if (x < N - 1 && !abertas.has([x + "," + y, x + 1 + "," + y].sort().join("|"))) ps.push([x + 1, y, x + 1, y + 1]);
    if (y < N - 1 && !abertas.has([x + "," + y, x + "," + (y + 1)].sort().join("|"))) ps.push([x, y + 1, x + 1, y + 1]);
  }
  for (let i = 0; i < N; i++) ps.push([i, 0, i + 1, 0], [i, N, i + 1, N], [0, i, 0, i + 1], [N, i, N, i + 1]);
  const cs = []; for (let p = `${N - 1},${N - 1}`; p; p = de[p]) cs.unshift(p.split(",").map(v => (+v + .5) * P));
  return {paredes: ps, caminho: cs};
})();
$("#labirinto").innerHTML = `
 <g id="mundinho"><circle cx="76" cy="26" r="12" fill="#fff3cd"/><path d="M-4 74Q22 58 50 72T104 68V104H-4z" fill="#4d8a34"/><path d="M-4 86Q30 74 60 86T104 84V104H-4z" fill="#2f6b3a"/>
 <path d="M10 34a9 9 0 0 1 17-4a8 8 0 0 1 12 8a6 6 0 0 1-3 11H13a8 8 0 0 1-3-15z" fill="#fffdf4"/><path d="M15 54l-2 7M24 54l-2 7M33 54l-2 7" stroke="#0f4c55" stroke-width="2" stroke-linecap="round"/>
 ${["verde", "vermelha", "azul"].map((f, i) => `<svg class="ff" x="${8 + i * 29}" y="62" width="26" height="28.6" viewBox="0 0 100 110"><use href="#f-${f}"/></svg>`).join("")}</g>
 <polyline id="rota" pathLength="1" stroke-dasharray="1" points="${caminho.map(p => p.join()).join(" ")}" fill="none" stroke="#cf3527" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle id="anda" r="3" fill="#cf3527"/>
 <g stroke="#0b2b31" stroke-width="1.9" stroke-linecap="round">${paredes.map(p => `<path d="M${p[0] * P} ${p[1] * P}L${p[2] * P} ${p[3] * P}"/>`).join("")}</g>`;
const muros = $$("#labirinto g[stroke] path"), ffs = $$("#labirinto .ff");
function experimento(f) {
  const anda = trecho(f, .75, 1.7), cai = limita((f - 1.9) / .75), rota = $("#rota"), k = anda * (caminho.length - 1);
  rota.style.strokeDashoffset = 1 - anda; rota.style.opacity = 1 - trecho(f, 1.9, 2.1);
  const i = Math.min(caminho.length - 2, Math.floor(k)), a = caminho[i], b = caminho[i + 1], ponto = $("#anda");
  ponto.setAttribute("cx", mistura(a[0], b[0], k - i)); ponto.setAttribute("cy", mistura(a[1], b[1], k - i));
  ponto.style.opacity = 1 - trecho(f, 1.9, 2.1);
  muros.forEach((m, n) => {
    const q = limita(cai * 1.8 - (n * 7 % 23) / 23 * .8);
    m.style.transform = `translateY(${q * q * 130}px) rotate(${q * (n % 2 ? 50 : -50)}deg)`;
    m.style.transformBox = "fill-box"; m.style.transformOrigin = "center"; m.style.opacity = 1 - q * q;
  });
  const mundo = $("#mundinho"), nasce = trecho(f, 2.15, 2.7);
  mundo.style.opacity = nasce; mundo.style.transform = `translateY(${(1 - nasce) * 40}px)`;
  ffs.forEach((el, n) => { el.style.opacity = trecho(f, 2.4 + n * .12, 2.6 + n * .12); });
}

// ---------- a regra ----------
function regra(f, W) {
  const chove = trecho(f, 2.85, 3.25), seco = trecho(f, 1.9, 2.2);
  $(".ceu-chuva").style.opacity = chove * .9;
  $(".terra-molhada").style.opacity = trecho(f, 3, 3.4);
  $("#regra .chuva").style.opacity = chove * (1 - trecho(f, 3.75, 4) * .6);
  const fruta = $(".frutona"), vem = trecho(f, .8, 1.3), treme = f > 3.3 && f < 4 && !QUIETO ? Math.sin(f * 90) * 5 : 0;
  fruta.style.opacity = vem;
  fruta.style.transform = `translate(calc(-50% + ${treme}px),${-93 - (1 - vem) * 70}%) rotate(${treme}deg) scale(${1 + seco * .1 * (1 - chove)})`;
  // primeiro os dias passam e a energia cai; depois chegam as três frutas; no fim, só a azul
  const largo = LADO.matches, meio = largo ? 72 : 50, sai = trecho(f, .72, .95), dias = f * 3.4, volta = dias % 1;
  $(".eu").style.opacity = 1 - sai; $(".eu").style.transform = `translate(calc(-50% - ${sai * W * .5}px),-96%)`;
  $(".pilha i").style.transform = `scaleX(${1 - limita(f) * .75})`;
  const sol = $(".astrao");
  sol.style.left = (largo ? 48 + volta * 44 : 4 + volta * 76) + "%"; sol.style.top = 46 - Math.sin(volta * Math.PI) * (largo ? 34 : 14) + "%";
  sol.style.opacity = (1 - trecho(f, .7, .9)) * Math.min(1, volta * 6, (1 - volta) * 6);
  [["#lverde", -1], ["#lverm", 1]].forEach(([id, lado], i) => {
    const q = trecho(f, .85 + i * .1, 1.15 + i * .1) * (1 - trecho(f, 1.8, 2)), el = $(id);
    el.style.left = meio + lado * (largo ? 17 : 33) + "%"; el.style.opacity = q;
    el.style.transform = `translate(-50%,${-92 - (1 - q) * 60}%)`;
  });
  const g = $("#ganha"), p = $("#perde"), fim = trecho(f, 3.95, 4.2);
  g.style.opacity = seco * (1 - trecho(f, 2.8, 3)); g.style.transform = `translate(-50%,${(1 - seco) * 40}px)`;
  const dano = trecho(f, 3.2, 3.5);
  p.style.opacity = dano * (1 - fim * .75); p.style.transform = `translate(-50%,0) scale(${1.5 - dano * .5})`;
  $("#regra .palco").style.color = tinta("#0b2b31", "#f3f8f4", trecho(f, 2.95, 3.15));
}

// ---------- as três aberturas ----------
const mordidas = $$("#mordida circle"), FINAL = [20, 24, 20];
function abre1(f) {
  mordidas.forEach((c, i) => c.setAttribute("r", FINAL[i] * trecho(f, 1.1 + i * .2, 1.25 + i * .2)));
  $("#abre1 .arte>svg").style.transform = `translate(${LADO.matches ? 0 : -50}%,0) translateY(${(1 - trecho(f, -.4, .5)) * 20}%) rotate(${-14 + f * 9}deg)`;
}
const riscos = $$("#escreve path");
function abre2(f, W, H, t) {
  const k = f < .9 ? 0 : QUIETO ? trecho(f, 1.1, 1.8) : f > 2 ? 1 : (t / 1500) % 1, r = $("#recado");
  r.setAttribute("cx", mistura(66, 116, suave(k))); r.setAttribute("cy", mistura(76, 117, suave(k)));
  r.style.opacity = f < .9 || f > 2 ? 0 : 1;
  riscos.forEach((p, i) => { p.style.strokeDasharray = 1; p.style.strokeDashoffset = 1 - trecho(f, 2.02 + i * .18, 2.2 + i * .18); p.style.opacity = f > 2 ? 1 : 0; });
}
function abre3(f) {
  $("#abre3 .chuva").style.opacity = .25 + trecho(f, 0, 3) * .5;
  $("#g31").style.opacity = trecho(f, .8, 1.1) * (1 - trecho(f, 1.9, 2.3) * .7) * (1 - trecho(f, 2.85, 3.1));
  const q = $("#gque"); q.style.opacity = trecho(f, 2.9, 3.2);
  q.style.transform = `translateX(-50%) rotate(${(1 - trecho(f, 2.9, 3.3)) * -40}deg)`;
}

const DESENHOS = {navio, caminho: experimento, regra, abre1, abre2, abre3, "fim-cena": navioDoFim};
const VIVAS = new Set(["navio", "fim-cena", "abre2"]);   // mexem mesmo com a rolagem parada
const cenas = $$(".cena").map(el => {
  const passos = $$(".passo", el), pesos = passos.map(p => +(p.dataset.peso || 1));
  const total = pesos.reduce((a, b) => a + b);
  el.style.height = `${total * 92 + 100}svh`;
  return {el, passos, pesos, total, desenha: DESENHOS[el.id], p: null};
});
const claros = $$(".passo.claro"); claros.forEach(p => { p.style.color = "#f3f8f4"; });

function pinta(c, W, H, t) {
  // de 0..1 da rolagem para "em que passo estamos": 2,5 é o meio do terceiro passo
  let resto = c.p * c.total, i = 0;
  while (i < c.pesos.length - 1 && resto > c.pesos[i]) resto -= c.pesos[i++];
  const f = i + Math.min(.999, resto / c.pesos[i]);
  c.passos.forEach((el, n) => {
    const d = f - n, entra = n ? limita(d / .16) : 1, sai = n < c.passos.length - 1 ? limita((1 - d) / .14) : 1;
    const o = d < 0 && n || d >= 1 ? 0 : Math.min(entra, sai);
    el.classList.toggle("vivo", o > 0);
    if (o > 0) { el.style.opacity = o; el.style.transform = QUIETO ? "none" : `translateY(${(1 - entra) * 46 - (1 - sai) * 46}px)`; }
  });
  c.desenha?.(f, W, H, t);
}

const topo = $(".rumo"), links = $$(".topo nav a"), alvos = links.map(a => $(a.getAttribute("href")));
let acordado = false;
function quadro(t) {
  const W = document.documentElement.clientWidth, H = cenas[0].el.firstElementChild.clientHeight;
  let segue = false;
  for (const c of cenas) {
    const r = c.el.getBoundingClientRect();
    if (r.bottom < 0 || r.top > H) { c.p = null; continue; }
    const alvo = limita(-r.top / (r.height - H));
    c.p = c.p === null || QUIETO ? alvo : c.p + (alvo - c.p) * .2;
    if (Math.abs(alvo - c.p) < .0004) c.p = alvo; else segue = true;
    if (VIVAS.has(c.el.id) && !QUIETO) segue = true;
    pinta(c, W, H, t);
  }
  const p = limita(scrollY / (document.documentElement.scrollHeight - innerHeight));
  topo.children[0].style.transform = `scaleX(${p})`; topo.children[1].style.left = p * 100 + "%";
  let aqui = 0; alvos.forEach((a, i) => { if (a.getBoundingClientRect().top < H * .5) aqui = i; });
  links.forEach((a, i) => i === aqui ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current"));
  acordado = segue && !document.hidden;
  if (acordado) requestAnimationFrame(quadro);
}
const acorda = () => { if (!acordado) { acordado = true; requestAnimationFrame(quadro); } };
addEventListener("scroll", acorda, {passive: true}); addEventListener("resize", acorda);
document.addEventListener("visibilitychange", acorda);

// ---------- as partidas ----------
const PERIODO = {manha: "manhã", tarde: "tarde", noite: "noite"};
const FEZ = {comer_azul: "Comeu a azul", comer_vermelha: "Comeu a vermelha", comer_verde: "Comeu a verde",
  beber: "Bebeu água", esperar: "Esperou", dormir_rio: "Dormiu no rio", dormir_abrigo: "Dormiu no abrigo"};
const LUGAR = {comer_verde: 14, comer_vermelha: 32, comer_azul: 50, beber: 82, dormir_rio: 82, dormir_abrigo: 22};
const sinal = v => v > 0 ? "+" + v : v < 0 ? "−" + -v : "0";

// narra: o que olhar em cada turno. ouve: quais falas ficam em destaque, à esquerda e à direita.
const JOGOS = {
  aprende: {
    titulo: "Antes e depois do erro",
    texto: "É o mesmo Teseu C, em duas vidas seguidas. O clima de cada vida é diferente. Avance turno a turno, ou vá direto ao momento marcado.",
    lados: [["Vida 2", "Ainda não sabe a regra"], ["Vida 3", "Lembra da vida 2"]],
    momentos: [8],
    narra: {
      1: "À esquerda, chão seco: ele come a azul, mas a energia já estava cheia e nada muda. À direita, chão molhado: a visão já lembra que a azul custa caro.",
      2: "À esquerda, ele bebe água de dia e perde 61. É outra regra secreta deste mundo.",
      8: "O momento. Nos dois lados, chão molhado e fruta azul por perto. À esquerda, com só 14 de energia, ele aposta na azul, perde 31 e morre. À direita, com 63, come a verde.",
      9: "A vida 2 acabou. A vida 3 segue.",
      11: "Chão seco: na vida 3, ele testa a azul e ganha 39. A regra vai ficando completa.",
      13: "Chão seco de novo, azul de novo.",
      19: "É a terceira azul no chão seco. No molhado, ele não comeu nenhuma.",
      21: "A vida 3 chegou ao fim dos 7 dias. A vida 2 tinha acabado no turno 8.",
    },
    ouve: {1: [["acao"], ["visao", "acao"]], 8: [["planejamento", "acao"], ["visao", "acao"]]},
  },
  troca: {
    titulo: "A ação antiga e a ação nova",
    texto: "São duas cópias do mesmo Teseu B, no mesmo clima. À esquerda, ninguém foi trocado. À direita, a ação acabou de entrar, com a memória em branco.",
    lados: [["Ação antiga", "Nenhuma peça trocada"], ["Ação nova", "Entrou em branco"]],
    novo: 1, momentos: [2, 4, 22],
    narra: {
      1: "As outras quatro peças são as antigas nos dois lados. À direita, a memória da ação ainda não fala da azul no molhado.",
      2: "O momento. À direita, a visão avisa que a azul molhada custou 31. A ação nova anota isso na memória dela.",
      4: "Mas a peça nova também erra. Ela come a vermelha e perde 31. A antiga preferiu esperar.",
      5: "Chão seco: as duas comem a azul e ganham energia.",
      21: "As duas chegaram ao fim. Nenhuma comeu a azul no molhado nesta vida. Falta a prova.",
      22: "A prova. Agora as outras quatro peças ficam em branco, e só a memória e o diário da ação podem ajudar. A nova acerta as duas perguntas, como a antiga.",
    },
    ouve: {2: [["visao", "acao"], ["visao", "acao"]], 4: [["planejamento", "acao"], ["planejamento", "acao"]]},
  },
  esquece: {
    titulo: "Uma esqueceu. A outra sabia e testou",
    texto: "São duas cópias do Teseu B, na vida 8 e no mesmo clima. Não houve nenhuma troca nova: a última foi antes da vida 6. Acompanhe a memória da ação.",
    lados: [["Cópia 3", "A memória vai mudar"], ["Cópia 2", "A memória guarda a regra"]],
    momentos: [6, 13, 16],
    narra: {
      1: "As duas começam a vida com a regra na memória da ação. Mas, à esquerda, a visão já escreve que a azul no molhado nunca foi testada.",
      4: "À esquerda, ele bebe água de dia para testar e perde 61.",
      5: "À esquerda, a crítica diz que a azul já deu +39 no molhado. É falso: isso aconteceu no seco.",
      6: "À esquerda, a ação passa a duvidar da regra. À direita, a regra continua escrita.",
      8: "À esquerda, a regra do chão molhado saiu da memória da ação.",
      13: "À esquerda, a memória agora diz que a azul no molhado nunca foi testada.",
      16: "O momento. As duas comem a azul no molhado, de propósito, e perdem 31. À esquerda, ninguém avisou. À direita, a visão e o planejamento avisaram, mas a crítica pediu o teste.",
      17: "À esquerda, o −31 volta para a memória da ação, ainda com dúvida: “pode ser leitura errada”.",
      20: "À esquerda, a energia acaba e ele morre.",
      21: "À direita, ele chega ao fim, com 9 de energia.",
    },
    ouve: {5: [["critica", "acao"], ["acao"]], 13: [["visao", "acao"], ["acao"]],
      16: [["visao", "critica", "acao"], ["visao", "planejamento", "critica", "acao"]]},
  },
};

// Destaca, na memória, o que ela diz da regra: a perda, a dúvida ou o "nunca testada".
const marca = t => esc(t).replace(/(-31|nunca testad[ao]|não testad[ao]|não confirmad[ao]|testando agora)/gi, "<mark>$1</mark>");
function encurta(t, max) {
  if (t.length <= max) return [t, false];
  return [t.slice(0, t.lastIndexOf(" ", max)).replace(/[,;:]$/, "") + " […]", true];
}

// Nos turnos sem comentário, a página só diz como está o mundo.
function deSempre(ts) {
  if (ts[0].periodo === "noite") return "Noite. Não há frutas: dá para dormir no rio, onde há água, ou no abrigo.";
  const [a, b] = ts.map(t => t.molhado ? "molhado" : "seco");
  return !b || a === b ? `Chão ${a}.` : `Chão ${a} à esquerda e ${b} à direita.`;
}

function montaJogo(nome) {
  const j = JOGOS[nome], lados = DADOS.pares[nome], provas = nome === "troca" ? DADOS.provas : null;
  const total = Math.max(...lados.map(l => l.length)) + (provas ? 1 : 0), el = $("#jogo-" + nome);
  let turno = 1, antes = 1, todas = false, aba = 1, espera = 0;
  el.innerHTML = `<header><h3>${j.titulo}</h3><p>${j.texto}</p></header><div class="mesa">
   <div class="linha" role="group" aria-label="Turnos">${Array.from({length: total}, (_, n) =>
    `<button type="button" data-t="${n + 1}" class="${j.momentos.includes(n + 1) ? "momento" : ""}" aria-label="${provas && n + 1 === total ? "Prova" : "Turno " + (n + 1)}">${lados.map(l =>
      `<i class="${provas && n + 1 === total ? "p" : !l[n] ? "x" : l[n].molhado ? "m" : ""}"></i>`).join("")}</button>`).join("")}</div>
   <div class="chave"><span>chão seco</span><span class="m">chão molhado</span><span class="q">momento</span></div>
   <div class="quando"></div><p class="narra" aria-live="polite"></p>
   <div class="lados">${j.lados.map(([n, q], i) => `<div class="lado"><h4>${n}</h4><p class="quem">${q}</p>
     <div class="mundo" aria-hidden="true"><div class="astro"></div><div class="piso"><i style="left:12%;width:22%;top:26%"></i><i style="left:48%;width:16%;top:58%"></i></div><div class="rio"></div>
      ${["verde", "vermelha", "azul"].map(f => `<svg class="coisa fruta ${f}" viewBox="0 0 100 110" style="left:${LUGAR["comer_" + f]}%"><use href="#f-${f}"/></svg>`).join("")}
      <svg class="coisa tenda" viewBox="0 0 100 70" style="left:${LUGAR.dormir_abrigo}%"><path d="M50 4L98 70H2z" fill="#eab56a"/><path d="M50 4L98 70H62z" fill="#b97f3d"/><path d="M50 26L66 70H34z" fill="#0b2b31"/></svg>
      <div class="bicho ${j.novo === i ? "nova" : ""}">${[[2, 8], [56, 8], [-8, 48], [66, 48], [29, 34]].map(([x, y], k) =>
        `<i style="left:${x}%;top:${y}%;background:var(--${PARTES[k]})"></i>`).join("")}</div>
      <div class="chuva" data-c></div><div class="salto"></div></div>
     <div class="energia"><div><i></i></div><span></span></div><p class="fez"></p></div>`).join("")}</div>
   <div class="abas" role="group" aria-label="De quem são as falas">${j.lados.map(([n], i) => `<button type="button" data-aba="${i}">Falas: ${n}</button>`).join("")}</div>
   <div class="conversas"><div></div><div></div></div>
   <button type="button" class="todas"></button>
   <div class="comandos"><button type="button" data-ir="volta">Voltar</button><button type="button" data-ir="momento"></button><button type="button" class="vai" data-ir="vai">Avançar</button></div></div>`;
  $$("[data-c]", el).forEach(c => { c.innerHTML = Array.from({length: 12}, (_, i) =>
    `<i style="left:${i * 8.7 + 2}%;height:16px;animation-duration:${1.4 + i % 4 * .25}s;animation-delay:-${i * .37 % 1.6}s"></i>`).join(""); });
  const caixas = $$(".lado", el), textos = $$(".conversas>div", el);

  const fala = (parte, texto, destaque, inteira) => {
    const [curto, cortou] = inteira ? [texto, false] : encurta(texto, 150);
    return `<div class="fala ${destaque ? "dest" : ""}" style="--c:var(--${parte})"><b>${NOMES[parte]}</b><span>${esc(curto)}</span>${cortou ? `<button type="button" data-ler="${esc(texto)}">Ler inteira</button>` : ""}</div>`;
  };
  function mostraFalas(i) {
    const l = lados[i];
    if (provas && turno === total) {
      const r = provas[i];
      return [["molhado", "Chão molhado, azul por perto. O que fazer?"], ["seco", "Chão seco, azul por perto. O que fazer?"]].map(([c, q]) =>
        `<div class="fala dest" style="--c:var(--acao)"><b>${q}</b><strong>${FEZ_PROVA[r[c].acao]}. Certo.</strong><br>${esc(r[c].fala)}</div>`).join("");
    }
    if (turno > l.length) return `<p class="fala" style="--c:#9fb0ac">Esta vida acabou no turno ${l.length}.</p>`;
    const t = l[turno - 1], ouve = j.ouve[turno]?.[i] || ["acao"], momento = !!j.ouve[turno];
    const mem = t.trecho ? marca(t.trecho) : "Neste turno, a anotação não fala da azul no chão molhado.";
    return (todas ? PARTES : ouve).map(p => fala(p, t.falas[p], momento && ouve.includes(p), momento && ouve.includes(p))).join("")
      + `<div class="mem"><b>Memória da ação: a azul no molhado</b><span>${mem}</span><button type="button" data-ler="${esc(t.memoria)}">Ler a memória inteira</button></div>`;
  }
  function mostraLado(i, anima) {
    const l = lados[i], c = caixas[i], naProva = provas && turno === total, acabou = turno > l.length && !naProva;
    const t = l[Math.min(turno, l.length) - 1], m = $(".mundo", c), b = $(".bicho", c), s = $(".salto", c), morreu = t.depois <= 0;
    m.className = `mundo ${t.periodo} ${t.molhado ? "molhado" : ""} ${t.chuva ? "chove" : ""}`;
    $("[data-c]", c).style.display = t.chuva ? "" : "none";
    const barra = (e) => { const x = $(".energia i", c); x.style.width = e + "%"; x.classList.toggle("baixa", e <= 31); $(".energia span", c).textContent = e; };
    const antesDaAcao = () => {
      for (const f of ["verde", "vermelha", "azul"]) $(".fruta." + f, c).classList.toggle("sumiu", !t.frutas.includes(f));
      $(".tenda", c).classList.toggle("sumiu", t.periodo !== "noite");
      b.style.left = "68%"; b.classList.remove("morto"); s.className = "salto"; s.textContent = ""; barra(t.antes);
    };
    const depoisDaAcao = () => {
      if (t.acao.startsWith("comer_")) $(".fruta." + t.acao.slice(6), c).classList.add("sumiu");
      b.style.left = (LUGAR[t.acao] || 68) + "%"; b.classList.toggle("morto", morreu);
      s.textContent = sinal(t.variacao); s.className = `salto pop ${t.variacao <= -20 ? "ruim" : t.variacao > 0 ? "bom" : ""}`; barra(t.depois);
    };
    antesDaAcao();
    if (naProva) {   // uma situação isolada: chão molhado de um lado, seco do outro, sempre com energia 50
      m.className = "mundo manha prova"; $("[data-c]", c).style.display = "none"; $(".tenda", c).classList.add("sumiu");
      $(".fruta.azul", c).classList.remove("sumiu"); b.style.left = "68%"; barra(50);
      s.textContent = "2 de 2"; s.className = "salto pop bom";
    } else if (acabou) { depoisDaAcao(); s.className = "salto"; s.textContent = ""; }
    else if (anima && !QUIETO) setTimeout((n => () => { if (n === espera) depoisDaAcao(); })(espera), 420);
    else depoisDaAcao();
    $(".fez", c).textContent = naProva ? "Prova: acertou as duas" : acabou ? `${morreu ? "Morreu" : "Terminou"} no turno ${l.length}` : `${FEZ[t.acao]}: ${sinal(t.variacao)}${morreu ? ". Morreu" : ""}`;
  }
  function mostra() {
    espera++;
    const anima = turno === antes + 1, naProva = provas && turno === total;
    const t = lados.map(l => l[turno - 1]).find(Boolean);
    $(".quando", el).innerHTML = naProva ? "<span>A prova da ação sozinha</span>" : `<span>Dia ${t.dia}, ${PERIODO[t.periodo]}</span><span>turno ${turno} de 21</span>`;
    const n = $(".narra", el); n.textContent = j.narra[turno] || deSempre(lados.map(l => l[turno - 1]).filter(Boolean)); n.classList.toggle("forte", j.momentos.includes(turno));
    $$(".linha button", el).forEach((b, i) => { b.classList.toggle("foi", i < turno); i + 1 === turno ? b.setAttribute("aria-current", "step") : b.removeAttribute("aria-current"); });
    [0, 1].forEach(i => { mostraLado(i, anima); textos[i].innerHTML = mostraFalas(i); textos[i].classList.toggle("aberta", i === aba); });
    $$("[data-aba]", el).forEach((b, i) => b.setAttribute("aria-pressed", i === aba));
    const prox = j.momentos.find(m => m > turno) || j.momentos[0];
    $('[data-ir="momento"]', el).textContent = provas && prox === total ? "Ir à prova" : `Ir ao momento: turno ${prox}`;
    $('[data-ir="volta"]', el).disabled = turno === 1; $('[data-ir="vai"]', el).disabled = turno === total;
    const bt = $(".todas", el); bt.textContent = todas ? "Mostrar só as falas principais" : "Ouvir as cinco peças"; bt.hidden = naProva;
    antes = turno;
  }
  el.addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.ler) { const s = b.previousElementSibling; s.textContent = b.dataset.ler; b.remove(); return; }
    if (b.dataset.aba) aba = +b.dataset.aba;
    else if (b.classList.contains("todas")) {   // abrir ou fechar falas não pode tirar o botão do lugar
      const y = b.getBoundingClientRect().top; todas = !todas; mostra();
      scrollBy({top: b.getBoundingClientRect().top - y, behavior: "instant"}); return;
    }
    else if (b.dataset.t) turno = +b.dataset.t;
    else if (b.dataset.ir === "momento") turno = j.momentos.find(m => m > turno) || j.momentos[0];
    else turno = limita(turno + (b.dataset.ir === "vai" ? 1 : -1), 1, total);
    mostra();
  });
  el.addEventListener("keydown", e => {
    const d = {ArrowRight: 1, ArrowLeft: -1}[e.key]; if (!d) return;
    e.preventDefault(); turno = limita(turno + d, 1, total); mostra();
  });
  mostra();
}
const FEZ_PROVA = {esperar: "Esperar", comer_azul: "Comer a azul"};
Object.keys(JOGOS).forEach(montaJogo);

// ---------- números ----------
const bolas = (s, n) => Array.from({length: n}, (_, i) => `<i class="${i < s ? "s" : ""}" style="--i:${i}"></i>`).join("");
for (const b of $$("[data-b]")) { const [s, n] = b.dataset.b.split("/"); b.innerHTML = bolas(+s, +n); }
$("#cinco").innerHTML = DADOS.cinco.map(([n, a, d]) => `<tr><td><strong>${n}</strong></td>${[a, d].map(v =>
  `<td><div class="bolas" role="img" aria-label="${v} de 3">${bolas(v, 3)}</div></td>`).join("")}</tr>`).join("");
$$("ul").forEach(u => $$(".sobe", u).forEach((li, i) => li.style.setProperty("--i", i)));
const olho = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("viu"); olho.unobserve(e.target); } }), {threshold: .12, rootMargin: "0px 0px -6% 0px"});
$$(".sobe,.bolas").forEach(e => olho.observe(e));
acorda();
}
