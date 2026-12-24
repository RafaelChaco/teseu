"use strict";
// Tudo o que é desenhado: o mar, o navio de tábuas, o Teseu (cinco peças empilhadas) e a ilha.
// Cada função recebe um contexto de canvas, as medidas e um estado. O mesmo estado dá sempre o
// mesmo desenho, e por isso a rolagem pode ir e voltar.
const QUIETO = matchMedia("(prefers-reduced-motion: reduce)").matches;
const TAU = Math.PI * 2;
const limita = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const mistura = (a, b, k) => a + (b - a) * k;
const parte = (x, a, b) => limita((x - a) / (b - a));
const macio = k => k * k * (3 - 2 * k);
const trecho = (x, a, b) => macio(parte(x, a, b));
const saiForte = k => 1 - (1 - k) ** 3;
const passa = k => { const c = 1.9, q = k - 1; return 1 + (c + 1) * q ** 3 + c * q * q; };   // passa do ponto e volta
const acaso = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const tinta = (a, b, k) => { const p = rgb(a), q = rgb(b); return "#" + p.map((v, i) => Math.round(mistura(v, q[i], limita(k))).toString(16).padStart(2, "0")).join(""); };
const TINTA = "#14283c", COBALTO = "#2f49d6", VERMELHO = "#d93f2e";
const PECAS = ["visao", "planejamento", "critica", "corpo", "acao"];   // de cima para baixo
const CORES = {visao: "#f7bd3f", planejamento: "#41ad8c", critica: "#9a82e6", corpo: "#f07a5a", acao: "#fff6e3"};
const NOMES = {visao: "visão", planejamento: "planejamento", critica: "crítica", corpo: "corpo", acao: "ação"};
const VELHAS = ["#8d5a34", "#7a4a29", "#94613a", "#74472a", "#85532f"], NOVA = ["#f3bf74", "#eeb566", "#f6c67e", "#edb263", "#f1bb6e"];

function forma(c, pts, cor) {
  c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); c.fillStyle = cor; c.fill();
}
function bola(c, x, y, r, cor) { c.beginPath(); c.arc(x, y, Math.max(0, r), 0, TAU); c.fillStyle = cor; c.fill(); }
function elipse(c, x, y, a, b, cor) { c.beginPath(); c.ellipse(x, y, Math.max(0, a), Math.max(0, b), 0, 0, TAU); c.fillStyle = cor; c.fill(); }
function traco(c, pts, cor, larg) {
  c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y));
  c.strokeStyle = cor; c.lineWidth = larg; c.lineCap = c.lineJoin = "round"; c.stroke();
}

