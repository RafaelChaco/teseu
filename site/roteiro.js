// O que acontece quando a pessoa rola a página ou avança uma partida.
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const LADO = matchMedia("(min-width:900px),(orientation:landscape) and (min-width:600px)");   // desenho ao lado do texto
const HISTORIAS = JSON.parse($("#dados").textContent);
const esc = t => String(t).replace(/[&<>"']/g, x => `&#${x.charCodeAt(0)};`);
const sinal = v => v > 0 ? "+" + v : v < 0 ? "−" + -v : "0";

function prepara(tela) {   // deixa o canvas nítido e devolve o contexto e as medidas
  const W = tela.clientWidth, H = tela.clientHeight, d = Math.min(devicePixelRatio || 1, 2), c = tela.getContext("2d");
  if (tela.width !== Math.round(W * d) || tela.height !== Math.round(H * d)) { tela.width = Math.round(W * d); tela.height = Math.round(H * d); }
  c.setTransform(d, 0, 0, d, 0, 0); c.clearRect(0, 0, W, H); return [c, W, H];
}
// Pulos: anda de x0 a x1 em n pulinhos. Devolve onde está, a altura e o quanto amassa.
function pula(x0, x1, k, n, alto) {
  const q = (k * n) % 1, ar = k > 0 && k < 1 ? Math.sin(q * Math.PI) : 0;
  return {x: mistura(x0, x1, k), pulo: ar * alto, amassa: k > 0 && k < 1 ? (q < .12 || q > .88 ? .13 : -.06 * ar) : 0, inclina: k > 0 && k < 1 ? Math.cos(q * Math.PI) * .5 * Math.sign(x1 - x0) : 0};
}
function pilha(c, x, y, l, h, v) {   // a energia, desenhada em cima do Teseu
  c.fillStyle = "#14283ccc"; c.beginPath(); c.roundRect(x - l / 2 - 4, y - 4, l + 8, h + 8, h); c.fill();
  c.fillStyle = v < .32 ? "#ff6f59" : "#8fd35b"; c.beginPath(); c.roundRect(x - l / 2, y, Math.max(h, l * v), h, h / 2); c.fill();
}

// ---------- a história: um desenho só, do navio até a ilha ----------
const conta = $(".conta"), role = $(".role"), palco = $("#historia .palco");
function historia(c, W, H, f, t) {
  const largo = LADO.matches, cx = largo ? W * .71 : W * .5;
  const k = largo ? Math.min(W * .53 / 680, H * .62 / 486) : Math.min(W * .97 / 680, H * .47 / 486), mar = largo ? .8 : .83;
  const troca = parte(f, 2.04, 2.96), vela = 1 - trecho(f, 1.82, 2.03) * (1 - trecho(f, 2.97, 3.2)) * .94;
  const m = parte(f, 4.02, 4.8), noite = trecho(f, 4, 4.45) * (1 - trecho(f, 7, 7.4)), seca = trecho(f, 7.05, 7.5);
  const fase = f < 2 ? mistura(.25, .9, f / 2) : f < 4 ? .9 + macio(troca) * 4 : f < 7 ? mistura(.9, 3, trecho(f, 4, 4.5)) : 3 + trecho(f, 7, 7.45) * 1.3;
  const chuva = trecho(f, 8.98, 9.2), molhado = trecho(f, 9.05, 9.3);
  ceu(c, W, H, {fase, chuva, hz: mar - .1, astro: largo ? 1.15 : .95}, t);
  const hora = fase % 4; palco.classList.toggle("escuro", (hora > 2.02 && hora < 3.6) || chuva > .5);
  const longe = daFase(MARES, fase, 0), perto = daFase(MARES, fase, 1), hz = H * (mar - .1), rolo = QUIETO ? 0 : Math.sin(t / 1300);
  const ilha = trecho(f, 4.3, 4.85), gyFim = H * (largo ? .74 : .72), chaoY = mistura(H * 1.08, f < 7 ? H * .86 : mistura(H * .86, gyFim, seca), ilha);
  onda(c, W, H, hz, 4, 70, .0006, t, tinta(longe, "#ffffff", .08)); onda(c, W, H, hz + H * .035, 7, 95, .0009, t, longe);
  // navio
  const base = H * mar + rolo * 4, some = 1 - trecho(m, .02, .42);
  if (f < 5) {
    c.save(); c.translate(cx + (1 - saiForte(Math.min(1, t / 1800))) * W * (QUIETO ? 0 : .3), base + (1 - some) * H * .25); c.scale(k, k); c.rotate(rolo * .014 * some);
    let local = PECAS.map(() => 1);
    if (some > 0) local = navio(c, {troca, vela, chao: some, solta: m > 0 ? [1, 1, 1, 1, 1] : null}, t);
    if (troca > 0 && troca < 1) oficina(c, local, t, false, !largo);
    c.restore();
    onda(c, W, H, base + 12 * k, 9, 120, .0011, t, tinta(longe, perto, .55), "#ffffff40");
    // as velhas ficam boiando
    if (troca > 0 && f < 4.4) local.forEach((q, i) => {
      const vai = trecho(q, .42, 1), b = trecho(q, .4, .55) * (1 - trecho(f, 4.05, 4.35)); if (b <= 0) return;
      const x = mistura(cx - W * .1, largo ? W * (.08 + i * .088) : W * (.12 + i * .17), vai), y = base + H * (.045 + (i % 2) * .035) + (1 - b) * 50 + Math.sin(t / 800 + i * 2) * 5;
      c.save(); c.globalAlpha = b; c.translate(x, y); c.rotate(-.12 + acaso(i) * .24 + Math.sin(t / 1000 + i) * .04); c.scale(k * .36, k * .6); pintaTabua(c, laje(560, 36, 6), VELHAS[i], {velha: true, n: i, veio: 0}); c.restore();
    });
    if (troca > 0 && troca < 1) { c.save(); c.translate(cx, base); c.scale(k, k); oficina(c, local, t, true); c.restore(); }
    onda(c, W, H, base + 34 * k + H * .03, 11, 150, .0014, t, perto, "#ffffff30");
    conta.firstChild.textContent = local.filter(q => q < .14).length; conta.style.opacity = trecho(f, 2, 2.05) * (1 - trecho(f, 3.9, 4));
  } else { onda(c, W, H, base + 12, 9, 120, .0011, t, perto, "#ffffff30"); conta.style.opacity = 0; }
  role.style.opacity = f < .25 ? 1 : 0;
  // a ilha sobe
  const ilhaS = {gy: chaoY, molhado, chuva, noite, rio: 1};
  if (ilha > 0) { if (seca <= 0) monte(c, W, H, chaoY, cx, noite, largo); else { c.save(); if (seca < 1) { monte(c, W, H, chaoY, cx, noite, largo); c.globalAlpha = seca; } chaoDaIlha(c, W, H, ilhaS, t); c.restore(); } }
  if (m <= 0) return;

  // as cinco tábuas saem do casco e se empilham
  const U = largo ? Math.min(H * .112, W * .062) : Math.min(H * .078, W * .125), u2 = largo ? Math.min(H * .062, W * .04) : Math.min(H * .047, W * .075);
  const nomeia = trecho(f, 5.02, 5.2) * (1 - trecho(f, 5.86, 6)), u = mistura(U, u2, seca);
  const cx5 = cx - (largo ? W * .065 : W * .17) * nomeia, pe = chaoY + 4;
  if (m < 1) {
    PECAS.forEach((nome, i) => {
      const q = macio(parte(m, .12 + (4 - i) * .09, .56 + (4 - i) * .09)), [mx, my] = CENTROS[i], gira = Math.sin(q * Math.PI) * (i % 2 ? 1 : -1) * .55;
      const la = {x: cx, y: H * .86 + 4 + lugarDaPeca(i, U)}, ca = {x: cx + mx * k, y: base + my * k}, alto = Math.sin(q * Math.PI) * H * (.16 + i * .025);
      c.save(); c.translate(mistura(ca.x, la.x, q) + Math.sin(q * Math.PI) * (i % 2 ? 1 : -1) * W * .07, mistura(ca.y, la.y, passa(q)) - alto); c.rotate(gira);
      const tb = entre(leva(TABUAS[i], p => [(p[0] - mx) * k, (p[1] - my) * k]), laje(LARGURA[i] * U, U * .96), trecho(q, .1, .85));
      pintaTabua(c, tb, tinta(NOVA[i], CORES[nome], trecho(q, .35, .95)), {n: i + 9, fino: U * .035, veio: 1 - .45 * q}); cara(c, i, U, {cara: trecho(parte(m, .75, 1), i * .1, i * .1 + .5)}, t); c.restore();
    });
    return;
  }
  // trocar a ação
  const sai = parte(f, 6.12, 6.42), vem = parte(f, 6.45, 6.75), pousa = parte(f, 6.72, 6.86), nova = f >= 6.44 && f < 7.3, ergue = trecho(f, 6.05, 6.2) * (1 - trecho(f, 6.7, 6.78));
  const pecas = PECAS.map((_, i) => i < 4 ? {y: -ergue * u * .55} : {});
  if (f > 6.05 && f < 7) {
    if (sai < 1) pecas[4] = {x: -sai * sai * W * .34, y: sai ** 3 * H * .2, r: -sai * 1.5, a: 1 - trecho(sai, .75, 1), cor: tinta(CORES.acao, "#b9b2a2", sai)};
    else pecas[4] = {x: (1 - saiForte(vem)) * W * .5, r: (1 - saiForte(vem)) * .5, a: vem > 0 ? 1 : 0};
  }
  // na ilha: anda, come a azul no seco, volta, come a azul no molhado
  const casa = W * (largo ? .72 : .74), prato = W * (largo ? .53 : .5), s = {x: cx5, y: pe, u, nova, pecas, amassa: Math.sin(pousa * Math.PI) * .12, olha: [.1, 0], cara: 1};
  let energia = 0, come = 0, mordida = 0, perda = 0;
  if (f >= 7) {
    const chega = pula(cx, casa, parte(f, 7.05, 7.5), 4, u * .8), ida = pula(casa, prato + u * 2.1, parte(f, 8.1, 8.4), 2, u * .9), volta = pula(prato + u * 2.1, casa, parte(f, 8.82, 9), 2, u * .7), ida2 = pula(casa, prato + u * 2.1, parte(f, 9.3, 9.5), 2, u * .9);
    const p = f < 8.05 ? chega : f < 8.8 ? ida : f < 9.02 ? volta : ida2;
    come = parte(f, 8.44, 8.58); mordida = f < 9 ? come : parte(f, 9.54, 9.64); perda = parte(f, 9.62, 9.72);
    Object.assign(s, {x: p.x, pulo: p.pulo, y: pe - p.pulo, amassa: p.amassa, inclina: -p.inclina, olha: [f < 9.62 ? -.13 : 0, .04]});
    const bom = Math.sin(parte(f, 8.58, 8.8) * Math.PI); if (bom > 0) { s.pulo = Math.abs(Math.sin(parte(f, 8.58, 8.8) * TAU)) * u; s.y = pe - s.pulo; }
    if (perda > 0) { s.x += Math.sin(perda * 40) * u * .3 * (1 - perda); s.clarao = Math.sin(perda * Math.PI) * .8; s.medo = 1; s.amassa = Math.sin(perda * Math.PI) * .18; }
    energia = f < 8.56 ? mistura(.8, .42, parte(f, 7.3, 8.3)) : f < 9.6 ? mistura(.42, .81, trecho(f, 8.56, 8.68)) : mistura(.81, .5, trecho(f, 9.62, 9.74));
    const tam = u * .92, nasce = n => passa(parte(f, 7.35 + n * .1, 7.55 + n * .1)), fy = pe - tam * .78;
    if (parte(f, 7.35, 7.4) > 0) fruta(c, "verde", W * (largo ? .32 : .12), fy, tam * .8 * nasce(0));
    if (f > 7.45) fruta(c, "vermelha", W * (largo ? .425 : .31), fy, tam * .82 * nasce(1));
    const renova = f < 9.02 ? 1 - trecho(come, .7, 1) : passa(parte(f, 9.04, 9.2)) * (1 - trecho(mordida, .7, 1));
    if (f > 7.55) fruta(c, "azul", prato, fy, tam * nasce(2) * renova * (1 + Math.sin(mordida * 30) * .06 * (mordida < 1 ? 1 : 0)), {r: Math.sin(mordida * 22) * .14 * (mordida < 1 ? 1 : 0)});
    if (mordida > .3) for (let i = 0; i < 16; i++) { const q = parte(f, f < 9 ? 8.5 : 9.58, f < 9 ? 8.72 : 9.8), a = acaso(i) * TAU; if (q > 0 && q < 1) { c.globalAlpha = 1 - q; bola(c, prato + Math.cos(a) * q * u * 3, fy - Math.abs(Math.sin(a)) * q * u * 2.6 + q * q * u * 2, u * .14 * (1 - q * .5), i % 3 ? "#3450e0" : "#93a5ff"); c.globalAlpha = 1; } }
  }
  teseu(c, s, t);
  if (nomeia > 0) PECAS.forEach((nome, i) => {   // o nome e a função de cada peça
    const a = trecho(f, 5.02 + i * .07, 5.18 + i * .07) * (1 - trecho(f, 5.86, 6)), y = pe + lugarDaPeca(i, u), x = cx5 + LARGURA[i] * u / 2, l = u * (largo ? .8 : .45), papel = ["vê o mundo", "propõe", "duvida", "sente a energia", "decide"][i];
    c.save(); c.globalAlpha = a; traco(c, [[x + u * .12, y], [x + l * a, y]], CORES[nome], 3); c.textBaseline = "alphabetic"; c.textAlign = "left"; c.fillStyle = "#fffaf0"; const T = Math.max(20, u * .46);
    c.font = `${T}px Titulo, serif`; c.fillText(NOMES[nome], x + l + u * .16, y + T * .06); c.font = `500 ${Math.max(15, T * .62)}px Texto, sans-serif`; c.globalAlpha = a * .85; c.fillText(papel, x + l + u * .16, y + T * .88); c.restore();
  });
  if (seca > 0) {
    c.save(); c.globalAlpha = trecho(f, 7.25, 7.45); pilha(c, s.x, s.y - u * 6.35, u * 3, u * .32, energia); c.restore();
    chuvarada(c, W, H, chuva, t, chaoY + 20);
    const g = parte(f, 8.56, 8.66), topo = pe - u * 8, tam = largo ? H * .17 : H * .1;
    letreiro(c, "+39", s.x, topo - tam * .2, tam, "#2b7a2f", g * (1 - trecho(f, 8.88, 8.98)), .5 + .5 * passa(g));
    const r = parte(f, 9.62, 9.7); letreiro(c, "−31", s.x, topo - tam * .2, tam, "#ff8a75", r, .5 + .5 * passa(r));
  }
}
function monte(c, W, H, y, cx, noite, largo) {   // o morro onde as peças se empilham
  const a = tinta("#edbd66", "#3a4a7a", noite), l = largo ? W * .3 : W * .75;
  c.beginPath(); c.moveTo(cx - l * 1.5, H + 2); c.bezierCurveTo(cx - l * .8, y + 4, cx - l * .45, y - 2, cx, y - 2); c.bezierCurveTo(cx + l * .45, y - 2, cx + l * .8, y + 4, cx + l * 1.5, H + 2); c.closePath(); c.fillStyle = a; c.fill();
  c.beginPath(); c.moveTo(cx - l * 1.5, H + 2); c.bezierCurveTo(cx - l * .6, y + H * .06, cx + l * .2, y + H * .02, cx + l * 1.5, H + 2); c.closePath(); c.fillStyle = tinta(a, "#101d3c", .22); c.fill();
}

// ---------- as aberturas dos capítulos ----------
function medidas(W, H) {
  const largo = LADO.matches; return {largo, x: largo ? W * .73 : W * .5, y: H * (largo ? .88 : .93), u: largo ? Math.min(H * .125, W * .066) : Math.min(H * .08, W * .135)};
}
function abre1(c, W, H, f, t) {
  const {largo, x, y, u} = medidas(W, H), cai = parte(f, .25, .85), quica = f < .85 ? cai * cai : 1, bate = parte(f, .85, 1), morde = parte(f, 1.08, 1.22), solta = parte(f, 1.22, 1.5), junta = parte(f, 1.58, 1.88);
  const abre = saiForte(solta) * (1 - macio(junta));
  bola(c, x, y - u * 2.9, u * 4.3, "#dbe2ff");
  if (solta > 0 && solta < 1) { c.globalAlpha = 1 - solta; bola(c, x, y - u * 3, u * 9 * saiForte(solta), "#d93f2e"); c.globalAlpha = 1; }
  c.fillStyle = "#1f35ab"; c.beginPath(); c.ellipse(x, y + u * .9, u * 7, u * 1.3, 0, 0, TAU); c.fill();
  const pecas = PECAS.map((_, i) => { const l = i % 2 ? 1 : -1; return {x: l * abre * u * (1.5 + i * .35), y: -Math.sin(solta * Math.PI) * u * (3 - i * .5) * (1 - junta) + abre * u * (4 - i) * .75, r: l * abre * (1.1 + i * .5)}; });
  teseu(c, {x, y, u, pecas, sombra: 0, olha: [f < 1.3 ? -.12 : .06, f < .8 ? -.12 : .02], medo: morde > .5 && junta < 1 ? 1 : 0, cinza: abre * .55, amassa: Math.sin(bate * Math.PI) * .08 + Math.sin(parte(f, 1.86, 1.97) * Math.PI) * .1}, t);
  if (f < 1.24) { const fx = x - u * (largo ? 2.7 : 2.15), fy = mistura(-u * 2, y - u * .9, quica) - Math.sin(bate * Math.PI) * u * .8, e = 1 - trecho(morde, .7, 1);
    fruta(c, "azul", mistura(fx, x - u * 1.2, macio(morde)), fy - morde * u * 2, u * 1.15 * e, {r: cai * 5 - 5}); }
  const g = parte(f, 1.24, 1.36); letreiro(c, "−31", x, y - u * 7.1, u * 1.7, "#fffaf0", g * (1 - trecho(f, 1.62, 1.75)), .4 + .6 * passa(g));
}
function abre2(c, W, H, f, t) {
  const {x, y, u} = medidas(W, H), entra = parte(f, .2, .75), ouve = parte(f, 1.05, 1.85), q = saiForte(entra);
  c.fillStyle = "#e3a21d"; c.beginPath(); c.ellipse(x, y + u * .9, u * 7, u * 1.3, 0, 0, TAU); c.fill();
  const ergue = (1 - trecho(f, .7, .8)) * .6, pecas = PECAS.map((_, i) => i < 4 ? {y: -ergue * u, e: 1 + (ouve > 0 && !QUIETO ? Math.max(0, Math.sin(t / 260 - i * 1.4)) * .035 : 0)} : {x: (1 - q) * W * .5, r: (1 - q) * 1.2});
  teseu(c, {x, y, u, nova: true, anota: ouve, pecas, sombra: 0, olha: ouve > 0 ? [0, .13] : [.13, .08], amassa: Math.sin(parte(f, .78, .92) * Math.PI) * .09}, t);
  if (ouve > 0) for (let i = 0; i < 4; i++) for (let n = 0; n < 2; n++) {   // recados que descem até a peça nova
    const k = QUIETO ? .6 : (t / 1700 + i * .25 + n * .5) % 1, l = i % 2 ? 1 : -1, y0 = y + lugarDaPeca(i, u), y1 = y + lugarDaPeca(4, u), x0 = x + l * LARGURA[i] * u / 2, x1 = x + l * LARGURA[4] * u / 2, fora = u * (1.1 + i * .3);
    const a = 1 - k, px = a ** 3 * x0 + 3 * a * a * k * (x0 + l * fora) + 3 * a * k * k * (x1 + l * fora) + k ** 3 * x1, py = a ** 3 * y0 + 3 * a * a * k * y0 + 3 * a * k * k * y1 + k ** 3 * y1;
    c.globalAlpha = Math.sin(k * Math.PI) * trecho(ouve, 0, .1); bola(c, px, py, u * .17, TINTA); bola(c, px, py, u * .12, CORES[PECAS[i]]); c.globalAlpha = 1;
  }
}
function abre3(c, W, H, f, t) {
  const {largo, x} = medidas(W, H), L = largo ? Math.min(W * .36, H * .66) : W * .74, A = L * 1.08, y = largo ? H * .52 : H * .69, apaga = parte(f, 1.05, 1.75), g = parte(f, 1.7, 1.86);
  chuvarada(c, W, H, .25 + parte(f, .5, 1.6) * .6, t, H);
  c.save(); c.translate(x, y + (1 - saiForte(parte(f, -.6, .3))) * H * .3); c.rotate(-.06 + Math.sin(t / 1900) * .012);
  c.fillStyle = "#0004"; c.fillRect(-L / 2 + 14, -A / 2 + 16, L, A); c.fillStyle = "#fffdf4"; c.fillRect(-L / 2, -A / 2, L, A); c.fillStyle = "#e5574a"; c.fillRect(-L / 2 + L * .1, -A / 2, 2.5, A);
  for (let i = 1; i < 8; i++) { c.fillStyle = "#b9cfe6"; c.fillRect(-L / 2, -A / 2 + A * (.1 + i * .115), L, 1.8); }
  for (let i = 0; i < 7; i++) { const q = trecho(apaga, i * .08, i * .08 + .5); c.globalAlpha = .5 * q; elipse(c, (acaso(i + 70) - .5) * L * .8, (acaso(i + 80) - .5) * A * .7, L * .13 * q, L * .1 * q, "#9fb6e8"); c.globalAlpha = 1; }
  const letras = (txt, cy, tam, n0) => {   // cada letra escorre na sua hora
    c.font = `${tam}px Titulo, serif`; c.textAlign = "left"; c.textBaseline = "middle"; let px = -c.measureText(txt).width / 2 + L * .03;
    [...txt].forEach((ch, i) => { const q = macio(parte(apaga, acaso(i + n0) * .55, acaso(i + n0) * .55 + .45)), l = c.measureText(ch).width; c.save(); c.globalAlpha = 1 - q; c.translate(px + l / 2, cy + q * A * .3); c.rotate((acaso(i + n0 + 9) - .5) * q * 1.4); c.scale(1, 1 + q * .9); c.fillStyle = COBALTO; c.fillText(ch, -l / 2, 0); c.restore(); px += l; });
  };
  letras("azul no molhado", -A * .2, L * .096, 1); letras("−31", A * .1, L * .4, 40);
  letreiro(c, "?", L * .03, 0, L * .7, "#d93f2e", g, .3 + .7 * passa(g)); c.restore();
}
function fim(c, W, H, f, t) {
  const largo = LADO.matches, k = largo ? Math.min(W * .53 / 680, H * .62 / 486) : Math.min(W * .97 / 680, H * .47 / 486), mar = largo ? .8 : .83, fase = mistura(1.55, 2.15, f / 3), rolo = QUIETO ? 0 : Math.sin(t / 1300);
  const cx = largo ? W * .71 : W * .5, base = H * mar + rolo * 4, longe = daFase(MARES, fase, 0), perto = daFase(MARES, fase, 1);
  ceu(c, W, H, {fase, hz: mar - .1, astro: 1.3}, t); onda(c, W, H, H * (mar - .1), 4, 70, .0006, t, tinta(longe, "#ffffff", .08)); onda(c, W, H, H * (mar - .065), 7, 95, .0009, t, longe);
  c.save(); c.translate(cx, base); c.scale(k, k); c.rotate(rolo * .014); navio(c, {troca: 1, fica: 3}, t); c.restore();
  onda(c, W, H, base + 12 * k, 9, 120, .0011, t, tinta(longe, perto, .55), "#ffffff40"); onda(c, W, H, base + 34 * k + H * .03, 11, 150, .0014, t, perto, "#ffffff30");
}

// ---------- a rolagem ----------
const DESENHOS = {historia, abre1, abre2, abre3, fim};
const cenas = $$(".cena").map(el => {
  const passos = $$(".passo", el), pesos = passos.map(p => +p.dataset.peso), total = pesos.reduce((a, b) => a + b);
  el.style.height = `${total * 88 + 100}svh`;
  passos.forEach(p => $$("h1,h2", p).forEach(h => {   // cada palavra sobe na sua vez
    const palavras = h.textContent.split(" "); h.setAttribute("aria-label", h.textContent);
    h.innerHTML = palavras.map((w, i) => `<span class="pal" aria-hidden="true"><span style="--i:${i}">${esc(w)}</span></span>`).join(" ");
  }));
  return {el, tela: $("canvas", el), passos, pesos, total, desenha: DESENHOS[el.id], p: null, ativo: -1};
});
let antes = 0, jogos = [];
function quadro(t) {
  const dt = Math.min(60, t - antes); antes = t;
  for (const s of cenas) {
    const r = s.el.getBoundingClientRect(), H = innerHeight;
    if (r.bottom < 0 || r.top > H) { s.p = null; continue; }
    const alvo = limita(-r.top / (r.height - s.tela.clientHeight));
    s.p = s.p === null || QUIETO ? alvo : s.p + (alvo - s.p) * (1 - Math.exp(-dt / 95));
    let resto = s.p * s.total, i = 0; while (i < s.pesos.length - 1 && resto >= s.pesos[i]) resto -= s.pesos[i++];
    const f = i + Math.min(.9999, resto / s.pesos[i]);
    if (i !== s.ativo) { s.passos.forEach((p, n) => p.classList.toggle("vivo", n === i)); s.ativo = i; }
    const [c, W, A] = prepara(s.tela); s.desenha(c, W, A, f, t);
  }
  jogos.forEach(j => j.quadro(t));
  if (!document.hidden && !QUIETO) requestAnimationFrame(quadro);
}
const redesenha = () => requestAnimationFrame(quadro);
document.addEventListener("visibilitychange", () => { if (!document.hidden) { antes = performance.now(); redesenha(); } });
if (QUIETO) { addEventListener("scroll", redesenha, {passive: true}); addEventListener("resize", redesenha); }

// ---------- as partidas ----------
const FEZ = {comer_azul: "Comeu a azul", comer_vermelha: "Comeu a vermelha", comer_verde: "Comeu a verde", beber: "Bebeu água", esperar: "Esperou", dormir_rio: "Dormiu no rio", dormir_abrigo: "Dormiu no abrigo"};
const PERIODO = {manha: "manhã", tarde: "tarde", noite: "noite"}, FASE = {manha: .45, tarde: 1.5, noite: 3};
const NA_PROVA = {periodo: "manha", molhado: true, chuva: false, frutas: ["azul"], antes: 50, acao: "esperar", variacao: 0, depois: 50, prova: true};
const encurta = (x, max) => x.length <= max ? x : x.slice(0, x.lastIndexOf(" ", max)).replace(/[,;:.]$/, "") + " […]";
const marca = x => esc(x).replace(/(NUNCA testada|não confirmado|testando agora)/gi, '<mark class="nega">$1</mark>').replace(/(?<![\d&#])(-31)/g, "<mark>$1</mark>");

// No celular, um mundo fica em cima do outro. A legenda acompanha.
const AO_LADO = matchMedia("(min-width:760px)");
const lugar = x => AO_LADO.matches ? x : x.replace(/À esquerda/g, "Em cima").replace(/À direita/g, "Embaixo").replace(/A da esquerda/g, "A de cima");

function montaJogo(nome) {
  const h = HISTORIAS[nome], el = $("#jogo-" + nome), fimDe = h.turnos.map(x => x.length);
  let todos = false, n = 0, inicio = null, visivel = false;
  el.innerHTML = `<header><h3>${h.pergunta}</h3></header><p class="conto" aria-live="polite"></p>
   <div class="mundos">${h.lados.map(l => `<div class="mundo"><canvas aria-hidden="true"></canvas><p class="nome"><b>${l.nome}</b>${l.quem}</p>
     <div class="balao"><b></b><q></q></div><div class="pe"><div class="energia"><span class="fez"></span><span class="quanto"></span><i><b></b></i></div>${h.caderno ? '<div class="caderno"><b>Memória da ação</b><span></span></div>' : ""}</div></div>`).join("")}</div>
   <div class="comandos"><button type="button" data-ir="-1">Voltar</button><div class="pontos" role="group" aria-label="Momentos da partida"></div><button type="button" class="vai" data-ir="1">Avançar</button></div>
   <div class="fim-jogo"><p>${h.resposta}</p><button type="button" class="troca-modo"></button></div>`;
  const caixas = $$(".mundo", el).map(m => ({tela: $("canvas", m), balao: $(".balao", m), fez: $(".fez", m), quanto: $(".quanto", m), barra: $(".energia i b", m), caderno: $(".caderno", m), s: {fase: .45, chuva: 0, molhado: 0}, e: null}));
  const quantos = () => todos ? Math.max(...fimDe) : h.passos.length;
  function estado(i) {   // o que mostrar deste lado, agora
    const p = todos ? {turno: n + 1, lados: []} : h.passos[n], T = p.prova ? NA_PROVA : h.turnos[i][p.turno - 1];
    if (!T) { const u = h.turnos[i].at(-1); return {T: {...u, antes: 0, frutas: [], acao: "", variacao: 0}, acabou: fimDe[i], morto: u.depois <= 0}; }
    const x = p.lados[i] || {}; return {T, fala: todos ? ["acao", encurta(T.fala, h.caderno ? 85 : 110)] : x.fala, memoria: todos ? T.trecho : x.memoria, morto: T.depois <= 0};
  }
  function mostra() {
    const p = todos ? null : h.passos[n], T = h.turnos.map(x => x[n]).find(Boolean);
    $(".conto", el).innerHTML = `<span>${p ? esc(lugar(p.conta)) : `Dia ${T.dia}, ${PERIODO[T.periodo]}. ${h.turnos.map((x, i) => x[n] ? `${h.lados[i].nome}: chão ${x[n].molhado ? "molhado" : "seco"}` : "").filter(Boolean).join(". ")}.`}</span>`;
    $(".pontos", el).innerHTML = Array.from({length: quantos()}, (_, i) => `<button type="button" data-n="${i}" class="${i < n ? "foi" : ""}" ${i === n ? 'aria-current="step"' : ""} aria-label="${!todos && h.passos[i].prova ? "Prova" : "Turno " + (todos ? i + 1 : h.passos[i].turno)}"></button>`).join("") + (todos ? `<span class="quantos">${n + 1} de ${quantos()}</span>` : "");
    $('[data-ir="-1"]', el).disabled = n === 0; $('[data-ir="1"]', el).disabled = n === quantos() - 1;
    el.classList.toggle("todos", todos); $(".troca-modo", el).textContent = todos ? "Voltar aos momentos principais" : "Ver os 21 turnos desta partida";
    inicio = null;
    caixas.forEach((b, i) => {
      const e = b.e = estado(i); b.balao.classList.remove("on");
      if (e.fala) { b.balao.style.setProperty("--c", `var(--${e.fala[0]})`); b.balao.firstChild.textContent = NOMES[e.fala[0]]; b.balao.lastChild.textContent = e.fala[1]; void b.balao.offsetWidth; b.balao.classList.add("on"); }
      if (b.caderno) { const novo = e.memoria ? marca(e.memoria) : `<em>${e.T.prova ? "só ela ainda lembra" : e.acabou ? "a vida acabou" : "nada sobre a azul no chão molhado"}</em>`, onde = b.caderno.lastChild;
        if (b.texto !== novo) { onde.innerHTML = novo; b.caderno.classList.remove("muda"); void b.caderno.offsetWidth; b.caderno.classList.add("muda"); b.texto = novo; } }
      const onde = todos || e.T.prova ? "" : `Turno ${e.acabou || h.passos[n].turno}: `;
      b.fez.textContent = e.acabou ? `${e.morto ? "Morreu" : "Terminou"} no turno ${e.acabou}` : e.T.prova ? "Escolheu esperar" : `${onde}${(FEZ[e.T.acao] || "").toLowerCase()} `;
      if (!onde) b.fez.textContent = b.fez.textContent.replace(/^./, x => x.toUpperCase());
      if (!e.acabou && !e.T.prova) b.fez.insertAdjacentHTML("beforeend", `<b class="${e.T.variacao > 0 ? "mais" : e.T.variacao <= -20 ? "menos" : ""}">${sinal(e.T.variacao)}</b>${e.morto ? " Morreu" : ""}`);
    });
    if (QUIETO) redesenha();
  }
  function desenhaLado(b, ms, dt, t) {
    const e = b.e, T = e.T, [c, W, H] = prepara(b.tela), s = b.s, puxa = QUIETO ? 1 : 1 - Math.exp(-dt / 180), noite = T.periodo === "noite" ? 1 : 0;
    s.fase += (FASE[T.periodo] - s.fase) * puxa; s.chuva += ((T.chuva ? 1 : 0) - s.chuva) * puxa; s.molhado += ((T.molhado ? 1 : 0) - s.molhado) * puxa; s.noite = (s.noite || 0) + (noite - (s.noite || 0)) * puxa;
    const baixo = b.caderno ? (H < 380 ? .53 : .56) : .66, gy = H * baixo, u = Math.min(gy / 7.2, W * .06), casa = W * LUGAR.casa + u * .4, pe = gy + u * .45;
    ceu(c, W, H, {fase: s.fase, chuva: s.chuva, hz: baixo, astro: 1.1, nuvemY: .8}, t);
    onda(c, W, gy + 20, gy - H * .035, 2, 40, .0009, t, daFase(MARES, s.fase, 0)); chaoDaIlha(c, W, H, {gy, molhado: s.molhado, chuva: s.chuva, noite: s.noite}, t);
    if (T.periodo === "noite") tenda(c, W * LUGAR.abrigo, gy + u * .3, u * 3.2);
    const comeu = T.acao.startsWith("comer_") ? T.acao.slice(6) : "", leva = parte(ms, 1100, 1550), engole = parte(ms, 1500, 1700), bate = parte(ms, 1620, 2050), dano = T.variacao <= -20, cai = e.morto ? (e.acabou ? 1 : parte(ms, 1900, 2700)) : 0;
    ["verde", "vermelha", "azul"].forEach((q, i) => {
      if (!T.frutas.includes(q)) return; const tam = u * .85 * passa(parte(ms, 100 + i * 90, 480 + i * 90)), x = W * LUGAR[q], y = gy + u * (H < 380 ? -.05 : .2);
      if (q !== comeu) return fruta(c, q, x, y, tam);
      const a = macio(leva), alvo = pe + lugarDaPeca(1, u); fruta(c, q, mistura(x, casa - u * .9, a), mistura(y, alvo, a) - Math.sin(a * Math.PI) * u * 2.6, tam * (1 - engole) * (1 + a * .25), {r: a * 6});
    });
    const vai = {beber: LUGAR.rio, dormir_rio: LUGAR.rio, dormir_abrigo: LUGAR.abrigo}[T.acao], p = vai ? pula(casa, W * vai - u, parte(ms, 1000, 1600), 2, u) : {x: casa, pulo: 0, amassa: 0, inclina: 0};
    const fala = e.fala && ms > 300 ? PECAS.indexOf(e.fala[0]) : -1, pecas = PECAS.map((nome, i) => {
      const l = i % 2 ? 1 : -1, q = saiForte(cai), o = {x: l * q * u * (1.1 + i * .4), y: q * -lugarDaPeca(i, u) * .82 - Math.sin(cai * Math.PI) * u * 1.4 * (1 - i * .12) * (e.acabou ? 0 : 1), r: l * q * (1 + i * .35)};
      if (i === fala && !cai) { o.e = 1.09 + (QUIETO ? 0 : Math.sin(t / 150) * .025 * (ms < 2600 ? 1 : 0)); o.x -= u * .22; } if (T.prova && i < 4) o.cor = "#dfe6e6"; return o; });
    const come = Math.sin(parte(ms, 1640, 1900) * Math.PI) * (comeu ? 1 : 0), sofre = dano ? Math.sin(bate * 34) * (1 - bate) * u * .35 : 0, feliz = T.variacao > 0 ? Math.abs(Math.sin(parte(ms, 1750, 2500) * TAU)) * u * .9 : 0;
    teseu(c, {x: p.x + sofre, y: pe - p.pulo - feliz, pulo: p.pulo + feliz, u, pecas, nova: b.novo, anota: e.memoria || T.prova ? (e.T.prova ? 1 : parte(ms, 900, 1700)) : 0, inclina: -p.inclina, amassa: p.amassa + come * .1, cinza: cai * .85, clarao: dano ? Math.sin(bate * Math.PI) * .75 : 0, medo: dano && ms > 1600 || T.depois <= 26 ? 1 : 0, vivo: cai > .2 ? 0 : 1, dorme: T.periodo === "noite" && ms > 1700, olha: fala >= 0 ? [-.12, .02] : [-.1, .08], cara: T.prova ? 1 : 1}, t);
    if (comeu && bate > 0 && bate < 1) for (let i = 0; i < 12; i++) { const a = acaso(i) * TAU; c.globalAlpha = 1 - bate; bola(c, casa - u * .7 + Math.cos(a) * bate * u * 2.6, pe + lugarDaPeca(1, u) + Math.sin(a) * bate * u * 2 + bate * bate * u * 2, u * .13, {azul: "#3450e0", verde: "#6fae3d", vermelha: "#de4533"}[comeu]); c.globalAlpha = 1; }
    chuvarada(c, W, H, s.chuva, t, gy + 8);
    const g = parte(ms, 1640, 1860), grande = Math.min(W * .135, H * .18);
    if (T.acao && !e.acabou && !T.prova) letreiro(c, sinal(T.variacao), limita(p.x, grande, W - grande * .95), b.caderno ? pe - u * (3 + 3 * parte(ms, 1640, 2900)) : Math.max(grande * .62, pe - u * 6.6), dano || T.variacao > 0 ? grande : grande * .66, dano ? "#d93f2e" : T.variacao > 0 ? "#22702a" : "#14283c", g * (1 - (b.caderno || T.variacao > -20 && T.variacao < 0 ? trecho(ms, 2500, 2900) : 0)), .4 + .6 * passa(g), "#fffdf8");
    const E = Math.round(mistura(T.antes, T.depois, e.acabou ? 1 : trecho(ms, 1640, 2150))); b.barra.style.transform = `scaleX(${E / 100})`; b.barra.classList.toggle("baixa", E <= 31); b.quanto.textContent = `energia ${E}`; b.fez.style.opacity = ms > 1600 || e.acabou ? 1 : 0;
  }
  let ult = 0;
  el.addEventListener("click", ev => {
    const b = ev.target.closest("button"); if (!b) return;
    if (b.classList.contains("troca-modo")) { const atual = h.passos[n]?.turno || 1; todos = !todos; n = todos ? (atual - 1) : 0; $(".mundos", el).scrollIntoView({block: "center", behavior: QUIETO ? "auto" : "smooth"}); }
    else if (b.dataset.n) n = +b.dataset.n; else n = limita(n + +b.dataset.ir, 0, quantos() - 1);
    mostra();
  });
  el.addEventListener("keydown", ev => { const d = {ArrowRight: 1, ArrowLeft: -1}[ev.key]; if (d) { ev.preventDefault(); n = limita(n + d, 0, quantos() - 1); mostra(); } });
  caixas.forEach((b, i) => { b.novo = h.novo === i; });
  new IntersectionObserver(es => { visivel = es[0].isIntersecting; if (QUIETO) redesenha(); }, {threshold: .25}).observe($(".mundos", el));
  mostra(); AO_LADO.addEventListener("change", mostra);
  return {quadro(t) {
    const r = $(".mundos", el).getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return;
    if (visivel && inicio === null) inicio = t; const ms = QUIETO ? 1e6 : inicio === null ? 0 : t - inicio, dt = Math.min(60, t - ult); ult = t;
    caixas.forEach(b => desenhaLado(b, ms, dt, t));
  }};
}
jogos = Object.keys(HISTORIAS).map(montaJogo);

// ---------- números ----------
for (const b of $$("[data-b]")) { const [s, n] = b.dataset.b.split("/"); b.setAttribute("aria-hidden", "true"); b.innerHTML = Array.from({length: +n}, (_, i) => `<i class="${i < +s ? "s" : ""}" style="--i:${i}"></i>`).join(""); }
const olho = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("viu"); olho.unobserve(e.target); } }), {threshold: .15});
$$(".sobe").forEach(e => olho.observe(e));

// ---------- o pop-up das limitações ----------
const limites = $("#limites");
$("#abre-limites").addEventListener("click", () => { limites.showModal(); $(".corpo-limites").scrollTop = 0; $("#t-limites").focus(); });
limites.addEventListener("click", ev => { if (ev.target === limites || ev.target.closest(".fecha")) limites.close(); });   // no X ou fora da caixa
document.fonts.load("20px Titulo").finally(redesenha);
