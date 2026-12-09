/* Comportamiento común de las páginas de guía: autoevaluación, progreso, vídeos,
   plegables con ancla y «continuar donde lo dejé». Todo se guarda solo en el navegador. */
(function () {
  'use strict';
  var AE = window.AE || {}, G = AE.guia || {}, R = AE.raiz || '';
  var KP = 'ae-progreso', KU = 'ae-ultimo';
  function lee(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function guarda(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function pagina() { return location.pathname.split('/').pop() || 'index.html'; }

  /* ---------- autoevaluación: explica por qué fallan las otras opciones ---------- */
  function quiz() {
    [].forEach.call(document.querySelectorAll('.qz'), function (q) {
      q.addEventListener('click', function (e) {
        var b = e.target.closest('.qz-o'); if (!b || q.classList.contains('done')) return;
        q.classList.add('done');
        [].forEach.call(q.querySelectorAll('.qz-o'), function (o) { o.classList.add(o.hasAttribute('data-ok') ? 'ok' : (o === b ? 'ko' : 'x')); o.setAttribute('aria-disabled', 'true'); });
        var res = q.querySelector('.qz-res'); if (res) res.textContent = b.hasAttribute('data-ok') ? '✓ ¡Bien! Lee también por qué fallan las demás.' : '✗ No es esa. Mira la explicación de cada opción.';
        cuentaQuiz();
      });
    });
    var rb = document.querySelector('.quiz-reset');
    if (rb) rb.addEventListener('click', function () { [].forEach.call(document.querySelectorAll('.qz'), function (q) { q.classList.remove('done'); [].forEach.call(q.querySelectorAll('.qz-o'), function (o) { o.classList.remove('ok', 'ko', 'x'); o.removeAttribute('aria-disabled'); }); var r = q.querySelector('.qz-res'); if (r) r.textContent = ''; }); cuentaQuiz(); });
  }
  function cuentaQuiz() {
    var qs = document.querySelectorAll('.qz'), hechas = 0, bien = 0;
    [].forEach.call(qs, function (q) { if (q.classList.contains('done')) { hechas++; if (!q.querySelector('.qz-o.ko')) bien++; } });
    var out = document.querySelector('.quiz-total'); if (!out) return;
    out.textContent = hechas ? 'Llevas ' + bien + ' de ' + hechas + ' bien (de ' + qs.length + ' preguntas).' : '';
    if (hechas === qs.length && qs.length && G.clave) { var p = lee(KP, {}); p[G.clave] = p[G.clave] || {}; p[G.clave]['test:' + pagina()] = bien + '/' + qs.length; guarda(KP, p); }
  }

  /* ---------- progreso por tema ---------- */
  function progreso() {
    var b = document.querySelector('[data-hecho]'); if (!b || !G.clave) return;
    var f = pagina();
    function pinta() { var p = lee(KP, {}), on = !!((p[G.clave] || {})[f]); b.textContent = on ? '✓ Tema estudiado (pulsa para desmarcar)' : 'Marcar este tema como estudiado'; b.classList.toggle('pri', !on); }
    b.addEventListener('click', function () { var p = lee(KP, {}); p[G.clave] = p[G.clave] || {}; if (p[G.clave][f]) delete p[G.clave][f]; else p[G.clave][f] = Date.now(); guarda(KP, p); pinta(); });
    pinta();
  }
  /* tarjetas de la portada de la guía y barra de progreso */
  function portada() {
    var cs = document.querySelectorAll('.card[data-f]'); if (!cs.length || !G.clave) return;
    var p = lee(KP, {})[G.clave] || {}, n = 0;
    [].forEach.call(cs, function (c) { if (p[c.getAttribute('data-f')]) { n++; if (!c.querySelector('.ok')) { var s = document.createElement('span'); s.className = 'ok'; s.textContent = '✓'; c.appendChild(s); } } });
    var tot = document.querySelectorAll('.card[data-f][data-tema]').length || cs.length, bar = document.querySelector('.barra-p i'), tx = document.querySelector('.prog-tx');
    var nt = [].filter.call(cs, function (c) { return c.hasAttribute('data-tema') && p[c.getAttribute('data-f')]; }).length;
    if (bar) bar.style.width = Math.round(100 * nt / tot) + '%';
    if (tx) tx.textContent = nt ? 'Has estudiado ' + nt + ' de ' + tot + ' temas.' : 'Aún no has marcado ningún tema. Al final de cada tema tienes el botón «Marcar este tema como estudiado».';
    var bz = document.querySelector('.prog-borra'); if (bz) bz.addEventListener('click', function () { var q = lee(KP, {}); delete q[G.clave]; guarda(KP, q); location.reload(); });
  }

  /* ---------- «continuar donde lo dejé» ---------- */
  function ultimo() {
    if (!G.clave) return;
    var t = (document.querySelector('h1') || {}).textContent || document.title;
    var abs = location.pathname.replace(/\/index\.html$/, '/');
    guarda(KU, { g: G.clave, n: G.nombre, c: G.curso, t: t.trim(), u: abs + location.hash, i: (AE.materia || {}).icono || '', col: (AE.materia || {}).color || '', ts: Date.now() });
  }

  /* ---------- vídeos: el reproductor de youtube-nocookie se carga solo al pulsar ---------- */
  function videos() {
    document.addEventListener('click', function (e) {
      var b = e.target.closest('.vthumb'); if (!b) return;
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + b.getAttribute('data-v') + '?autoplay=1&rel=0';
      f.title = b.getAttribute('data-t') || 'Vídeo'; f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.setAttribute('allowfullscreen', ''); f.loading = 'lazy';
      b.parentNode.replaceChild(f, b);
    });
  }

  /* ---------- abrir el plegable que contiene el ancla ---------- */
  function anclas() {
    function op() { var h = location.hash.slice(1); if (!h) return; var el = document.getElementById(h); if (!el) return; var d = el.closest('details'); while (d) { d.open = true; d = d.parentElement && d.parentElement.closest('details'); } if (el.tagName === 'DETAILS') el.open = true; }
    addEventListener('hashchange', op); op();
  }
  /* marca la entrada del índice lateral y los temas hechos */
  function indice() {
    var p = (lee(KP, {})[G.clave] || {});
    [].forEach.call(document.querySelectorAll('.toc a'), function (a) {
      var f = (a.getAttribute('href') || '').split('#')[0];
      if (f === pagina()) a.classList.add('cur');
      if (p[f] && !a.querySelector('.hecho')) a.insertAdjacentHTML('beforeend', ' <span class="hecho">✓</span>');
    });
  }
  function imprimir() { [].forEach.call(document.querySelectorAll('[data-imprimir]'), function (b) { b.addEventListener('click', function () { [].forEach.call(document.querySelectorAll('details'), function (d) { d.open = true; }); setTimeout(function () { window.print(); }, 300); }); }); }

  function arranca() { [quiz, progreso, portada, ultimo, videos, anclas, indice, imprimir].forEach(function (f) { try { f(); } catch (e) { if (window.console) console.warn(e); } }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arranca); else arranca();
  if ('serviceWorker' in navigator) addEventListener('load', function () { navigator.serviceWorker.register(R + 'sw.js').catch(function () {}); });
})();