// ---------- céu e mar ----------
// fase: 0 manhã cedo, 1 dia, 2 fim de tarde, 3 noite, 4 manhã cedo de novo
const CEUS = [["#79cbd0", "#ffe3ad"], ["#4fb4dc", "#d8f0e4"], ["#e4644f", "#ffc873"], ["#0e1f42", "#33588a"]];
const MARES = [["#2f97a3", "#0d5564"], ["#2a93b4", "#0f5a78"], ["#8f4f63", "#3a2f57"], ["#1a3c66", "#0b1c38"]];
function daFase(lista, fase, n) {
  const f = ((fase % 4) + 4) % 4, i = Math.floor(f);
  return tinta(lista[i][n], lista[(i + 1) % 4][n], macio(f - i));
}
function ceu(c, W, H, s, t) {
  const g = c.createLinearGradient(0, 0, 0, H * .8), chuva = s.chuva || 0;
  const alto = tinta(daFase(CEUS, s.fase, 0), "#47616d", chuva * .85), baixo = tinta(daFase(CEUS, s.fase, 1), "#9fb7b4", chuva * .85);
  g.addColorStop(0, alto); g.addColorStop(1, baixo); c.fillStyle = g; c.fillRect(0, 0, W, H);
  const f = ((s.fase % 4) + 4) % 4, escuro = Math.max(0, 1 - Math.abs(f - 3) * 1.25) * (1 - chuva);
  if (escuro > 0) for (let i = 0; i < 46; i++) {
    c.globalAlpha = escuro * (.35 + .65 * Math.abs(Math.sin(t / 900 + i * 2.1)));
    bola(c, acaso(i) * W, acaso(i + 90) * H * .55, .8 + acaso(i + 40) * 1.5, "#fff7dc");
  }
  c.globalAlpha = 1;
  const R = Math.min(W, H) * .11 * (s.astro || 1), hz = s.hz * H;
  const andaSol = parte(((f + 1) % 4), .55, 3.45);   // o sol nasce antes da fase 0 e se põe depois da 2
  const sx = mistura(W * .97, W * .3, andaSol), sy = hz + R - Math.sin(andaSol * Math.PI) * hz * (W > H ? .8 : .6);
  c.globalAlpha = 1 - chuva * .8;
  if (andaSol > 0 && andaSol < 1) { c.save(); c.globalAlpha *= .25; bola(c, sx, sy, R * 1.45, "#fff3c9"); c.restore(); bola(c, sx, sy, R, tinta("#fff3c9", "#ffb35c", Math.abs(andaSol - .5) * 1.4)); }
  const lua = parte(f, 2.35, 3.65);
  if (lua > 0 && lua < 1) {
    const lx = W > H ? mistura(W * .64, W * .4, lua) : mistura(W * .98, W * .72, lua), ly = hz + R - Math.sin(lua * Math.PI) * hz * (W > H ? .82 : .58);
    bola(c, lx, ly, R * .62, "#f5efd8"); bola(c, lx + R * .24, ly - R * .12, R * .5, tinta(alto, baixo, .15));
  }
  c.globalAlpha = 1;
  for (let i = 0; i < 4; i++) {
    const larg = W * (.16 + acaso(i + 3) * .1), x = ((acaso(i + 7) * 1.4 + t / 160000 * (1 + i % 2)) % 1.4 - .2) * W, y = H * (.08 + acaso(i + 11) * .2) * (s.nuvemY || 1);
    nuvem(c, x, y, larg * (1 + chuva * .8), tinta(tinta(baixo, "#ffffff", .55), "#5d747c", chuva), .5 + chuva * .4);
  }
}
function nuvem(c, x, y, l, cor, a) {
  c.save(); c.globalAlpha *= a; c.fillStyle = cor; c.beginPath();
  c.arc(x, y, l * .16, Math.PI, TAU); c.arc(x + l * .24, y - l * .06, l * .2, Math.PI * 1.05, TAU); c.arc(x + l * .5, y, l * .15, Math.PI, TAU);
  c.lineTo(x + l * .66, y + l * .05); c.lineTo(x - l * .16, y + l * .05); c.closePath(); c.fill(); c.restore();
}
function onda(c, W, H, y, alt, comp, vel, t, cor, espuma) {
  c.beginPath(); c.moveTo(0, H);
  const f = x => y + Math.sin(x / comp + t * vel) * alt + Math.sin(x / (comp * .43) - t * vel * 1.6) * alt * .35;
  for (let x = 0; x <= W + 12; x += 12) c.lineTo(x, f(x));
  c.lineTo(W, H); c.closePath(); c.fillStyle = cor; c.fill();
  if (espuma) { c.beginPath(); for (let x = 0; x <= W + 12; x += 12) c.lineTo(x, f(x) + 1); c.strokeStyle = espuma; c.lineWidth = 2; c.stroke(); }
}

// ---------- as tábuas ----------
// Uma tábua é uma fila de pontos em cima e outra embaixo. Assim, a mesma tábua pode ser curva no
// casco e reta no corpo do Teseu, e passar de uma forma para a outra.
const PONTOS = 18;
const alturaTopo = s => -132 - 60 * s * s - (s > 0 ? 34 * s ** 4 : 14 * s ** 4), alturaQuilha = s => 38 - 30 * s * s;
const meiaLarga = v => 298 - 112 * v ** 1.6;
const noCasco = (v, s) => [s * meiaLarga(v), mistura(alturaTopo(s), alturaQuilha(s), v)];
function tabuaDoCasco(i) {
  const cima = [], baixo = [];
  for (let n = 0; n <= PONTOS; n++) { const s = n / PONTOS * 2 - 1; cima.push(noCasco(i / 5, s)); baixo.push(noCasco((i + 1) / 5, s)); }
  return {cima, baixo};
}
function laje(l, h, r = h * .42) {
  const cima = [], baixo = [];
  for (let n = 0; n <= PONTOS; n++) {
    const x = -Math.cos(n / PONTOS * Math.PI) * l / 2, d = Math.max(0, Math.abs(x) - (l / 2 - r)), y = r - Math.sqrt(Math.max(0, r * r - d * d));
    cima.push([x, -h / 2 + y]); baixo.push([x, h / 2 - y]);
  }
  return {cima, baixo};
}
const TABUAS = PECAS.map((_, i) => tabuaDoCasco(i));
const CENTROS = PECAS.map((_, i) => noCasco((i + .5) / 5, 0));
const leva = (tb, f) => ({cima: tb.cima.map(f), baixo: tb.baixo.map(f)});
const entre = (a, b, k) => ({cima: a.cima.map((p, i) => [mistura(p[0], b.cima[i][0], k), mistura(p[1], b.cima[i][1], k)]), baixo: a.baixo.map((p, i) => [mistura(p[0], b.baixo[i][0], k), mistura(p[1], b.baixo[i][1], k)])});
function pintaTabua(c, tb, cor, o = {}) {
  const {cima, baixo} = tb, meio = q => cima.map((p, i) => [mistura(p[0], baixo[i][0], q), mistura(p[1], baixo[i][1], q)]);
  forma(c, [...cima, ...baixo.slice().reverse()], cor);
  forma(c, [...meio(.72), ...baixo.slice().reverse()], tinta(cor, "#2a1430", .2));                 // sombra embaixo
  forma(c, [...cima, ...meio(.13).reverse()], tinta(cor, "#ffffff", o.velha ? .16 : .4));          // luz em cima
  const veio = o.veio ?? 1;
  if (veio > 0) {
    c.save(); c.globalAlpha *= veio; const escuro = tinta(cor, "#2a1430", o.velha ? .38 : .2), n = o.n || 0;
    [.34, .55].forEach((q, j) => { const a = 2 + Math.floor(acaso(n * 7 + j) * 5), b = a + 4 + Math.floor(acaso(n * 5 + j) * 7); traco(c, meio(q).slice(a, b), escuro, o.fino || 1.6); });
    if (o.velha) {   // rachaduras e buracos de cupim
      const m = meio(.45), k = 4 + Math.floor(acaso(n + 60) * 9);
      traco(c, [m[k], [m[k][0] + 9, m[k][1] - 5], [m[k][0] + 20, m[k][1] + 4], [m[k][0] + 34, m[k][1]]], "#3b2115", 2.4);
      for (let j = 0; j < 4; j++) { const p = meio(.3 + acaso(n * 3 + j) * .4)[2 + Math.floor(acaso(n * 9 + j) * 14)]; elipse(c, p[0], p[1], 3.4, 2.2, "#3b2115"); }
    }
    c.restore();
  }
}
const PREGOS = [-.86, -.46, .46, .86];
function prego(c, x, y, r = 3.4) { bola(c, x, y + .8, r, "#2a1430aa"); bola(c, x, y, r, "#c9d3d6"); bola(c, x - r * .3, y - r * .3, r * .35, "#fff"); }

