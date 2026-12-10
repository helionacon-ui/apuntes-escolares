/* Ejercicios autocorregidos de Apuntes Escolares (generados por scripts/gen/ej.py).
   Corrige en el navegador, da pistas de una en una y guarda los aciertos solo en este navegador. */
(function () {
  'use strict';
  var AE = window.AE || {}, G = AE.guia || {};
  var KE = 'ae-ejercicios', KP = 'ae-progreso';
  var nivel = document.documentElement.getAttribute('data-nivel') || 'bach', prim = /^p/.test(nivel), eso = /^e/.test(nivel);
  function lee(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function guarda(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function pagina() { return location.pathname.split('/').pop() || 'index.html'; }
  var clavePag = (G.clave || location.pathname) + '/' + pagina();
  function $$(s, r) { return [].slice.call((r || document).querySelectorAll(s)); }
  function azar(L) { return L[Math.floor(Math.random() * L.length)]; }

  /* ---------- normalizar y comparar ---------- */
  function norm(s) {
    return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
      .replace(/[¿?¡!.,;:«»"'()]/g, ' ').replace(/\s+/g, ' ').trim();
  }
  function lev(a, b) {
    if (Math.abs(a.length - b.length) > 1) return 2;
    var m = [], i, j;
    for (i = 0; i <= a.length; i++) { m[i] = [i]; }
    for (j = 0; j <= b.length; j++) m[0][j] = j;
    for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++)
      m[i][j] = Math.min(m[i - 1][j] + 1, m[i][j - 1] + 1, m[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return m[a.length][b.length];
  }
  function numero(s) {
    s = String(s || '').trim().replace(/\s+/g, '').replace(/[−–]/g, '-').replace(/^[a-zA-Z]\w*=/, '').replace(/[%€º°]$/, '');
    if (!s) return NaN;
    if (/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(s)) s = s.replace(/\./g, '');
    s = s.replace(',', '.');
    var f = /^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/.exec(s);
    if (f) return parseFloat(f[1]) / parseFloat(f[2]);
    return /^-?(\d+\.?\d*|\.\d+)(e-?\d+)?$/i.test(s) ? parseFloat(s) : NaN;
  }
  function igualNum(v, r, tol) { return !isNaN(v) && Math.abs(v - r) <= (tol || 0) + 1e-9 * Math.max(1, Math.abs(r)); }
  /* devuelve 2 si es exacta, 1 si tiene una falta de escritura, 0 si no vale */
  function igualTxt(v, alts) {
    var n = norm(v); if (!n) return 0;
    var best = 0;
    alts.forEach(function (a) {
      var na = norm(a), x = numero(a), y = numero(v);
      if (n === na || (!isNaN(x) && igualNum(y, x, 0))) best = 2;
      else if (best < 1 && na.length >= 6 && lev(n, na) === 1) best = 1;
    });
    return best;
  }

  /* ---------- corrección de cada tipo: devuelve {ok, casi, marcas} ---------- */
  var CORR = {
    num: function (el, K) {
      var ins = $$('input', el), vs = ins.map(function (i) { return numero(i.value); });
      if (vs.some(isNaN)) return { vacio: true };
      var r = K.r.slice(), con = el.querySelector('.ej-campo') && /=/.test(el.querySelector('.ej-campo').textContent), oks;
      if (con || r.length === 1) oks = vs.map(function (v, i) { return igualNum(v, r[i], K.tol); });
      else oks = vs.map(function (v) { for (var j = 0; j < r.length; j++) if (igualNum(v, r[j], K.tol)) { r.splice(j, 1); return true; } return false; });
      ins.forEach(function (i, k) { i.classList.toggle('bien', oks[k]); i.classList.toggle('mal', !oks[k]); });
      return { ok: oks.every(Boolean) };
    },
    txt: function (el, K) {
      var i = el.querySelector('input'); if (!i.value.trim()) return { vacio: true };
      var c = igualTxt(i.value, K.r); i.classList.toggle('bien', c > 0); i.classList.toggle('mal', !c);
      return { ok: c > 0, casi: c === 1 ? K.r[0] : '' };
    },
    opc: function (el, K) {
      var s = el.querySelector('.ej-op.sel'); if (!s) return { vacio: true };
      var ok = +s.getAttribute('data-i') === K.r; s.classList.add(ok ? 'bien' : 'mal');
      return { ok: ok };
    },
    vf: function (el, K) {
      var lis = $$('.ej-vf li', el), oks = [];
      if (lis.some(function (li) { return !li.querySelector('button.sel'); })) return { vacio: true };
      lis.forEach(function (li, k) { var v = +li.querySelector('button.sel').getAttribute('data-v'), ok = v === K.r[+li.getAttribute('data-i')]; li.classList.toggle('bien', ok); li.classList.toggle('mal', !ok); oks.push(ok); });
      return { ok: oks.every(Boolean), n: oks.filter(Boolean).length, de: oks.length };
    },
    orden: function (el) {
      var lis = $$('.ej-ord li', el), tx = {};
      lis.forEach(function (li) { tx[li.getAttribute('data-i')] = li.querySelector('.ej-fr').textContent.trim(); });
      var oks = lis.map(function (li, k) { return li.querySelector('.ej-fr').textContent.trim() === tx[k]; });
      lis.forEach(function (li, k) { li.classList.toggle('bien', oks[k]); li.classList.toggle('mal', !oks[k]); });
      return { ok: oks.every(Boolean), n: oks.filter(Boolean).length, de: oks.length };
    },
    huecos: function (el, K) {
      var hs = $$('.ej-h', el), oks = [], casi = '';
      if (hs.some(function (h) { return !h.value.trim(); })) return { vacio: true };
      hs.forEach(function (h, k) { var c = igualTxt(h.value, K.r[k]); if (c === 1) casi = K.r[k][0]; h.classList.toggle('bien', c > 0); h.classList.toggle('mal', !c); oks.push(c > 0); });
      return { ok: oks.every(Boolean), casi: casi, n: oks.filter(Boolean).length, de: oks.length };
    },
    rel: function (el, K) {
      var ss = $$('.ej-rel select', el), oks = [];
      if (ss.some(function (s) { return !s.value; })) return { vacio: true };
      ss.forEach(function (s, k) { var ok = s.value === K.r[+s.parentNode.getAttribute('data-i')]; s.classList.toggle('bien', ok); s.classList.toggle('mal', !ok); oks.push(ok); });
      return { ok: oks.every(Boolean), n: oks.filter(Boolean).length, de: oks.length };
    }
  };

  var BIEN = prim ? ['¡Muy bien! 🌟', '¡Genial! 🎉', '¡Eso es! 👏', '¡Lo has conseguido! ⭐'] : eso ? ['¡Correcto! ✔', '¡Bien hecho! ✔', '¡Exacto! ✔'] : ['Correcto. ✔'];
  function textoMal(r, quedan) {
    var parte = r.de ? ' Tienes ' + r.n + ' de ' + r.de + ' bien.' : '';
    var base = prim ? 'Casi… ¡Inténtalo otra vez! 💪' : 'Todavía no es correcto.';
    return base + parte + (quedan ? (prim ? ' Puedes pedir una pista 💡.' : ' Prueba con una pista.') : ' Mira la solución paso a paso.');
  }

  /* ---------- estado guardado ---------- */
  function estado() { var e = lee(KE, {}); return e[clavePag] || {}; }
  function marca(id, v) {
    var e = lee(KE, {}), p = e[clavePag] || {};
    if (p[id] === 'b' || (p[id] === 'a' && v === 'v')) return;
    p[id] = v; e[clavePag] = p; guarda(KE, e); marcador();
  }
  function marcador() {
    var box = document.querySelector('.ejs'); if (!box) return;
    var all = $$('.ej', box), st = estado(), ok = 0;
    all.forEach(function (el) { var v = st[el.id], s = el.querySelector('.ej-est'); if (v === 'b' || v === 'a') ok++; if (s) s.textContent = v === 'b' ? (prim ? '⭐' : '✓') : v === 'a' ? '✓' : ''; el.classList.toggle('resuelto', v === 'b' || v === 'a'); });
    var m = box.querySelector('.ej-marcador');
    if (m) m.innerHTML = ok ? (prim ? '⭐ ' : '') + 'Has resuelto <b>' + ok + ' de ' + all.length + '</b> ejercicios de este tema.' + (ok === all.length ? (prim ? ' ¡Campeón! 🏆' : ' ¡Tema dominado!') : '') : '';
    if (G.clave) { var p = lee(KP, {}); p[G.clave] = p[G.clave] || {}; if (ok) p[G.clave]['ej:' + pagina()] = ok + '/' + all.length; guarda(KP, p); }
  }

  /* ---------- voz (Primaria) ---------- */
  function lee_en_voz(el) {
    if (!('speechSynthesis' in window)) return;
    speechSynthesis.cancel();
    var t = el.querySelector('.ej-e').cloneNode(true);
    $$('select', t).forEach(function (s) { s.replaceWith(' … '); });
    $$('input', t).forEach(function (s) { s.replaceWith(' … '); });
    var u = new SpeechSynthesisUtterance(t.textContent.replace(/\s+/g, ' ')); u.lang = 'es-ES'; u.rate = 0.92;
    var v = speechSynthesis.getVoices().filter(function (x) { return /^es/i.test(x.lang); })[0]; if (v) u.voice = v;
    speechSynthesis.speak(u);
  }
  function fiesta(el) {
    if (!prim || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var f = document.createElement('span'); f.className = 'ej-fiesta'; f.setAttribute('aria-hidden', 'true');
    f.innerHTML = ['⭐', '🎉', '✨', '🌟', '🎈'].map(function (c, i) { return '<i style="--k:' + i + '">' + c + '</i>'; }).join('');
    el.appendChild(f); setTimeout(function () { f.remove(); }, 1400);
  }

  /* ---------- montar cada ejercicio ---------- */
  function monta(el) {
    var K = JSON.parse(el.getAttribute('data-k') || '{}'), t = el.getAttribute('data-t');
    var fb = el.querySelector('.ej-fb'), bp = el.querySelector('.ej-pista'), bo = el.querySelector('.ej-ok'), bx = el.querySelector('.ej-otra');
    var pd = el.querySelector('.ej-pd'), ps = $$('.ej-ps li', el), sol = el.querySelector('.ej-sol'), fallos = 0, vistas = 0, hecho = false;
    if (pd) { pd.open = true; pd.hidden = true; }
    if (prim && 'speechSynthesis' in window) {
      var bv = document.createElement('button'); bv.type = 'button'; bv.className = 'ej-voz'; bv.textContent = '🔈'; bv.title = 'Escuchar el enunciado'; bv.setAttribute('aria-label', 'Escuchar el enunciado');
      bv.addEventListener('click', function () { lee_en_voz(el); }); el.querySelector('.ej-n').appendChild(bv);
    }
    function limpia() { $$('.bien,.mal', el).forEach(function (x) { x.classList.remove('bien', 'mal'); }); fb.textContent = ''; fb.className = 'ej-fb'; }
    /* controles */
    el.addEventListener('click', function (e) {
      /* ordenar: toca un elemento y luego otro para cambiarlos de sitio */
      var fr = e.target.closest('.ej-ord .ej-fr');
      if (fr && !hecho) {
        var li0 = fr.closest('li'), s0 = el.querySelector('.ej-ord li.coge');
        if (!s0) li0.classList.add('coge');
        else if (s0 === li0) li0.classList.remove('coge');
        else { var mk = document.createElement('li'); li0.parentNode.insertBefore(mk, li0); s0.parentNode.insertBefore(li0, s0); mk.parentNode.replaceChild(s0, mk); s0.classList.remove('coge'); $$('.ej-ord li', el).forEach(function (x) { x.classList.remove('bien', 'mal'); }); }
        return;
      }
      var b = e.target.closest('button'); if (!b || !el.contains(b) || hecho && !b.classList.contains('ej-otra') && !b.classList.contains('ej-voz')) return;
      if (b.classList.contains('ej-op')) { $$('.ej-op', el).forEach(function (o) { o.classList.remove('sel', 'bien', 'mal'); }); b.classList.add('sel'); fb.textContent = ''; }
      else if (b.parentNode.classList.contains('ej-vfb')) { $$('button', b.parentNode).forEach(function (o) { o.classList.remove('sel'); }); b.classList.add('sel'); b.closest('li').classList.remove('bien', 'mal'); }
      else if (b.parentNode.classList.contains('ej-mv')) {
        var li = b.closest('li'), d = +b.getAttribute('data-d');
        if (d < 0 && li.previousElementSibling) li.parentNode.insertBefore(li, li.previousElementSibling);
        else if (d > 0 && li.nextElementSibling) li.parentNode.insertBefore(li.nextElementSibling, li);
        $$('.ej-ord li', el).forEach(function (x) { x.classList.remove('bien', 'mal'); }); b.focus();
      }
    });
    $$('input,select', el).forEach(function (i) {
      i.addEventListener('input', function () { i.classList.remove('bien', 'mal'); });
      if (i.tagName === 'INPUT') i.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); bo.click(); } });
    });
    bo.addEventListener('click', function () {
      if (hecho) return;
      var r = (CORR[t] || function () { return {}; })(el, K);
      if (r.vacio) { fb.className = 'ej-fb aviso'; fb.textContent = prim ? 'Te falta responder algo 🙂' : 'Completa la respuesta antes de comprobar.'; return; }
      if (r.ok) {
        hecho = true; el.classList.add('acierto');
        fb.className = 'ej-fb ok'; fb.textContent = azar(BIEN) + (r.casi ? ' Se escribe así: «' + r.casi + '».' : '') + (sol && !sol.open && !prim ? ' Repasa el método en la solución.' : '');
        $$('input,select', el).forEach(function (i) { i.disabled = true; });
        bo.hidden = true; bx.hidden = false; if (bp) bp.hidden = true;
        marca(el.id, (vistas || fallos || (sol && sol.open)) ? 'a' : 'b'); fiesta(el);
      } else {
        fallos++; fb.className = 'ej-fb ko'; fb.textContent = textoMal(r, ps.length - vistas);
        if (bp && vistas < ps.length) bp.classList.add('llama');
      }
    });
    if (bp) bp.addEventListener('click', function () {
      if (vistas >= ps.length) return;
      pd.hidden = false; ps[vistas].classList.add('on'); vistas++;
      bp.querySelector('small').textContent = '(' + vistas + '/' + ps.length + ')'; bp.classList.remove('llama');
      if (vistas >= ps.length) bp.disabled = true;
    });
    bx.addEventListener('click', function () {
      hecho = false; el.classList.remove('acierto'); limpia(); bo.hidden = false; bx.hidden = true; if (bp) bp.hidden = false;
      $$('input,select', el).forEach(function (i) { i.disabled = false; i.value = ''; });
      $$('.sel', el).forEach(function (o) { o.classList.remove('sel'); });
      if (t === 'orden') { var ol = el.querySelector('.ej-ord'), lis = $$('li', ol); for (var k = lis.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)); var tmp = lis[k]; lis[k] = lis[j]; lis[j] = tmp; } lis.forEach(function (li) { ol.appendChild(li); }); }
    });
    if (sol) sol.addEventListener('toggle', function () { if (sol.open && !hecho) marca(el.id, 'v'); });
  }

  function arranca() {
    var box = document.querySelector('.ejs'); if (!box) return;
    box.classList.add('ej-js');
    $$('.ej', box).forEach(function (el) { try { monta(el); } catch (e) { if (window.console) console.warn(e); } });
    marcador();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arranca); else arranca();
})();
