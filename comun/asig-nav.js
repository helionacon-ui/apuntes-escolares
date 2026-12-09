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

  /* dibujos de fondo de la materia (muy transparentes) */
  function fondo() {
    if (document.getElementById('ae-fondo')) return;
    var gl = (M.fondo || ['∑', 'π', '∫', '√', '△', '∞']).slice(0, 6), pos = [[40, 60], [200, 40], [120, 160], [280, 200], [50, 280], [210, 300]];
    var svg = '<svg xmlns="http://www.w3.org/2000/svg" width="340" height="340" viewBox="0 0 340 340"><g fill="' + (M.color || '#1f4fd1') + '" font-family="Verdana,sans-serif" font-size="46" font-weight="700">' +
      gl.map(function (g, i) { var p = pos[i]; return '<text x="' + p[0] + '" y="' + p[1] + '" transform="rotate(' + ((i * 37) % 40 - 20) + ' ' + p[0] + ' ' + p[1] + ')">' + esc(g) + '</text>'; }).join('') + '</g></svg>';
    var d = el('div'); d.id = 'ae-fondo'; d.setAttribute('aria-hidden', 'true');
    d.style.backgroundImage = 'url("data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg) + '")';
    document.body.appendChild(d);
  }

  /* ---------- buscador: temas de la guía (o del portal) y resaltado en la página ---------- */
  var idx = null, qbox = null;
  function cargaIndice() {
    if (idx) return idx;
    var url = G.nombre ? G.url + 'indice-busqueda.json' : R + 'busqueda.json';
    idx = fetch(url).then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; });
    return idx;
  }
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function abrirBusca() {
    if (qbox) { qbox.hidden = false; qbox.querySelector('input').focus(); return; }
    qbox = el('div', 'ae-q'); qbox.setAttribute('role', 'dialog'); qbox.setAttribute('aria-label', 'Buscar');
    qbox.innerHTML = '<div class="box"><div class="row"><input type="search" placeholder="' + (G.nombre ? 'Busca en ' + esc(G.nombre) + '…' : 'Busca un tema de cualquier curso…') + '" aria-label="Texto a buscar"><button type="button" class="x" aria-label="Cerrar">×</button></div><ul></ul><p class="hint">Escribe al menos 2 letras. «Esc» cierra. Al abrir un resultado, las coincidencias quedan resaltadas.</p></div>';
    document.body.appendChild(qbox);
    var inp = qbox.querySelector('input'), ul = qbox.querySelector('ul');
    function cerrar() { qbox.hidden = true; }
    qbox.addEventListener('click', function (e) { if (e.target === qbox) cerrar(); });
    qbox.querySelector('.x').addEventListener('click', cerrar);
    inp.addEventListener('keydown', function (e) { if (e.key === 'Escape') cerrar(); if (e.key === 'Enter') { var a = ul.querySelector('a'); if (a) location.href = a.href; } });
    inp.addEventListener('input', function () {
      var q = norm(inp.value.trim()); if (q.length < 2) { ul.innerHTML = ''; return; }
      cargaIndice().then(function (L) {
        var ws = q.split(/\s+/), res = [];
        L.forEach(function (e) { var h = norm(e.t + ' ' + (e.k || '') + ' ' + (e.x || '')); if (ws.every(function (w) { return h.indexOf(w) >= 0; })) res.push(e); });
        res.sort(function (a, b) { return (norm(b.t).indexOf(ws[0]) >= 0) - (norm(a.t).indexOf(ws[0]) >= 0); });
        ul.innerHTML = res.slice(0, 30).map(function (e) {
          var base = G.nombre ? G.url : R, href = base + e.f, sep = href.indexOf('#') >= 0 ? href.replace('#', '?q=' + encodeURIComponent(inp.value.trim()) + '#') : href + '?q=' + encodeURIComponent(inp.value.trim());
          return '<li><a href="' + sep + '">' + esc(e.t) + '<small>' + esc(e.s || '') + '</small></a></li>';
        }).join('') || '<li><a>Sin resultados. Prueba con otra palabra.</a></li>';
      });
    });
    inp.focus();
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