// ---------- o navio ----------
// troca: de 0 (tudo velho) a 1 (tudo novo). fica: uma tábua que nunca é trocada.
function navio(c, s, t) {
  const {troca = 0, vela = 1, fica = -1, chao = 1} = s;
  const local = PECAS.map((_, i) => i === fica ? 0 : parte(troca, i * .165, i * .165 + .34));
  // mastro e vela
  c.save(); c.globalAlpha *= chao;
  traco(c, [[8, -120], [8, -486]], "#5b3620", 13); traco(c, [[5, -130], [5, -484]], "#8a5a35", 3.5);
  const vento = Math.sin(t / 1100) * 7, vy = -462, vh = 24 + 246 * vela;
  traco(c, [[8, -484], [-262, -196]], "#3b2a2255", 2.2); traco(c, [[8, -484], [282, -214]], "#3b2a2255", 2.2);
  const lado = q => 170 + Math.sin(q * Math.PI) * (12 + vento) * vela;
  c.beginPath(); c.moveTo(-162, vy);
  c.bezierCurveTo(-162 - 26 * vela, vy + vh * .4, -176 * mistura(.94, 1, vela), vy + vh * .8, -150, vy + vh);
  c.quadraticCurveTo(10 + vento, vy + vh + (30 + vento) * vela, 170, vy + vh);
  c.bezierCurveTo(206 + vento * vela, vy + vh * .75, 206 + vento * vela, vy + vh * .3, 178, vy); c.closePath();
  c.save(); c.clip(); c.fillStyle = "#fff8e6"; c.fillRect(-220, vy - 5, 460, 330);
  c.fillStyle = COBALTO; if (vela > .05) { c.globalAlpha *= .95; c.fillRect(-220, vy + vh * .06, 460, vh * .1); c.fillRect(-220, vy + vh * .86, 460, vh * .1); }
  c.save(); c.translate(10 + vento * .5, vy + vh * .5); c.scale(1, vela); c.globalAlpha *= trecho(vela, .3, .8);   // a cabeça do Minotauro
  c.fillStyle = COBALTO; c.beginPath(); c.moveTo(-64, -62); c.bezierCurveTo(-72, 0, -38, 8, -22, 8); c.lineTo(-17, 62); c.quadraticCurveTo(0, 78, 17, 62); c.lineTo(22, 8); c.bezierCurveTo(38, 8, 72, 0, 64, -62);
  c.bezierCurveTo(50, -26, 30, -20, 18, -20); c.lineTo(-18, -20); c.bezierCurveTo(-30, -20, -50, -26, -64, -62); c.fill();
  bola(c, -8, 14, 3.6, "#fff8e6"); bola(c, 8, 14, 3.6, "#fff8e6"); c.restore();
  c.fillStyle = "#c9a77a33"; c.beginPath(); c.moveTo(95, vy - 4); c.quadraticCurveTo(70, vy + vh * .5, 90, vy + vh + 40); c.lineTo(260, vy + vh + 40); c.lineTo(260, vy - 4); c.fill(); c.restore();
  traco(c, [[-184, -464], [200, -464]], "#5b3620", 12); traco(c, [[-184, -467], [200, -467]], "#8a5a35", 3.4);
  // popa e proa
  c.lineCap = "round"; c.strokeStyle = "#5b3620"; c.lineWidth = 25; c.beginPath(); c.moveTo(-262, -160); c.bezierCurveTo(-330, -230, -330, -318, -262, -326); c.stroke();
  c.lineWidth = 11; c.beginPath(); c.moveTo(-262, -326); c.bezierCurveTo(-226, -326, -226, -284, -252, -284); c.stroke();
  c.lineWidth = 27; c.beginPath(); c.moveTo(262, -174); c.bezierCurveTo(312, -226, 306, -278, 330, -300); c.stroke();
  bola(c, 331, -304, 15, "#5b3620"); bola(c, 331, -304, 8, "#f3bf74");
  c.restore();
  // o esqueleto, que aparece quando falta uma tábua
  c.save(); c.globalAlpha *= chao;
  const dentro = []; for (let n = 0; n <= PONTOS; n++) dentro.push(noCasco(.02, n / PONTOS * 2 - 1)); for (let n = PONTOS; n >= 0; n--) dentro.push(noCasco(.97, n / PONTOS * 2 - 1));
  forma(c, dentro, "#23130f");
  for (let k = -4; k <= 4; k++) { const q = k / 4.6; traco(c, [noCasco(.03, q), noCasco(.5, q), noCasco(.96, q)], "#6b4128", 11); traco(c, [noCasco(.03, q), noCasco(.5, q), noCasco(.96, q)].map(p => [p[0] - 3, p[1]]), "#8f5c38", 2.6); }
  c.restore();
  // as tábuas presas
  for (let i = 4; i >= 0; i--) {
    const k = local[i], [cx, cy] = CENTROS[i], preso = p => prego(c, ...noCasco((i + .5) / 5, p));
    if (k < .14 && !(s.solta?.[i] > 0)) {
      const treme = k > .02 ? Math.sin(k * 700) * 1.6 : 0;
      c.save(); c.translate(treme, 0); pintaTabua(c, TABUAS[i], VELHAS[i], {velha: true, n: i}); if (k <= 0) PREGOS.forEach(preso); c.restore();
    } else if (k >= .8 && !(s.solta?.[i] > 0)) {
      const bate = Math.sin(parte(k, .8, .9) * Math.PI) * 3;
      c.save(); c.translate(0, bate); pintaTabua(c, TABUAS[i], NOVA[i], {n: i + 9});
      PREGOS.forEach((p, j) => {
        const q = parte(k, .82 + j * .025, .87 + j * .025); if (q <= 0) return;
        const [x, y] = noCasco((i + .5) / 5, p); prego(c, x, y - (1 - q) * 26, 3.4 + (1 - q) * 4);
        const luz = k < 1 ? Math.sin(parte(k, .865 + j * .025, .925 + j * .025) * Math.PI) : 0;
        if (luz > 0) for (let r = 0; r < 6; r++) { const a = r / 6 * TAU + .4; traco(c, [[x + Math.cos(a) * 9, y + Math.sin(a) * 9], [x + Math.cos(a) * (9 + luz * 13), y + Math.sin(a) * (9 + luz * 13)]], "#fff6d8", 2.6); }
      });
      c.restore();
    }
  }
  if (chao > 0 && !s.solta?.[0]) {   // a borda e os escudos
    const borda = []; for (let n = 0; n <= PONTOS; n++) borda.push(noCasco(-.015, n / PONTOS * 2 - 1));
    c.save(); c.globalAlpha *= chao; traco(c, borda, "#4a2b1a", 11); traco(c, borda.map(p => [p[0], p[1] - 3]), "#9a673f", 3.2);
    [-.66, -.4, -.14, .14, .4, .66].forEach((q, i) => { const [x, y] = noCasco(-.05, q); bola(c, x, y - 2, 17, "#4a2b1a"); bola(c, x, y - 3, 15, i % 2 ? COBALTO : "#fff1d0"); bola(c, x, y - 3, 6, i % 2 ? "#fff1d0" : VERMELHO); }); c.restore();
  }
  return local;
}
// O que se mexe por fora do casco: pregos que saltam, tábuas que caem e tábuas que descem na corda.
// curta: no celular, a corda some antes de chegar ao texto.
function oficina(c, local, t, frente, curta) {
  const corda = c.createLinearGradient(0, -760, 0, -480); corda.addColorStop(0, curta ? "#6b513800" : "#6b5138"); corda.addColorStop(1, "#6b5138");
  local.forEach((k, i) => {
    if (k <= 0 || k >= 1) return;
    const [cx, cy] = CENTROS[i], sinal = i % 2 ? 1 : -1, agua = 26;
    const cai = parte(k, .12, .4), y0 = cy, queda = 620 * Math.max(0, cai - .28) ** 2 * 1.9;
    if (!frente && k >= .14 && cai < 1) {
      const gira = sinal * (saiForte(parte(cai, 0, .34)) * .2 + Math.max(0, cai - .28) * .8);
      const dx = sinal * -(cai * cai * 70), pe = -sinal * 215;   // gira presa por uma ponta, depois solta
      c.save(); c.translate(cx + pe + dx, y0 + queda); c.rotate(gira); c.translate(-pe, 0);
      pintaTabua(c, leva(TABUAS[i], p => [p[0] - cx, p[1] - cy]), VELHAS[i], {velha: true, n: i}); c.restore();
    }
    if (!frente && k > .06 && k < .42) PREGOS.forEach((p, j) => {
      const q = parte(k, .03 + j * .02, .3 + j * .02); if (q <= 0 || q >= 1) return;
      const [x, y] = noCasco((i + .5) / 5, p), vx = (acaso(i * 9 + j) - .5) * 190, vy = -190 - acaso(i * 5 + j) * 120;
      c.save(); c.translate(x + vx * q, y + vy * q + 520 * q * q); c.rotate(q * 14 * (vx > 0 ? 1 : -1)); c.fillStyle = "#c9d3d6"; c.fillRect(-2, -8, 4, 16); c.fillRect(-6, -10, 12, 4); c.restore();
    });
    if (!frente && k >= .8 && k < .97) {   // as cordas sobem de volta
      const sobe = macio(parte(k, .8, .97)) * 760;
      [-1, 1].forEach(l => { const p = TABUAS[i].cima[l < 0 ? 4 : PONTOS - 4]; traco(c, [[p[0] * .97, p[1] + 20 - sobe], [cx + (p[0] - cx) * .86, -820 - (curta ? 0 : sobe)]], corda, 4); c.strokeStyle = "#d9b98a"; c.lineWidth = 5; c.strokeRect(p[0] * .97 - 5, p[1] - 3 - sobe, 10, 40); });
    }
    const espirra = parte(k, .3, .52);
    if (frente && espirra > 0 && espirra < 1) {   // a tábua bate na água: espuma e gotas
      const q = espirra, bx = cx - sinal * 40;
      c.save(); c.globalAlpha = (1 - q) * .8; c.strokeStyle = "#f2fffb"; c.lineWidth = 7 * (1 - q) + 1; c.beginPath(); c.ellipse(bx, agua + 6, 120 + 230 * saiForte(q), 9 + 16 * q, 0, 0, TAU); c.stroke(); c.restore();
      for (let j = 0; j < 54; j++) {
        const a = acaso(i * 31 + j * 7.31) * 2 - 1, b = acaso(i * 17 + j * 3.97 + 50), r = 3 + acaso(j * 5.13 + i) * 9;
        const px = bx + a * 170 + a * (90 + b * 260) * q, py = agua - (170 + b * 420) * (1 - a * a * .55) * q + 620 * q * q;
        c.globalAlpha = limita((1 - q) * 1.8); bola(c, px, py, r * (1 - q * .55), j % 3 ? "#f2fffb" : "#a9dfe4");
      }
      c.globalAlpha = 1;
    }
    if (!frente && k > .36 && k < .8) {
      const d = parte(k, .36, .79), desce = mistura(-700, 0, passa(d) * .985 + d * .015), livre = 1 - trecho(d, .55, 1);
      const balanca = Math.sin(t / 420 + i) * .035 * livre + Math.sin(d * 9) * .06 * livre, topo = -760;
      c.save(); if (curta) c.globalAlpha = trecho(d, 0, .14); c.translate(cx, cy + Math.min(desce, 10)); c.rotate(balanca);
      const tb = leva(TABUAS[i], p => [p[0] - cx, p[1] - cy]), fio = c.createLinearGradient(0, -760 - cy - desce, 0, -480 - cy - desce); fio.addColorStop(0, curta ? "#6b513800" : "#6b5138"); fio.addColorStop(1, "#6b5138");
      [-1, 1].forEach(l => { const p = tb.cima[l < 0 ? 4 : PONTOS - 4]; traco(c, [[p[0], p[1] + 26], [p[0] * .86, topo - cy - desce]], fio, 4); });
      pintaTabua(c, tb, NOVA[i], {n: i + 9});
      [-1, 1].forEach(l => { const p = tb.cima[l < 0 ? 4 : PONTOS - 4]; c.strokeStyle = "#d9b98a"; c.lineWidth = 5; c.strokeRect(p[0] - 5, p[1] - 3, 10, 40); }); c.restore();
    }
  });
}

