"""Genera las páginas de una guía de Apuntes Escolares a partir de su contenido en Python.

Uso (desde la raíz del repositorio):
    python3 scripts/gen/genera_guia.py mat2

Cada tema es un módulo con un diccionario T (ver scripts/gen/mat2/t01.py) y sigue
la estructura común: objetivo, resumen flash, desde cero, a fondo, en imágenes, reel,
simulador, 3 ejemplos, autoevaluación, trucos, vídeos y «para ir más allá»."""
import random
import html, importlib, json, os, re, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, AQUI)
import ej  # noqa: E402

V = '20261210e'  # versión de los recursos comunes (cambia para saltar la caché)


def esc(s):
    return html.escape(str(s), quote=True)


def texto_plano(h):
    h = re.sub(r'<svg.*?</svg>', ' ', h, flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h)
    h = re.sub(r'\\[\(\)\[\]]', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()


def cabeza(G, titulo, desc, extra=''):
    R = G['raiz']
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow">
<script>(function(){{try{{var d=document.documentElement,s=localStorage,p=s.getItem("apuntes-piel");var o={{cuaderno:1,poster:1,parciales:1}};if(p==="min"||o[p])d.setAttribute("data-piel",p);var t=s.getItem("apuntes-tema");if(o[p])t="dark";if(t==="dark"||t==="light")d.setAttribute("data-theme",t);if(s.getItem("apuntes-indice")==="oculto")d.setAttribute("data-sin-indice","");var f=s.getItem("apuntes-fondo");if(f)d.setAttribute("data-fondo",f);d.style.setProperty("--mc","{G['color']}");d.setAttribute("data-nivel","{G['nivel']}")}}catch(e){{}}}})();</script>
<script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']]}},svg:{{fontCache:'global'}},options:{{skipHtmlTags:['script','noscript','style','textarea','pre','code','svg']}}}};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js"></script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:ital,wght@0,400;0,700;0,800;1,400&family=Atkinson+Hyperlegible+Mono:wght@400;700&display=swap">
<link rel="stylesheet" href="{R}comun/guia.css?v={V}">
<link rel="stylesheet" href="{R}comun/piel.css?v={V}">
<link rel="stylesheet" href="{R}comun/piel-temas.css?v={V}">
<meta name="theme-color" content="{G['color']}">
<link rel="manifest" href="{R}manifest.webmanifest">
<link rel="icon" href="{R}icon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="{R}apple-touch-icon.png">
<script src="datos-guia.js?v={V}"></script>
<script defer src="{R}comun/asig-nav.js?v={V}"></script>
<script defer src="{R}comun/piel.js?v={V}"></script>
<script defer src="{R}comun/guia.js?v={V}"></script>
<script defer src="{R}comun/sugerencias.js?v={V}"></script>
{extra}</head>
'''


def pie(G):
    return f'''<p class="pie">Material de estudio personal, gratuito, no oficial y sin ánimo de lucro. {esc(G['nombre'])} · {esc(G['curso'])}.
Basado en el currículo LOMLOE de la Región de Murcia (<a href="{G['decreto_url']}" rel="noopener" target="_blank">{esc(G['decreto'])}</a>).
Página creada en diciembre de 2026. Sin cuentas, sin cookies y sin analítica: tu progreso se guarda solo en este navegador.
<a href="{G['raiz']}aviso.html">Aviso legal y privacidad</a>.</p>'''


def toc(G, actual=None):
    out = ['<nav class="toc" aria-label="Índice de la guía">', '<div class="grp">Empezar</div>',
           '<a href="index.html">Portada de la guía</a>', '<a href="index.html#progreso">Tu progreso</a>']
    grupo = None
    for t in G['temas']:
        if t['bloque'] != grupo:
            grupo = t['bloque']
            out.append(f'<div class="grp">{esc(grupo)}</div>')
        out.append(f'<a href="tema-{t["n"]:02d}.html">T{t["n"]} {esc(t["titulo"])}</a>')
    out.append('<div class="grp">Repasar y examinarse</div>')
    for nom, f in G['extra']:
        out.append(f'<a href="{f}">{esc(nom)}</a>')
    out.append('</nav>')
    return '\n'.join(out)


def crumb(G, *partes):
    R = G['raiz']
    p = [f'<a href="{R}index.html">Inicio</a>', f'<a href="{R}index.html#{G["etapa"]}">{esc(G["etapa_nombre"])}</a>',
         f'<a href="{R}index.html#{G["clave"]}">{esc(G["curso"])}</a>']
    p += [esc(x) if not x.startswith('<') else x for x in partes]
    return '<div class="crumb">' + '<span class="sep">›</span>'.join(p) + '</div>'


def dibujo_html(T):
    d = T.get('dibujo')
    if not d:
        return ''
    t, s, c = d
    return f'<figure class="fig dibujo"><p class="ft">✏️ Dibujo para entenderlo · {esc(t)}</p>{s}<figcaption>{c}</figcaption></figure>'


# palabras en negrita que son avisos y no conceptos: no van al mapa del tema
NO_CLAVE = {'cuidado', 'ojo', 'ejemplo', 'ejemplos', 'truco', 'nota', 'importante', 'atención', 'recuerda', 'fíjate', 'idea',
            'clave', 'idea clave', 'resumen', 'solución', 'regla', 'error', 'error típico', 'pista', 'paso 1', 'paso 2', 'paso 3', 'paso 4',
            'sí', 'no', 'example', 'note', 'tip', 'remember'}

def mapa_tema(T):
    """Diagrama «Mapa del tema»: el título en el centro, las partes de «A fondo» como ramas
    y, colgando de cada una, las palabras clave que el texto pone en negrita."""
    n, ramas = T['n'], []
    for i, (h, body) in enumerate(T['fondo']):
        vistos, claves = set(), []
        for m in re.findall(r'<(?:b|strong)>(.*?)</(?:b|strong)>', body, flags=re.S):
            t = texto_plano(m).strip(' .,:;')
            k = t.lower()
            if k in NO_CLAVE or k == texto_plano(h).lower():
                continue
            if 2 <= len(t) <= 30 and k not in vistos and not re.fullmatch(r'[\d\s.,=+\-×·/]+', t):
                vistos.add(k); claves.append(t)
        ramas.append(f'<li><a class="mp-h" href="#f{n}-{i + 1}"><i>{i + 1}</i>{esc(texto_plano(h))}</a>'
                     + (('<span class="mp-ks">' + ''.join(f'<span class="mp-k">{esc(k)}</span>' for k in claves[:3]) + '</span>') if claves else '') + '</li>')
    return ('<figure class="mapa" aria-label="Mapa del tema"><p class="ft">Mapa del tema · de un vistazo</p><div class="mp">'
            f'<div class="mp-c">{esc(T["titulo"])}</div><ul class="mp-r">' + ''.join(ramas) + '</ul></div>'
            '<figcaption>Cada rama es un apartado de «A fondo» (pulsa para ir) y debajo van sus palabras clave.</figcaption></figure>')


def tema_html(G, T, prev, nxt):
    n = T['n']
    sec = [('obj', 'Objetivo'), ('flash', 'Resumen flash'), ('cero', 'Desde cero'), ('fondo', 'A fondo'), ('img', 'En imágenes'),
           ('reel', 'Reel'), ('sim', 'Simulador'), ('ej', 'Ejemplos'), ('test', 'Autoevaluación'), ('trucos', 'Trucos y errores'),
           ('videos', 'Vídeos'), ('mas', 'Para ir más allá')]
    EJ = T.get('ejercicios') or []
    if EJ:
        sec.insert(9, ('ejer', 'Ejercicios'))
    P = [cabeza(G, f'T{n} {T["titulo"]} · {G["nombre"]} · Apuntes Escolares',
                f'{G["nombre"]} ({G["curso"]}), tema {n}: {T["titulo"]}. Explicación, reel, simulador, ejemplos resueltos y test.',
                f'<script defer src="reels-data.js?v={V}"></script>\n<script defer src="{G["raiz"]}comun/reels.js?v={V}"></script>\n<script defer src="{G["raiz"]}comun/sims.js?v={V}"></script>\n'
                + (f'<script defer src="sims-guia.js?v={V}"></script>\n' if G.get('sims_propios') else '')
                + (f'<link rel="stylesheet" href="{G["raiz"]}comun/ejercicios.css?v={V}">\n<script defer src="{G["raiz"]}comun/ejercicios.js?v={V}"></script>\n' if EJ else '')),
         '<body>', crumb(G, f'<a href="index.html">{esc(G["nombre"])}</a>', f'T{n} · {T["titulo"]}'),
         '<div class="wrap" id="top">', toc(G), f'<main data-saberes="{" ".join(T["saberes"])}">']
    P.append(f'<div class="sh"><span class="badge" aria-hidden="true">{n}</span><div><p class="kick">{esc(G["nombre"])} · {esc(T["bloque"])} · Tema {n}</p>'
             f'<h1 id="t{n}">{esc(T["titulo"])}</h1><div class="tags"><a class="pill p-reel" href="#reel">▶ Reel</a><a class="pill p-sim" href="#sim">🎛 Simulador</a>'
             f'<a class="pill p-ex" href="#ej">✎ 3 ejemplos</a><a class="pill" href="#test">✔ Test</a>'
             + (f'<a class="pill p-ejer" href="#ejer">🧩 {len(EJ)} ejercicios</a>' if EJ else '') + '</div></div></div>')
    P.append('<nav class="secnav" aria-label="Partes del tema">' + ''.join(f'<a href="#{a}">{i + 1}. {esc(b)}</a>' for i, (a, b) in enumerate(sec)) + '</nav>')
    # 1 objetivo
    P.append(f'<p class="obj" id="obj"><b>Objetivo</b>{T["objetivo"]}</p>')
    # 2 flash
    P.append('<div class="min1" id="flash"><p class="ft">Resumen flash · lo esencial en 1 minuto</p><ul>' + ''.join(f'<li>{x}</li>' for x in T['flash']) + '</ul></div>')
    # 3 desde cero
    P.append('<h2 id="cero">Desde cero</h2><div class="zero">' + ''.join(
        f'<p{" class=\"lede\"" if i == 0 else ""}>{p}</p>' for i, p in enumerate(T['cero'])) + dibujo_html(T) + '</div>')
    # 4 a fondo
    P.append('<details class="fold" id="fondo" open><summary>Desarrollo teórico a fondo <small>paso a paso, con fórmulas</small></summary><div class="fold-in">' + mapa_tema(T) + '<div class="deep">')
    for i, (h, body) in enumerate(T['fondo']):
        P.append(f'<h4 id="f{n}-{i + 1}"><span class="hn">{i + 1}</span>{h}</h4>{body}')
    P.append('</div></div></details>')
    # 5 imágenes
    P.append('<h2 id="img">En imágenes</h2><div class="figs2">' + ''.join(
        f'<figure class="fig"><p class="ft">{esc(t)}</p>{s}<figcaption>{c}</figcaption></figure>' for t, s, c in T['figs']) + '</div>')
    # 6 reel
    P.append(f'<h2 id="reel">Reel paso a paso</h2><p class="muted">Vídeo vertical hecho con código: se reproduce en la página y no se descarga. Activa la voz con 🔈 (usa la voz en español de tu navegador); hay pausa, repetir y velocidad.</p>'
             f'<article class="reel" data-reel="{T["reel"]}"></article><p style="text-align:center"><a href="reels.html">Ver todos los reels de la guía →</a></p>')
    # 7 simulador
    sid, st, sc = T['sim']
    P.append(f'<h2 id="sim">Simulador interactivo</h2><div class="sim" data-sim="{sid}"><p class="ft">{esc(st)}</p><p class="muted">Cargando el simulador… (necesita JavaScript)</p></div><p class="muted">{sc}</p>')
    # 8 ejemplos
    P.append('<h2 id="ej">Ejemplos resueltos</h2><p class="muted">Intenta cada uno en papel antes de abrir la solución.</p>')
    for i, e in enumerate(T['ejemplos']):
        P.append(f'<div class="prob" id="ej{i + 1}"><div class="enun"><p class="et">Ejemplo {i + 1} · {esc(e["t"])}</p><p>{e["enun"]}</p></div>'
                 f'<details class="paso"><summary>✓ Ver la solución paso a paso</summary><div class="inner">{e["sol"]}</div></details></div>')
    # 9 test
    P.append('<h2 id="test">Autoevaluación</h2><p class="muted">Elige una opción: verás por qué es correcta o por qué fallan las demás.</p><div class="quiz">')
    for q in T['test']:
        ops = list(q['o'])
        random.Random(q['q']).shuffle(ops)  # orden estable entre generaciones, pero la correcta no siempre va primero
        P.append(f'<div class="qz"><p class="qq">{q["q"]}</p>' + ''.join(
            f'<button type="button" class="qz-o"{" data-ok" if ok else ""}>{o}<span class="why">{"✓ " if ok else "✗ "}{w}</span></button>' for o, ok, w in ops)
                 + '<p class="qz-res" aria-live="polite"></p></div>')
    P.append('</div><p class="quiz-total" aria-live="polite"></p><button type="button" class="btn quiz-reset">Volver a empezar el test</button>')
    # 9 bis ejercicios autocorregidos
    if EJ:
        P.append(ej.html_ejercicios(EJ, n))
    # 10 trucos
    P.append('<h2 id="trucos">Trucos de examen y errores típicos</h2><div class="trucos">'
             '<div class="box key"><b>Trucos de examen</b><ul>' + ''.join(f'<li>{x}</li>' for x in T['trucos']) + '</ul></div>'
             '<div class="box trap"><b>Errores típicos</b><ul>' + ''.join(f'<li>{x}</li>' for x in T['errores']) + '</ul></div></div>')
    # 11 vídeos
    P.append('<h2 id="videos">Vídeos del tema</h2><div class="vids"><p class="muted">Vídeos de YouTube de otros autores que explican lo mismo. Se cargan desde youtube-nocookie.com solo cuando pulsas. Compara siempre con lo de esta guía.</p><div class="vgrid">')
    for vid, vt, canal in T['videos']:
        P.append(f'<div class="vcard"><button type="button" class="vthumb" data-v="{vid}" data-t="{esc(vt)}" aria-label="Reproducir: {esc(vt)}">'
                 f'<img alt="" loading="lazy" src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg"><span class="vplay"></span></button>'
                 f'<div class="vtx"><b>{esc(vt)}</b><p class="vm">{esc(canal)} · YouTube</p></div></div>')
    if not T['videos']:
        P.append('<p class="muted">Todavía no hemos encontrado un vídeo de este tema que cumpla nuestros criterios. Mientras tanto, usa el reel y el simulador.</p>')
    P.append('</div></div>')
    # 12 más allá
    P.append(f'<h2 id="mas">Para ir más allá</h2><div class="mas">{T["mas"]}</div>')
    P.append('<div class="hecho-b"><button type="button" class="btn pri" data-hecho>Marcar este tema como estudiado</button><span class="muted">Se guarda solo en este navegador.</span></div>')
    pa = f'<a href="tema-{prev["n"]:02d}.html"><small>← Anterior</small>T{prev["n"]} · {esc(prev["titulo"])}</a>' if prev else '<a href="index.html"><small>← Volver</small>Portada de la guía</a>'
    pn = f'<a class="nx" href="tema-{nxt["n"]:02d}.html"><small>Siguiente →</small>T{nxt["n"]} · {esc(nxt["titulo"])}</a>' if nxt else ('<a class="nx" href="examenes.html"><small>Siguiente →</small>Exámenes resueltos</a>' if any(e[1] == 'examenes.html' for e in G['extra']) else '<a class="nx" href="chuleta.html"><small>Siguiente →</small>Chuleta y formulario</a>')
    P.append(f'<nav class="pager" aria-label="Páginas">{pa}{pn}</nav>')
    P.append(pie(G))
    P.append('</main></div></body></html>')
    return '\n'.join(P)


def indice_busqueda(G):
    L = []
    for T in G['temas']:
        f = f'tema-{T["n"]:02d}.html'
        L.append({'t': f'T{T["n"]} {T["titulo"]}', 's': T['bloque'], 'f': f, 'k': texto_plano(T['objetivo']) + ' ' + ' '.join(texto_plano(x) for x in T['flash'])})
        for i, (h, body) in enumerate(T['fondo']):
            L.append({'t': texto_plano(h), 's': f'T{T["n"]} {T["titulo"]} · a fondo', 'f': f'{f}#f{T["n"]}-{i + 1}', 'x': texto_plano(body)[:600]})
        for i, e in enumerate(T['ejemplos']):
            L.append({'t': f'Ejemplo: {e["t"]}', 's': f'T{T["n"]} {T["titulo"]}', 'f': f'{f}#ej{i + 1}', 'x': texto_plano(e['enun'])[:300]})
        for i, x in enumerate(T.get('ejercicios') or []):
            tx = ej.texto_ej(x)
            L.append({'t': 'Ejercicio: ' + (x.get('tt') or (tx[:70] + ('…' if len(tx) > 70 else ''))), 's': f'T{T["n"]} {T["titulo"]}', 'f': f'{f}#ex{T["n"]}-{i + 1}', 'x': tx[:200]})
    for nom, f in G['extra']:
        L.append({'t': nom, 's': G['nombre'], 'f': f})
    for e in G.get('busqueda_extra', []):
        L.append(e)
    return L


_REG = None


def _registro():
    """Ejercicios de todas las guías por (título, objetivo) del tema: así las guías copiadas
    (5.º de 6.º, 3.º ESO de 4.º…) y los temas renumerados comparten los ejercicios."""
    global _REG
    if _REG is None:
        _REG = {}
        for d in sorted(os.listdir(AQUI)):
            if not os.path.exists(os.path.join(AQUI, d, 'ejercicios.py')):
                continue
            E = importlib.import_module(f'{d}.ejercicios').E
            for n, L in E.items():
                try:
                    T = importlib.import_module(f'{d}.t{n:02d}').T
                except ImportError:
                    continue
                _REG.setdefault((T['titulo'], T['objetivo']), L)
    return _REG


def ejercicios_de(nombre, T):
    if os.path.exists(os.path.join(AQUI, nombre, 'ejercicios.py')):
        E = importlib.import_module(f'{nombre}.ejercicios').E
        if E.get(T['n']):
            return E[T['n']]
    return _registro().get((T['titulo'], T['objetivo'])) or []


def datos_js(G):
    d = {'raiz': G['raiz'], 'nivel': G['nivel'],
         'materia': {'id': G['materia'], 'nombre': G['materia_nombre'], 'color': G['color'], 'icono': G['icono'], 'fondo': G['fondo']},
         'guia': {'clave': G['clave'], 'nombre': G['nombre'], 'curso': G['curso'], 'url': ''},
         'temas': [{'n': t['n'], 't': t['titulo'], 'f': f'tema-{t["n"]:02d}.html'} for t in G['temas']],
         'extra': G['extra']}
    return '/* Generado por scripts/gen/genera_guia.py: configuración de la guía para la barra común. */\nwindow.AE = ' + json.dumps(d, ensure_ascii=False) + ';\n'


def escribe(ruta, contenido):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as fh:
        fh.write(contenido)


def main(nombre):
    cfg = importlib.import_module(f'{nombre}.guia')
    G = cfg.G
    G['temas'] = [importlib.import_module(f'{nombre}.t{i:02d}').T for i in range(1, G['n_temas'] + 1)]
    for T in G['temas']:
        T['figs'] = importlib.import_module(f'{nombre}.t{T["n"]:02d}').figs()
    if os.path.exists(os.path.join(AQUI, nombre, 'dibujos.py')):  # dibujo propio de cada tema para «Desde cero»
        D = importlib.import_module(f'{nombre}.dibujos').D
        for T in G['temas']:
            T['dibujo'] = D.get(T['n'])
    for T in G['temas']:  # ejercicios autocorregidos: los propios o los de un tema igual de otra guía
        T['ejercicios'] = ejercicios_de(nombre, T)
    out = os.path.join(RAIZ, G['dir'])
    pkg = os.path.join(AQUI, nombre)
    os.makedirs(out, exist_ok=True)
    for f in ('reels-data.js', 'sims-guia.js'):  # recursos propios de la guía: se copian tal cual
        if os.path.exists(os.path.join(pkg, f)):
            shutil.copy(os.path.join(pkg, f), os.path.join(out, f))
    G['sims_propios'] = os.path.exists(os.path.join(pkg, 'sims-guia.js'))
    escribe(os.path.join(out, 'datos-guia.js'), datos_js(G))
    for i, T in enumerate(G['temas']):
        prev = G['temas'][i - 1] if i else None
        nxt = G['temas'][i + 1] if i + 1 < len(G['temas']) else None
        escribe(os.path.join(out, f'tema-{T["n"]:02d}.html'), tema_html(G, T, prev, nxt))
    for nombre_pag, fn in cfg.PAGINAS:
        escribe(os.path.join(out, nombre_pag), fn(G, sys.modules[__name__]))
    escribe(os.path.join(out, 'indice-busqueda.json'), json.dumps(indice_busqueda(G), ensure_ascii=False))
    print('Guía generada en', G['dir'], '·', len(G['temas']), 'temas')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'mat2')
