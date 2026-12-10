/* Barra superior común de Apuntes Escolares (todas las guías y el portal).
   Inicio · Cursos · Materia · Temas · Progreso · PDF, más el buscador 🔍 («/»).
   Lee la configuración de window.AE (datos-guia.js de cada guía). Pinta también los
   dibujos de fondo de la materia, muy transparentes. */
(function () {
  'use strict';
  if (window.__aeNav) return; window.__aeNav = 1;
  var AE = window.AE || {}, R = AE.raiz || '', M = AE.materia || {}, G = AE.guia || {}, T = AE.temas || [];
  var D = document.documentElement;
  if (M.color) D.style.setProperty('--mc', M.color);
  if (AE.nivel) D.setAttribute('data-nivel', AE.nivel);
  window.APUNTES_RAIZ = R;

  /* logo: runa Jera (ᛃ) dibujada en un chip 3D dentro de un cuadrado redondeado */
  var LOGO = '<svg viewBox="0 0 64 64" aria-hidden="true" width="40" height="40"><defs>' +
    '<linearGradient id="aeg1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b6cf0"/><stop offset="1" stop-color="#1a3fae"/></linearGradient>' +
    '<linearGradient id="aeg2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d6e0ff"/></linearGradient></defs>' +
    '<rect x="2" y="2" width="60" height="60" rx="15" fill="url(#aeg1)"/>' +
    '<rect x="14" y="16" width="36" height="36" rx="9" fill="#0d2a7a" opacity=".55"/>' +
    '<rect x="14" y="12" width="36" height="36" rx="9" fill="url(#aeg2)"/>' +
    '<path d="M31 18 L22 27 L31 36 M33 24 L42 33 L33 42" fill="none" stroke="#1f4fd1" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  window.AE_LOGO = LOGO;

  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html !== undefined) e.innerHTML = html; return e; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function css() {
    var st = el('style'); st.id = 'ae-bar-css';
    st.textContent =
      '.ae-bar{position:sticky;top:0;z-index:60;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}' +
      '.ae-bar .in{max-width:1180px;margin:0 auto;display:flex;align-items:center;gap:6px;padding:8px 12px;min-height:60px}' +
      '.ae-brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--fg);margin-right:auto;min-width:0}' +
      '.ae-brand b{font:800 18px/1.1 var(--display);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ae-brand b span{color:var(--accent)}' +
      '.ae-brand small{display:block;font:600 12px/1.2 var(--body);color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
      '.ae-l{font:600 15px/1 var(--body);color:var(--fg);text-decoration:none;padding:10px 11px;border-radius:999px;border:0;background:none;cursor:pointer;white-space:nowrap}' +
      '.ae-l:hover,.ae-l[aria-expanded="true"]{background:color-mix(in srgb,var(--accent) 12%,transparent)}' +
      '.ae-ico{font-size:19px;padding:9px 11px}' +
      '.ae-dd{position:absolute;right:12px;top:58px;width:min(420px,calc(100vw - 24px));max-height:70vh;overflow:auto;background:var(--surface);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);padding:8px;z-index:70}' +
      '.ae-dd a{display:block;padding:9px 12px;border-radius:10px;color:var(--fg);text-decoration:none;line-height:1.4;font-size:16px}' +
      '.ae-dd a:hover{background:color-mix(in srgb,var(--accent) 10%,transparent)}.ae-dd a .n{display:inline-block;min-width:2.4em;font:700 13px var(--mono);color:var(--accent)}' +
      '.ae-dd .ok{float:right;color:var(--ok);font-weight:800}' +
      '.ae-q{position:fixed;inset:0;z-index:90;background:rgba(5,10,15,.45);display:flex;justify-content:center;align-items:flex-start;padding:70px 12px 12px}' +
      '.ae-q .box{width:min(680px,100%);background:var(--surface);border-radius:18px;box-shadow:var(--shadow);padding:12px;border:1px solid var(--line);max-height:80vh;display:flex;flex-direction:column}' +
      '.ae-q .row{display:flex;gap:8px;align-items:center}' +
      '.ae-q input{flex:1;font:inherit;font-size:19px;padding:12px 14px;border-radius:12px;border:2px solid var(--accent);background:var(--bg);color:var(--fg)}' +
      '.ae-q .x{font-size:22px;border:0;background:none;color:var(--muted);cursor:pointer;padding:8px 12px}' +
      '.ae-q ul{list-style:none;margin:10px 0 0;padding:0;overflow:auto}.ae-q li{max-width:none}.ae-q li a{display:block;padding:10px 12px;border-radius:10px;color:var(--fg);text-decoration:none;line-height:1.45}' +
      '.ae-q li a:hover,.ae-q li a.on{background:color-mix(in srgb,var(--accent) 12%,transparent)}.ae-q li small{display:block;color:var(--muted);font-size:14px}' +
      '.ae-q .hint{font-size:14px;color:var(--muted);margin:8px 4px 0}' +
      '.ae-q .chips{display:flex;flex-wrap:wrap;gap:6px;margin:10px 2px 0}.ae-q .chips button{font:600 14px/1 var(--body);padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:var(--bg);color:var(--fg);cursor:pointer}.ae-q .chips button.on{background:var(--accent);border-color:var(--accent);color:var(--on-accent,#fff)}.ae-q .chips .sep{width:10px}' +
      '.ae-q .cuenta{font-size:13px;color:var(--muted);margin:8px 4px 0}.ae-q .cuenta:empty{display:none}.ae-q li a{display:flex;gap:10px;align-items:flex-start}.ae-q li .ic{flex:none;width:1.4em;text-align:center}.ae-q mark{background:color-mix(in srgb,var(--warn,#f5b700) 35%,transparent);color:inherit;border-radius:3px;padding:0 1px}' +
      '@media (max-width:760px){.ae-bar .opt{display:none}.ae-brand small{display:none}}' +
      '@media print{.ae-bar,.ae-q,#ae-fondo{display:none!important}}';
    document.head.appendChild(st);
  }

  /* progreso guardado solo en este navegador */
  function prog() { try { return JSON.parse(localStorage.getItem('ae-progreso') || '{}'); } catch (e) { return {}; } }
  window.AE_prog = prog;
  function hechoTema(f) { var p = prog()[G.clave || ''] || {}; return !!p[f]; }

  function bar() {
    var guia = !!G.nombre, b = el('header', 'ae-bar'), inn = el('div', 'in');
    var brand = el('a', 'ae-brand'); brand.href = R + 'index.html'; brand.setAttribute('aria-label', 'Apuntes Escolares, ir al inicio');
    brand.innerHTML = LOGO + '<span style="min-width:0"><b>Apuntes <span>Escolares</span></b>' + (guia ? '<small>' + esc(G.nombre) + ' · ' + esc(G.curso || '') + '</small>' : '') + '</span>';
    inn.appendChild(brand);
    function link(txt, href, cls) { var a = el('a', 'ae-l ' + (cls || ''), txt); a.href = href; inn.appendChild(a); return a; }
    link('Inicio', R + 'index.html', 'opt');
    link('Cursos', R + 'index.html#cursos', 'opt');
    if (guia) {
      link((M.icono ? M.icono + ' ' : '') + 'Materia', G.url + 'index.html', 'opt');
      var bt = el('button', 'ae-l', 'Temas ▾'); bt.type = 'button'; bt.setAttribute('aria-expanded', 'false'); inn.appendChild(bt);
      var dd = el('div', 'ae-dd'); dd.hidden = true;
      dd.innerHTML = T.map(function (t) { return '<a href="' + G.url + t.f + '"><span class="n">T' + t.n + '</span>' + esc(t.t) + (hechoTema(t.f) ? '<span class="ok">✓</span>' : '') + '</a>'; }).join('') +
        (AE.extra || []).map(function (x) { return '<a href="' + G.url + x[1] + '">' + esc(x[0]) + '</a>'; }).join('');
      b.appendChild(dd);
      bt.addEventListener('click', function (e) { e.stopPropagation(); dd.hidden = !dd.hidden; bt.setAttribute('aria-expanded', String(!dd.hidden)); });
      document.addEventListener('click', function () { if (!dd.hidden) { dd.hidden = true; bt.setAttribute('aria-expanded', 'false'); } });
      link('Progreso', G.url + 'index.html#progreso', 'opt');
      var pdf = link('PDF', G.url + 'imprimir.html', 'opt'); pdf.title = 'Versión imprimible de toda la guía';
    }
    var lupa = el('button', 'ae-l ae-ico', '🔍'); lupa.type = 'button'; lupa.title = 'Buscar (tecla /)'; lupa.setAttribute('aria-label', 'Buscar'); inn.appendChild(lupa);
    lupa.addEventListener('click', abrirBusca);
    b.appendChild(inn);
    document.body.insertBefore(b, document.body.firstChild);
  }

  /* ---------- dibujos de la materia: fondo de toda la página y dibujo grande de la cabecera ----------
     Cada materia tiene un dibujo de línea (220 × 220) que se repite muy transparente por el fondo,
     teñido con el color de la materia (--mc). Se usa como máscara: el color lo pone el CSS. */
  var DIB = (function () {
    function tx(x, y, s, t, r) { return '<text x="' + x + '" y="' + y + '" font-size="' + s + '" font-family="Georgia,serif" fill="#000" stroke="none"' + (r ? ' transform="rotate(' + r + ' ' + x + ' ' + y + ')"' : '') + '>' + t + '</text>'; }
    function mo(x, y, s, t, r) { return tx(x, y, s, t, r).replace('Georgia,serif', 'monospace'); }
    function p(d) { return '<path d="' + d + '"/>'; }
    function c(x, y, r, f) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '"' + (f ? ' fill="#000"' : '') + '/>'; }
    function r(x, y, w, h, k) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (k || 0) + '"/>'; }
    function f2(v) { return v.toFixed(1); }
    function hex(cx, cy, R) { var a = []; for (var i = 0; i < 6; i++) a.push(f2(cx + R * Math.cos(Math.PI / 3 * i + Math.PI / 6)) + ',' + f2(cy + R * Math.sin(Math.PI / 3 * i + Math.PI / 6))); return '<polygon points="' + a.join(' ') + '"/>'; }
    function gear(cx, cy, R, n, d) { var a = []; for (var i = 0; i < n; i++) { var b = 2 * Math.PI * i / n, w = Math.PI / n; [[-.5, R], [-.28, R + d], [.28, R + d], [.5, R]].forEach(function (q) { a.push(f2(cx + q[1] * Math.cos(b + q[0] * w)) + ',' + f2(cy + q[1] * Math.sin(b + q[0] * w))); }); } return '<polygon points="' + a.join(' ') + '"/>' + c(cx, cy, R * .35); }
    function arrow(x1, y1, x2, y2) { var a = Math.atan2(y2 - y1, x2 - x1), L = 9; return p('M' + x1 + ' ' + y1 + 'L' + x2 + ' ' + y2 + 'M' + x2 + ' ' + y2 + 'L' + f2(x2 - L * Math.cos(a - .5)) + ' ' + f2(y2 - L * Math.sin(a - .5)) + 'M' + x2 + ' ' + y2 + 'L' + f2(x2 - L * Math.cos(a + .5)) + ' ' + f2(y2 - L * Math.sin(a + .5))); }
    function sine(x0, y0, A, L, ph, n) { var d = ''; for (var i = 0; i <= n; i++) { var x = x0 + L * i / n, y = y0 - A * Math.sin(2 * Math.PI * i / n + ph); d += (i ? 'L' : 'M') + f2(x) + ' ' + f2(y); } return p(d); }
    function star(cx, cy, R) { var a = []; for (var i = 0; i < 10; i++) { var q = i % 2 ? R * .45 : R, b = -Math.PI / 2 + Math.PI * i / 5; a.push(f2(cx + q * Math.cos(b)) + ',' + f2(cy + q * Math.sin(b))); } return '<polygon points="' + a.join(' ') + '"/>'; }
    function nota(x, y) { return c(x, y, 7, 1) + p('M' + (x + 7) + ' ' + y + 'V' + (y - 38)); }
    function libro(x, y, w, h) { return p('M' + x + ' ' + (y + 6) + 'q' + (w / 4) + ' -10 ' + (w / 2) + ' 0v' + h + 'q-' + (w / 4) + ' -10 -' + (w / 2) + ' 0zM' + (x + w / 2) + ' ' + (y + 6) + 'q' + (w / 4) + ' -10 ' + (w / 2) + ' 0v' + h + 'q-' + (w / 4) + ' -10 -' + (w / 2) + ' 0'); }
    function bocadillo(x, y, w, h) { return r(x, y, w, h, 12) + p('M' + (x + 18) + ' ' + (y + h) + 'l-8 16 22-16'); }
    function columna(x, y, h) { return p('M' + (x - 6) + ' ' + y + 'h52M' + (x - 2) + ' ' + (y + 8) + 'h44M' + x + ' ' + (y + 8) + 'v' + h + 'M' + (x + 40) + ' ' + (y + 8) + 'v' + h + 'M' + (x + 13) + ' ' + (y + 8) + 'v' + h + 'M' + (x + 27) + ' ' + (y + 8) + 'v' + h + 'M' + (x - 6) + ' ' + (y + h + 8) + 'h52') + p('M' + (x - 2) + ' ' + y + 'q-8 -10 2 -12M' + (x + 42) + ' ' + y + 'q8 -10 -2 -12'); }
    function arco(x, y, w, h) { return p('M' + x + ' ' + (y + h) + 'V' + (y + w / 2) + 'a' + (w / 2) + ' ' + (w / 2) + ' 0 0 1 ' + w + ' 0V' + (y + h)); }
    function hoja(x, y, s) { return p('M' + x + ' ' + y + 'c' + (s * .2) + ' -' + (s * .9) + ' ' + (s * .9) + ' -' + s + ' ' + s + ' -' + s + 'c0 ' + (s * .7) + ' -' + (s * .4) + ' ' + s + ' -' + s + ' ' + s + 'zM' + x + ' ' + y + 'l' + (s * .7) + ' -' + (s * .7)); }
    function atomo(cx, cy, R) { return '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + R + '" ry="' + (R * .38) + '"/><ellipse cx="' + cx + '" cy="' + cy + '" rx="' + R + '" ry="' + (R * .38) + '" transform="rotate(60 ' + cx + ' ' + cy + ')"/><ellipse cx="' + cx + '" cy="' + cy + '" rx="' + R + '" ry="' + (R * .38) + '" transform="rotate(-60 ' + cx + ' ' + cy + ')"/>' + c(cx, cy, 5, 1); }
    function matraz(x, y) { return p('M' + x + ' ' + y + 'h20M' + (x + 4) + ' ' + y + 'v26l-22 38q-3 8 6 8h44q9 0 6-8l-22-38v-26M' + (x - 12) + ' ' + (y + 54) + 'h44'); }
    function brujula(cx, cy, R) { return c(cx, cy, R) + p('M' + cx + ' ' + (cy - R + 6) + 'l7 ' + (R - 6) + '-7 ' + (R - 6) + '-7 -' + (R - 6) + 'z') + p('M' + (cx - R + 6) + ' ' + cy + 'h' + (2 * R - 12)) + tx(cx - 6, cy - R - 6, 16, 'N'); }
    function balon(cx, cy, R) { return c(cx, cy, R) + p('M' + (cx - R) + ' ' + cy + 'q' + R + ' -' + (R * .7) + ' ' + (2 * R) + ' 0M' + (cx - R) + ' ' + cy + 'q' + R + ' ' + (R * .7) + ' ' + (2 * R) + ' 0M' + cx + ' ' + (cy - R) + 'v' + (2 * R)); }
    function crono(cx, cy, R) { return c(cx, cy, R) + p('M' + cx + ' ' + cy + 'V' + (cy - R * .6) + 'M' + cx + ' ' + cy + 'l' + (R * .45) + ' ' + (R * .3) + 'M' + (cx - 6) + ' ' + (cy - R - 8) + 'h12M' + cx + ' ' + (cy - R - 8) + 'v8'); }
    function corazon(x, y, s) { return p('M' + x + ' ' + (y + s * .9) + 'C' + (x - s * 1.2) + ' ' + (y + s * .1) + ' ' + (x - s * .5) + ' ' + (y - s * .7) + ' ' + x + ' ' + (y - s * .1) + 'C' + (x + s * .5) + ' ' + (y - s * .7) + ' ' + (x + s * 1.2) + ' ' + (y + s * .1) + ' ' + x + ' ' + (y + s * .9) + 'z'); }
    function paleta(x, y) { return p('M' + x + ' ' + y + 'c40 -30 100 -20 110 20c6 26 -20 26 -30 20c-12 -6 -22 4 -14 16c8 14 -10 26 -34 20c-40 -8 -60 -50 -32 -76z') + c(x + 22, y + 8, 6) + c(x + 48, y - 2, 6) + c(x + 76, y + 6, 6) + c(x + 26, y + 34, 6); }
    var M = {
      'matematicas': function () { return tx(14, 58, 52, '+') + tx(120, 54, 44, '×') + tx(64, 106, 40, '÷') + tx(150, 120, 44, '=') + p('M20 200l60-70v70z') + p('M110 190h100M110 182v16M135 186v8M160 182v16M185 186v8M210 182v16') + tx(26, 150, 22, '¾'); },
      'matematicas-ccss': function () { return p('M10 160C60 160 70 50 110 50s50 110 100 110') + p('M10 160h200') + r(26, 130, 16, 30) + r(50, 100, 16, 60) + r(154, 112, 16, 48) + r(178, 136, 16, 24) + c(110, 50, 5, 1) + tx(24, 40, 30, '%') + tx(150, 40, 22, 'x̄') + tx(80, 204, 20, 'p · q'); },
      'lengua': function () { return libro(14, 24, 110, 60) + tx(140, 64, 44, 'Aa') + bocadillo(16, 120, 90, 46) + tx(32, 152, 24, '¡ñ!') + p('M150 200l40-70 14 8-40 70-18 6z') + p('M186 136l14 8'); },
      'literatura-universal': function () { return libro(14, 30, 120, 66) + p('M160 20c40 20 40 80 -6 120l-6 6M154 140l14 -40') + tx(18, 166, 48, '« »') + tx(130, 200, 22, 'verso'); },
      'ingles': function () { return bocadillo(14, 16, 100, 52) + tx(32, 52, 28, 'Hi!') + bocadillo(110, 96, 96, 52) + tx(126, 132, 26, 'ABC') + tx(20, 150, 40, '?') + tx(30, 206, 22, 'the cat'); },
      'frances': function () { return bocadillo(14, 16, 116, 52) + tx(28, 52, 26, 'Salut') + tx(150, 60, 40, 'ç') + tx(24, 130, 34, 'é è ê') + bocadillo(110, 150, 90, 42) + tx(130, 180, 22, 'oui'); },
      'latin': function () { return columna(20, 20, 120) + tx(100, 50, 30, 'SPQR') + tx(110, 110, 36, 'XIV') + p('M100 170q50 -30 100 0M110 180q40 -20 80 0') + tx(100, 214, 18, 'rosa, -ae'); },
      'griego': function () { return columna(20, 20, 120) + tx(104, 56, 36, 'αβγ') + tx(130, 120, 44, 'Ω') + p('M96 180h20v-20h20v20h20v-20h20v20h20') + p('M96 196h120'); },
      'fisica-quimica': function () { return atomo(60, 60, 44) + matraz(150, 20) + hex(60, 170, 26) + sine(110, 170, 14, 100, 0, 20) + tx(130, 120, 20, 'H₂O'); },
      'fisica': function () { return atomo(60, 60, 44) + p('M120 20l80 0M140 20v40M180 20v40') + c(140, 70, 10) + c(180, 74, 10) + arrow(20, 170, 90, 170) + tx(40, 160, 18, 'F') + sine(110, 170, 16, 100, 0, 20) + tx(20, 210, 20, 'E = mc²'); },
      'quimica': function () { return hex(60, 60, 32) + c(60, 60, 16) + hex(116, 92, 32) + p('M144 76l26 -16M170 60v-26') + tx(160, 30, 18, 'OH') + matraz(40, 120) + tx(120, 190, 22, 'pH 7'); },
      'biologia': function () { var d1 = '', d2 = '', o = ''; for (var i = 0; i <= 22; i++) { var y = 12 + i * 9, w = 22 * Math.sin(i * .45); d1 += (i ? 'L' : 'M') + f2(40 + w) + ' ' + y; d2 += (i ? 'L' : 'M') + f2(40 - w) + ' ' + y; if (i % 2) o += p('M' + f2(40 + w) + ' ' + y + 'L' + f2(40 - w) + ' ' + y); } return p(d1) + p(d2) + o + '<ellipse cx="146" cy="60" rx="54" ry="38"/>' + c(156, 60, 14) + c(124, 50, 4, 1) + c(132, 80, 4, 1) + hoja(110, 200, 70); },
      'conocimiento-medio': function () { var o = c(50, 46, 20); for (var i = 0; i < 8; i++) { var a = i * Math.PI / 4; o += p('M' + f2(50 + 28 * Math.cos(a)) + ' ' + f2(46 + 28 * Math.sin(a)) + 'L' + f2(50 + 38 * Math.cos(a)) + ' ' + f2(46 + 38 * Math.sin(a))); } return o + p('M100 120l40 -60 30 40 18 -22 28 42z') + p('M50 200v-50') + c(50, 136, 22) + p('M150 150c-12 20 -20 30 0 40s20 -20 0 -40z') + p('M10 210h200'); },
      'geografia-historia': function () { return brujula(56, 60, 38) + p('M120 20q30 20 60 6q20 14 30 40q-20 30 -50 26q-20 20 -40 -10q-14 -30 0 -62z') + arco(30, 140, 40, 70) + arco(80, 140, 40, 70) + p('M20 140h110M20 132h110') + p('M150 150h40l-14 24 14 24h-40l14 -24z'); },
      'geografia': function () { return c(60, 60, 44) + '<ellipse cx="60" cy="60" rx="18" ry="44"/>' + p('M16 60h88M24 36h72M24 84h72') + brujula(160, 60, 32) + p('M10 200l50 -60 30 30 30 -50 50 80z') + p('M150 160q20 10 50 0'); },
      'historia-espana': function () { return arco(20, 20, 40, 70) + arco(70, 20, 40, 70) + arco(120, 20, 40, 70) + p('M10 20h160M10 12h160') + p('M30 200V140h20v-12h12v12h16v-12h12v12h20v60z') + p('M150 200v-30q20 -30 40 0v30') + p('M160 140h50'); },
      'historia-mundo': function () { return c(56, 56, 40) + '<ellipse cx="56" cy="56" rx="16" ry="40"/>' + p('M16 56h80') + p('M130 20h60l-20 40 20 40h-60l20 -40z') + p('M20 200h180M40 200v-30h40v30M120 200v-50l30 -20 30 20v50') + tx(110, 130, 18, '1789'); },
      'historia-arte': function () { return arco(20, 20, 60, 100) + p('M14 20h72') + columna(110, 30, 90) + r(20, 150, 80, 56, 2) + r(30, 160, 60, 36) + paleta(120, 172).replace(/c40 -30/, 'c30 -24'); },
      'filosofia': function () { return bocadillo(20, 20, 100, 60) + tx(56, 64, 40, '?') + p('M146 96c-20 -16 -16 -56 14 -56s34 40 14 56zM150 104h20M152 112h16') + p('M30 160h160M110 160v-36M60 160l-20 40h40zM160 160l-20 40h40z') + tx(20, 120, 18, 'logos'); },
      'historia-filosofia': function () { return columna(20, 20, 100) + tx(100, 52, 30, 'ἀρχή') + bocadillo(100, 76, 100, 50) + tx(140, 112, 30, '?') + p('M30 180h160M110 180v-30M60 180l-16 28h32zM160 180l-16 28h32z'); },
      'dibujo-tecnico': function () { return p('M110 20l60 34v68l-60 34-60-34V54z M50 54l60 34 60-34 M110 88v68') + p('M20 196h120') + arrow(20, 196, 34, 196) + arrow(140, 196, 126, 196) + p('M20 186v20M140 186v20') + p('M180 130l-20 80M180 130l20 80M180 130v-14') + c(180, 112, 5); },
      'tecnologia': function () { return gear(60, 60, 30, 10, 10) + gear(118, 100, 20, 8, 8) + p('M150 20h50v40h-50zM160 60v14M190 60v14') + p('M20 170h40l8-14 12 28 12-28 12 28 8-14h40') + c(20, 170, 4, 1) + c(164, 170, 4, 1) + mo(40, 210, 20, '0101'); },
      'tecnologia-ingenieria': function () { var o = r(110, 110, 80, 80, 6); for (var i = 0; i < 4; i++) { var q = 126 + i * 16; o += p('M' + q + ' 110v-14M' + q + ' 190v14M110 ' + q + 'h-14M190 ' + q + 'h14'); } return gear(56, 56, 32, 11, 10) + o + mo(124, 156, 18, 'CPU') + p('M20 170h50l8-12 10 24 10-24 8 12h20'); },
      'economia': function () { return p('M14 200V20M14 200h196') + r(34, 150, 26, 50) + r(74, 120, 26, 80) + r(114, 90, 26, 110) + arrow(30, 130, 180, 40) + c(180, 160, 24) + tx(168, 170, 28, '€'); },
      'empresa': function () { return r(20, 90, 60, 110) + p('M34 110h10M54 110h10M34 130h10M54 130h10M34 150h10M54 150h10M44 200v-20') + p('M100 200V120l40 -30 40 30v80') + c(160, 44, 26) + tx(148, 54, 28, '€') + arrow(100, 70, 140, 30) + r(20, 20, 60, 40, 8); },
      'musica': function () { var o = ''; for (var i = 0; i < 5; i++) o += p('M10 ' + (40 + i * 12) + 'h200'); return o + nota(50, 76) + nota(90, 64) + nota(130, 82) + p('M137 44h40v-6M177 38v32') + c(170, 70, 7, 1) + nota(60, 180) + p('M67 142q20 6 14 26') + p('M140 200V140l50 -12v60') + c(133, 200, 8, 1) + c(183, 188, 8, 1); },
      'plastica': function () { return paleta(20, 50) + p('M150 20l40 70-10 6-40 -70zM180 96q6 20 -10 26') + r(20, 130, 90, 70, 2) + p('M30 190l24 -30 16 18 12 -12 22 24') + c(88, 148, 7) + c(160, 170, 26) + p('M134 170h52'); },
      'artistica': function () { return paleta(16, 50) + nota(160, 60) + nota(196, 48) + p('M167 22l36 -10') + r(20, 130, 90, 70, 2) + p('M30 190l24 -30 16 18 12 -12 22 24') + star(166, 170, 30); },
      'ed-fisica': function () { return balon(56, 56, 34) + crono(160, 66, 32) + p('M10 160q100 -40 200 0M10 186q100 -40 200 0') + p('M160 210l20 -50 20 50zM166 196h28M172 180h16'); },
      'valores': function () { return corazon(60, 50, 40) + c(130, 50, 12) + c(180, 50, 12) + p('M112 100q18 -30 36 0M162 100q18 -30 36 0') + p('M30 160h160M110 160v-30M60 160l-20 40h40zM160 160l-20 40h40z') + p('M100 130h20'); },
      '_portal': function () { return libro(14, 24, 96, 56) + tx(150, 64, 44, '∑') + atomo(60, 160, 34) + nota(140, 196) + nota(176, 186) + p('M147 158h36v-10'); }
    };
    return function (id) {
      var f = M[id] || M._portal;
      return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 220" width="220" height="220"><g fill="none" stroke="#000" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">' + f() + '</g></svg>';
    };
  })();
  window.AE_DIBUJO = DIB;

  function fondo() {
    if (document.getElementById('ae-fondo')) return;
    var url = 'url("data:image/svg+xml;charset=utf-8,' + encodeURIComponent(DIB(M.id || '_portal')) + '")';
    D.style.setProperty('--dib', url);
    var d = el('div'); d.id = 'ae-fondo'; d.setAttribute('aria-hidden', 'true');
    document.body.insertBefore(d, document.body.firstChild);
    /* dibujo grande en la cabecera de la portada y de cada tema */
    var sh = document.querySelector('main .sh');
    if (sh && !sh.querySelector('.ae-art')) { var a = el('div', 'ae-art'); a.setAttribute('aria-hidden', 'true'); sh.appendChild(a); }
  }

  /* ---------- motor de búsqueda común (portal y guías): sin tildes, tolera una falta, puntúa por relevancia ---------- */
  var BUSCA = (function () {
    function nrm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
    function lev(a, b, max) {
      if (Math.abs(a.length - b.length) > max) return max + 1;
      var prev = [], cur, i, j;
      for (j = 0; j <= b.length; j++) prev[j] = j;
      for (i = 1; i <= a.length; i++) {
        cur = [i]; var mn = i;
        for (j = 1; j <= b.length; j++) { cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); if (cur[j] < mn) mn = cur[j]; }
        if (mn > max) return max + 1; prev = cur;
      }
      return prev[b.length];
    }
    var VACIAS = { de: 1, la: 1, el: 1, los: 1, las: 1, y: 1, en: 1, del: 1, un: 1, una: 1, a: 1, al: 1, con: 1, por: 1, para: 1, que: 1, o: 1 };
    function prepara(L) {
      if (L._prep) return L;
      var voc = {};
      L.forEach(function (e) {
        e._t = nrm(e.t); e._s = nrm(e.s); e._k = nrm(e.k); e._x = nrm(e.x);
        var f = e.f || '';
        e._et = /^primaria\//.test(f) ? 'primaria' : /^eso\//.test(f) ? 'eso' : /^bachillerato\//.test(f) ? 'bachillerato' : '';
        e._ti = /^ejercicio:/.test(e._t) ? 'ejercicio' : /^ejemplo:/.test(e._t) ? 'ejemplo' : /^t\d+ /.test(e._t) ? 'tema' : /portada de la guia/.test(e._s) ? 'guia' : 'apartado';
        (e._t + ' ' + e._k).split(/[^a-z0-9ñ]+/).forEach(function (w) { if (w.length > 3) voc[w] = 1; });
      });
      L._voc = Object.keys(voc); L._prep = true; return L;
    }
    /* palabras parecidas del vocabulario (para «derivdas», «fotosintesis», «revolucion francesa»…) */
    function parecidas(L, w) {
      if (w.length < 5) return [];
      for (var k = 0; k < L.length; k++) { var e = L[k]; if (e._t.indexOf(w) >= 0 || e._k.indexOf(w) >= 0 || e._x.indexOf(w) >= 0) return []; }
      var max = w.length >= 8 ? 2 : 1, best = max + 1, out = [];
      for (var i = 0; i < L._voc.length; i++) { var v = L._voc[i], d = lev(w, v, max); if (d < best) { best = d; out = [v]; } else if (d === best && d <= max && out.length < 4) out.push(v); }
      return best <= max ? out : [];
    }
    function busca(L, q, op) {
      op = op || {}; prepara(L);
      var ws = nrm(q).split(/[^a-z0-9ñ+\-]+/).filter(function (w) { return w && !VACIAS[w]; });
      if (!ws.length) return { r: [], ws: [] };
      var alts = ws.map(function (w) { return [w].concat(parecidas(L, w)); }), fuzzy = [];
      var r = [];
      L.forEach(function (e) {
        if (op.etapa && e._et !== op.etapa) return;
        if (op.tipo && op.tipo !== (e._ti === 'apartado' ? 'tema' : e._ti) && !(op.tipo === 'tema' && e._ti === 'guia')) return;
        var sc = 0;
        for (var i = 0; i < alts.length; i++) {
          var best = 0;
          for (var j = 0; j < alts[i].length; j++) {
            var w = alts[i][j], f = j ? 0.6 : 1, s = 0, p = e._t.indexOf(w);
            if (p >= 0) s = 10 + (p === 0 || /[\s:(]/.test(e._t.charAt(p - 1)) ? 6 : 0);
            else if (e._s.indexOf(w) >= 0) s = 4;
            else if (e._k.indexOf(w) >= 0) s = 3;
            else if (e._x.indexOf(w) >= 0) s = 1.5;
            if (s * f > best) best = s * f;
          }
          if (!best) return; sc += best;
        }
        sc += { tema: 4, guia: 5, apartado: 1, ejemplo: 0, ejercicio: 0 }[e._ti] || 0;
        r.push({ e: e, sc: sc });
      });
      r.sort(function (a, b) { return b.sc - a.sc || a.e.t.length - b.e.t.length; });
      alts.forEach(function (a) { fuzzy = fuzzy.concat(a.slice(1)); });
      return { r: r.map(function (x) { return x.e; }), ws: ws, fuzzy: fuzzy };
    }
    function resalta(txt, ws) {
      var t = String(txt || ''), n = nrm(t), hits = [];
      ws.forEach(function (w) { var i = n.indexOf(w); while (w && i >= 0) { hits.push([i, i + w.length]); i = n.indexOf(w, i + w.length); } });
      hits.sort(function (a, b) { return a[0] - b[0]; });
      var out = '', pos = 0;
      hits.forEach(function (h) { if (h[0] < pos) return; out += esc(t.slice(pos, h[0])) + '<mark>' + esc(t.slice(h[0], h[1])) + '</mark>'; pos = h[1]; });
      return out + esc(t.slice(pos));
    }
    var ICO = { tema: '📘', guia: '📚', apartado: '📄', ejemplo: '✎', ejercicio: '🧩' };
    return { busca: busca, resalta: resalta, nrm: nrm, ico: function (e) { return ICO[e._ti] || '📄'; } };
  })();
  window.AE_BUSCA = BUSCA;

  /* ---------- buscador: temas de la guía (o del portal) y resaltado en la página ---------- */
  var idxG = null, idxP = null, qbox = null, ambito = G.nombre ? 'guia' : 'portal', tipoQ = '';
  function cargaIndice(a) {
    if (a === 'guia') return idxG || (idxG = fetch(G.url + 'indice-busqueda.json').then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; }));
    return idxP || (idxP = fetch(R + 'busqueda.json').then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; }));
  }
  function norm(s) { return BUSCA.nrm(s); }
  function abrirBusca() {
    if (qbox) { qbox.hidden = false; qbox.querySelector('input').focus(); return; }
    qbox = el('div', 'ae-q'); qbox.setAttribute('role', 'dialog'); qbox.setAttribute('aria-label', 'Buscar');
    qbox.innerHTML = '<div class="box"><div class="row"><input type="search" placeholder="Busca un tema, un concepto o un ejercicio…" aria-label="Texto a buscar"><button type="button" class="x" aria-label="Cerrar">×</button></div>' +
      '<div class="chips" role="group" aria-label="Dónde buscar">' + (G.nombre ? '<button type="button" data-a="guia">En ' + esc(G.nombre) + '</button><button type="button" data-a="portal">En todo el portal</button><span class="sep"></span>' : '') +
      '<button type="button" data-y="">Todo</button><button type="button" data-y="tema">Temas</button><button type="button" data-y="ejercicio">🧩 Ejercicios</button><button type="button" data-y="ejemplo">✎ Ejemplos</button></div>' +
      '<p class="cuenta" aria-live="polite"></p><ul></ul><p class="hint">Sin tildes y con alguna falta también encuentra. «Esc» cierra. Al abrir un resultado, las coincidencias quedan resaltadas.</p></div>';
    document.body.appendChild(qbox);
    var inp = qbox.querySelector('input'), ul = qbox.querySelector('ul'), cu = qbox.querySelector('.cuenta');
    function cerrar() { qbox.hidden = true; }
    function chips() { [].forEach.call(qbox.querySelectorAll('.chips button'), function (b) { var on = b.hasAttribute('data-a') ? b.getAttribute('data-a') === ambito : b.getAttribute('data-y') === tipoQ; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); }
    qbox.addEventListener('click', function (e) {
      if (e.target === qbox) cerrar();
      var b = e.target.closest('.chips button'); if (!b) return;
      if (b.hasAttribute('data-a')) ambito = b.getAttribute('data-a'); else tipoQ = b.getAttribute('data-y');
      chips(); pinta(); inp.focus();
    });
    qbox.querySelector('.x').addEventListener('click', cerrar);
    inp.addEventListener('keydown', function (e) { if (e.key === 'Escape') cerrar(); if (e.key === 'Enter') { var a = ul.querySelector('a[href]'); if (a) location.href = a.href; } });
    function pinta() {
      var t = inp.value.trim(); if (norm(t).length < 2) { ul.innerHTML = ''; cu.textContent = ''; return; }
      var a = ambito;
      cargaIndice(a).then(function (L) {
        if (inp.value.trim() !== t || a !== ambito) return;
        var R0 = BUSCA.busca(L, t, { tipo: tipoQ }), res = R0.r, base = a === 'guia' ? G.url : R;
        cu.textContent = res.length ? res.length + (res.length === 1 ? ' resultado' : ' resultados') + (R0.fuzzy.length ? ' (también con: ' + R0.fuzzy.slice(0, 3).join(', ') + ')' : '') : '';
        ul.innerHTML = res.slice(0, 40).map(function (e) {
          var href = base + e.f, sep = href.indexOf('#') >= 0 ? href.replace('#', '?q=' + encodeURIComponent(t) + '#') : href + '?q=' + encodeURIComponent(t);
          return '<li><a href="' + sep + '"><span class="ic" aria-hidden="true">' + BUSCA.ico(e) + '</span><span>' + BUSCA.resalta(e.t, R0.ws.concat(R0.fuzzy)) + '<small>' + esc(e.s || '') + '</small></span></a></li>';
        }).join('') || '<li><a>Sin resultados. Prueba con otra palabra' + (a === 'guia' ? ' o busca en todo el portal' : '') + '.</a></li>';
      });
    }
    inp.addEventListener('input', pinta);
    chips(); inp.focus();
  }
  window.AE_busca = abrirBusca;
  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && !/input|textarea|select/i.test((e.target.tagName || '')) && !e.target.isContentEditable) { e.preventDefault(); abrirBusca(); }
  });
  /* resaltado de ?q= en la página */
  function resalta() {
    var m = /[?&]q=([^&#]+)/.exec(location.search); if (!m) return;
    var q = decodeURIComponent(m[1].replace(/\+/g, ' ')).trim(); if (q.length < 2) return;
    var ws = norm(q).split(/\s+/).filter(function (w) { return w.length > 1; }), root = document.querySelector('main') || document.body, first = null;
    var tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: function (n) { return n.parentNode.closest('script,style,mjx-container,svg,.sim') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } }), nodes = [];
    while (tw.nextNode()) nodes.push(tw.currentNode);
    nodes.forEach(function (n) {
      var t = n.nodeValue, nt = norm(t), hits = [];
      ws.forEach(function (w) { var i = nt.indexOf(w); while (i >= 0) { hits.push([i, i + w.length]); i = nt.indexOf(w, i + w.length); } });
      if (!hits.length) return; hits.sort(function (a, b) { return a[0] - b[0]; });
      var frag = document.createDocumentFragment(), pos = 0;
      hits.forEach(function (h) { if (h[0] < pos) return; frag.appendChild(document.createTextNode(t.slice(pos, h[0]))); var mk = el('mark', 'ae-hl'); mk.textContent = t.slice(h[0], h[1]); frag.appendChild(mk); if (!first) first = mk; pos = h[1]; });
      frag.appendChild(document.createTextNode(t.slice(pos))); n.parentNode.replaceChild(frag, n);
    });
    if (first) { var d = first.closest('details'); while (d) { d.open = true; d = d.parentElement && d.parentElement.closest('details'); } if (!location.hash) setTimeout(function () { first.scrollIntoView({ block: 'center' }); }, 300); }
  }

  function arranca() { css(); bar(); fondo(); resalta(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arranca); else arranca();
})();