// ---------- o Teseu ----------
const LARGURA = [2.75, 2.5, 2.7, 3.05, 2.6];
// s: x, y (os pés), u (altura de uma peça), nova (a ação está em branco), pecas[i] = {x, y, r, a}, e a cara
function lugarDaPeca(i, u) { return -(.32 + (4 - i) * 1.02 + .5) * u; }
function teseu(c, s, t) {
  const {x, y, u, amassa = 0, vivo = 1, cinza = 0} = s;
  c.save(); c.translate(x, y); if (s.lado < 0) c.scale(-1, 1);
  if (s.sombra !== 0) { c.save(); c.globalAlpha *= .22 * (s.sombra ?? 1); elipse(c, 0, 2 + (s.pulo || 0), u * 1.7 * (1 - (s.pulo || 0) / (u * 14)), u * .3, TINTA); c.restore(); }
  c.scale(1 + amassa * .5, 1 - amassa);
  const respira = QUIETO ? 0 : Math.sin(t / 620) * .018;
  if (!(s.pecas?.[4]?.a === 0)) {   // os pés, presos na ação
    const p = s.pecas?.[4] || {}; c.save(); c.translate(p.x || 0, p.y || 0); c.rotate(p.r || 0);
    const cor = tinta(s.nova ? "#ffffff" : "#e8d7b4", "#8b8f92", cinza), anda = s.anda || 0;
    [-1, 1].forEach(l => { c.fillStyle = cor; c.beginPath(); c.roundRect(l * u * .62 - u * .42 + (l > 0 ? 0 : -u * .06), -u * .36 - Math.max(0, Math.sin(anda + (l > 0 ? 0 : Math.PI))) * u * .3, u * .84, u * .36, u * .17); c.fill(); }); c.restore();
  }
  for (let i = 4; i >= 0; i--) {
    const p = s.pecas?.[i] || {}, a = p.a ?? 1; if (a <= 0) continue;
    const nome = PECAS[i], nova = i === 4 && s.nova, base = p.cor || (nova ? "#ffffff" : CORES[nome]), cor = tinta(tinta(base, "#8b8f92", cinza), "#ffffff", s.clarao || 0);
    c.save(); c.globalAlpha *= a;
    c.translate((p.x || 0) + (s.inclina || 0) * (4 - i) * u * .13, lugarDaPeca(i, u) * (1 + respira) + (p.y || 0)); c.rotate((p.r || 0) + (s.inclina || 0) * .05 * (4 - i)); c.scale(p.e || 1, p.e || 1);
    pintaTabua(c, laje(LARGURA[i] * u, u * .96), cor, {n: i + 9, veio: (s.veio ?? .55) * (nova ? 0 : 1), fino: u * .035});
    if (nova) { c.setLineDash([u * .17, u * .13]); const l = laje(LARGURA[i] * u, u * .96); c.beginPath(); [...l.cima, ...l.baixo.slice().reverse()].forEach(([X, Y], n) => n ? c.lineTo(X, Y) : c.moveTo(X, Y)); c.closePath(); c.strokeStyle = TINTA; c.lineWidth = u * .07; c.stroke(); c.setLineDash([]); }
    cara(c, i, u, s, t, nova); c.restore();
  }
  c.restore();
}
function cara(c, i, u, s, t, nova) {
  const forca = s.cara ?? 1; if (forca <= 0) return;
  c.globalAlpha *= forca;
  if (i === 0) {
    const pisca = s.dorme || (!QUIETO && t % 3700 < 130) ? .08 : 1, medo = s.medo || 0, [ox, oy] = s.olha || [.1, 0];
    [-1, 1].forEach(l => {
      if (s.vivo === 0) { traco(c, [[l * u * .52 - u * .15, -u * .15], [l * u * .52 + u * .15, u * .15]], TINTA, u * .08); traco(c, [[l * u * .52 + u * .15, -u * .15], [l * u * .52 - u * .15, u * .15]], TINTA, u * .08); return; }
      elipse(c, l * u * .52, 0, u * (.31 + medo * .05), u * (.33 + medo * .07) * pisca, "#fffdf6");
      if (pisca > .5) { elipse(c, l * u * .52 + ox * u, oy * u, u * (.16 - medo * .05), u * (.18 - medo * .05), TINTA); bola(c, l * u * .52 + ox * u - u * .05, oy * u - u * .07, u * .045, "#fff"); }
    });
  } else if (i === 1) {   // o plano: um caminho até um x
    c.setLineDash([u * .02, u * .17]); c.beginPath(); c.moveTo(-u * .72, u * .16); c.bezierCurveTo(-u * .3, -u * .42, u * .1, u * .42, u * .46, -u * .06); c.strokeStyle = "#0f3a33"; c.lineWidth = u * .085; c.lineCap = "round"; c.stroke(); c.setLineDash([]);
    traco(c, [[u * .58, -u * .2], [u * .8, u * .02]], "#0f3a33", u * .085); traco(c, [[u * .8, -u * .2], [u * .58, u * .02]], "#0f3a33", u * .085);
  } else if (i === 2) {
    c.fillStyle = "#2b1c5c"; c.font = `${u * .82}px Titulo, serif`; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText("?", 0, u * .05);
  } else if (i === 3) {   // o coração bate mais forte quando a energia está baixa
    const b = 1 + (QUIETO ? 0 : Math.max(0, Math.sin(t / (s.medo ? 130 : 260))) * .14); c.save(); c.scale(b, b); c.fillStyle = "#7c1f17"; c.beginPath();
    c.moveTo(0, u * .3); c.bezierCurveTo(-u * .5, -u * .04, -u * .26, -u * .38, 0, -u * .13); c.bezierCurveTo(u * .26, -u * .38, u * .5, -u * .04, 0, u * .3); c.fill(); c.restore();
  } else if (nova) {      // a memória da ação nova: linhas que vão aparecendo
    [0, 1, 2].forEach(n => { const q = limita((s.anota || 0) * 3 - n); if (q > 0) traco(c, [[-u * .75, (n - 1) * u * .23], [-u * .75 + u * (n === 2 ? .8 : 1.5) * q, (n - 1) * u * .23]], COBALTO, u * .09); });
  } else traco(c, [[-u * .42, u * .14], [0, -u * .2], [u * .42, u * .14]].map(([a, b]) => [b * -1.4, a]), "#9c8455", u * .1);
}

// ---------- frutas ----------
function fruta(c, qual, x, y, r, o = {}) {
  if (r <= 0) return;
  c.save(); c.translate(x, y); c.rotate(o.r || 0); c.scale(r / 50, r / 50);
  const cor = {azul: "#3450e0", vermelha: "#de4533", verde: "#6fae3d"}[qual], sombra = {azul: "#1f319c", vermelha: "#a5281f", verde: "#46802a"}[qual], luz = {azul: "#93a5ff", vermelha: "#ff9a83", verde: "#c4e28a"}[qual];
  const corpo = () => { c.beginPath(); if (qual === "verde") { c.moveTo(0, -44); c.bezierCurveTo(26, -44, 22, -18, 38, 6); c.bezierCurveTo(56, 40, 24, 52, 0, 50); c.bezierCurveTo(-24, 52, -56, 40, -38, 6); c.bezierCurveTo(-22, -18, -26, -44, 0, -44); } else if (qual === "vermelha") { c.moveTo(0, -34); c.bezierCurveTo(30, -54, 58, -22, 48, 12); c.bezierCurveTo(40, 44, 14, 54, 0, 46); c.bezierCurveTo(-14, 54, -40, 44, -48, 12); c.bezierCurveTo(-58, -22, -30, -54, 0, -34); } else c.arc(0, 2, 48, 0, TAU); };
  traco(c, [[0, -34], [3, -52], [12, -66]], "#5b3620", 7);
  if (qual !== "vermelha") { c.fillStyle = "#4f9a3a"; c.beginPath(); c.moveTo(10, -58); c.quadraticCurveTo(28, -86, 56, -66); c.quadraticCurveTo(34, -44, 10, -58); c.fill(); }
  corpo(); c.save(); c.clip(); c.fillStyle = cor; c.fillRect(-70, -70, 140, 140); c.fillStyle = sombra; c.beginPath(); c.arc(-26, -18, 78, 0, TAU); c.rect(90, -90, -180, 180); c.fill("evenodd");
  c.save(); c.rotate(-.5); elipse(c, -14, -28, 12, 8, luz); c.restore();
  if (qual === "azul") { c.fillStyle = sombra; c.beginPath(); for (let k = 0; k < 10; k++) { const a = k / 10 * TAU - .3, q = k % 2 ? 5 : 12; c.lineTo(6 + Math.cos(a) * q, -36 + Math.sin(a) * q * .6); } c.fill(); }
  c.restore();
  const m = o.mordida || 0;   // mordidas: a cor do fundo entra pela direita
  if (m > 0 && o.fundo) { c.fillStyle = o.fundo; [[46, -20, 22], [50, 12, 26], [30, 40, 22]].forEach(([a, b, q], n) => { const z = limita(m * 3 - n); if (z > 0) { c.beginPath(); c.arc(a, b, q * passa(z), 0, TAU); c.fill(); } }); }
  c.restore();
}

// ---------- a ilha ----------
// Lugares, em fração da largura. O chão muda de cor quando molha.
const LUGAR = {verde: .13, vermelha: .285, azul: .44, casa: .7, rio: .93, abrigo: .2};
function chaoDaIlha(c, W, H, s, t) {
  const gy = s.gy, m = s.molhado || 0, topo = x => gy + Math.sin(x / W * Math.PI) * -H * .012;
  const claro = tinta(tinta("#edbd66", "#3f7478", m), "#22365a", (s.noite || 0) * .45), escuro = tinta(tinta("#d59d4b", "#28565f", m), "#182a4a", (s.noite || 0) * .45);
  const g = c.createLinearGradient(0, gy, 0, H); g.addColorStop(0, claro); g.addColorStop(1, escuro);
  c.beginPath(); c.moveTo(0, H); for (let x = 0; x <= W + 20; x += 20) c.lineTo(x, topo(x)); c.lineTo(W, H); c.closePath(); c.fillStyle = g; c.fill();
  c.beginPath(); for (let x = 0; x <= W + 20; x += 20) c.lineTo(x, topo(x) + 2); c.strokeStyle = tinta(claro, "#ffffff", .35 - m * .15); c.lineWidth = 4; c.stroke();
  if (s.rio !== 0) {   // o rio, à direita
    c.fillStyle = tinta("#3d9fc4", "#1d4570", (s.noite || 0) * .7); c.beginPath(); c.moveTo(W * .86, gy + 1); c.bezierCurveTo(W * .84, gy + (H - gy) * .4, W * .95, gy + (H - gy) * .5, W * .8, H); c.lineTo(W + 2, H); c.lineTo(W + 2, gy - 1); c.closePath(); c.fill();
    c.save(); c.globalAlpha *= .6; for (let i = 0; i < 3; i++) { const y = gy + 10 + i * (H - gy) * .2, x = W * (.91 + .025 * Math.sin(t / 900 + i * 2)); traco(c, [[x, y], [x + W * .035, y]], "#dff6f4", 2.4); } c.restore();
  }
  for (let i = 0; i < 15; i++) {   // tufos e pedras
    const x = W * acaso(i + 200) * .84, y = gy + (H - gy) * (.1 + acaso(i + 230) * .8), e = 5 + acaso(i + 260) * 7;
    c.save(); c.globalAlpha *= .5; if (i % 3) elipse(c, x, y, e, e * .3, escuro); else { const v = Math.sin(t / 700 + i) * 2; [-1, 0, 1].forEach(k => traco(c, [[x + k * 3, y], [x + k * 6 + v, y - e * 1.3]], tinta("#8f7a2e", "#1b4a44", m), 2.4)); } c.restore();
  }
  if (m > 0) [[.12, .3, .1], [.36, .62, .13], [.6, .26, .09], [.68, .8, .12], [.2, .86, .08]].forEach(([a, b, l], i) => {
    const q = trecho(m, i * .12, .5 + i * .12), x = W * a, y = gy + (H - gy) * b, L = W * l * q; c.save(); c.globalAlpha *= .75; elipse(c, x, y, L, L * .15, "#8fd0d6");
    if (s.chuva > .3) { const k = (t / 900 + i * .37) % 1; c.globalAlpha *= 1 - k; c.beginPath(); c.ellipse(x + L * .2, y, L * .6 * k, L * .09 * k, 0, 0, TAU); c.strokeStyle = "#fff"; c.lineWidth = 2; c.stroke(); } c.restore();
  });
}
function chuvarada(c, W, H, forca, t, ate) {
  if (forca <= 0) return;
  c.save(); c.strokeStyle = "#e6f6f4"; c.lineCap = "round";
  const n = Math.min(110, Math.round(W / 9));
  for (let i = 0; i < n; i++) {
    if (acaso(i + 400) > forca) continue;
    const perto = acaso(i + 500), v = 900 + perto * 700, y = ((acaso(i) * H * 1.3 + (QUIETO ? 0 : t) * v / 1000) % (H * 1.15)) - H * .08, x = acaso(i + 300) * W * 1.1 - y * .1, l = 12 + perto * 20;
    if (y > ate + perto * (H - ate)) continue;
    c.globalAlpha = .25 + perto * .4; c.lineWidth = 1.2 + perto * 1.4; c.beginPath(); c.moveTo(x, y); c.lineTo(x - l * .1, y + l); c.stroke();
  }
  c.restore();
}
function tenda(c, x, y, l) {
  forma(c, [[x, y - l * .75], [x + l * .6, y], [x - l * .6, y]], "#f3bf74"); forma(c, [[x, y - l * .75], [x + l * .6, y], [x + l * .15, y]], "#c98a45"); forma(c, [[x, y - l * .5], [x + l * .2, y], [x - l * .2, y]], "#3b2115");
}
function letreiro(c, texto, x, y, tam, cor, a = 1, e = 1, borda = null) {
  if (a <= 0) return; c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(e, e); c.font = `${tam}px Titulo, serif`; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = cor; if (borda) { c.lineJoin = "round"; c.lineWidth = tam * .16; c.strokeStyle = borda; c.strokeText(texto, 0, 0); } c.fillText(texto, 0, 0); c.restore();
}
