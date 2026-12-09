"""Páginas fijas comunes a todas las guías: portada, exámenes, chuleta, reels, currículo e imprimible.

Cada guía las monta con paginas(C), donde C es un dict:
  cur:      módulo con SENTIDOS [(letra, nombre)], SABERES {código: texto}, COMPETENCIAS [(código, texto)], PARTES_CE {parte: [CE]}
  pau:      módulo con EXAMENES, FUENTES, INTRO y VERIFICADO (texto) o None
  chuleta:  [(título, 'NN' tema, [líneas HTML])]
  para:     frase «Para qué sirve esta guía»
  pills:    lista de textos de las píldoras de la portada
  unidad:   'saberes básicos' (por defecto)
"""


def paginas(C):
    cur, pau = C['cur'], C.get('pau')
    SABERES = cur.SABERES

    def concha(G, g, titulo, desc, miga, cuerpo, extra=''):
        return '\n'.join([g.cabeza(G, f'{titulo} · {G["nombre"]} · Apuntes Escolares', desc, extra), '<body>',
                          g.crumb(G, f'<a href="index.html">{g.esc(G["nombre"])}</a>', miga) if miga else g.crumb(G, g.esc(G['nombre'])),
                          '<div class="wrap" id="top">', g.toc(G), '<main>', cuerpo, g.pie(G), '</main></div></body></html>'])

    def cobertura(G):
        cov = {c: [] for c in SABERES}
        for T in G['temas']:
            for c in T['saberes']:
                if c in cov:
                    cov[c].append(T)
        return cov

    def portada(G, g):
        cov = cobertura(G)
        falt = [c for c, v in cov.items() if not v]
        n = len(G['temas'])
        pills = C.get('pills') or [f'▶ {n} reels', f'🎛 {n} simuladores', f'✎ {3 * n} ejemplos' + (' + PAU' if pau else ''), '✔ Test en cada tema']
        cls = ['p-reel', 'p-sim', 'p-ex', '']
        P = [f'<div class="sh"><span class="badge" aria-hidden="true">{G["icono"]}</span><div><p class="kick">{g.esc(G["curso"])} · Guía completa</p><h1>{g.esc(G["nombre"])}</h1>'
             '<div class="tags">' + ''.join(f'<span class="pill {cls[i] if i < 4 else ""}">{p}</span>' for i, p in enumerate(pills)) + '</div></div></div>',
             f'<p class="obj"><b>Para qué sirve esta guía</b>{C["para"]} Cada tema sigue el mismo camino: un resumen de un minuto, la explicación desde cero, el desarrollo a fondo, dibujos, un reel, un simulador, tres ejemplos resueltos, un test y trucos de examen.</p>',
             '<div class="min1"><p class="ft">Cómo usarla</p><ul><li>Si vas con prisa: <b>resumen flash</b> + <b>reel</b> + <b>test</b> de cada tema.</li><li>Si quieres entenderlo: «Desde cero» y «A fondo», y luego los ejemplos <b>sin mirar la solución</b>.</li>'
             f'<li>Antes del examen: la <a href="chuleta.html">chuleta</a>' + (' y los <a href="examenes.html">exámenes resueltos</a>' if pau else '') + '.</li></ul></div>',
             '<h2 id="progreso">Tu progreso</h2><div class="barra-p"><i></i></div><p class="prog-tx muted"></p><button type="button" class="btn prog-borra">Borrar mi progreso de esta guía</button>']
        grupo = None
        for T in G['temas']:
            if T['bloque'] != grupo:
                if grupo:
                    P.append('</div>')
                grupo = T['bloque']
                P.append(f'<h2>{g.esc(grupo)}</h2><div class="cards">')
            f = f'tema-{T["n"]:02d}.html'
            P.append(f'<a class="card" href="{f}" data-f="{f}" data-tema><span class="cn">TEMA {T["n"]}</span><span class="ct">{g.esc(T["titulo"])}</span>'
                     f'<span class="cd">{g.texto_plano(T["objetivo"])[:150]}…</span><span class="cd">Saberes: {", ".join(T["saberes"])}</span></a>')
        P.append('</div><h2>Repasar y examinarse</h2><div class="cards">')
        desc = {'reels.html': f'Los {n} reels seguidos, con preguntas y voz.', 'examenes.html': 'Exámenes oficiales resueltos paso a paso.',
                'chuleta.html': 'Lo esencial de toda la guía en una página.', 'curriculo.html': 'Qué saberes del decreto cubre cada tema.'}
        for nom, f in G['extra']:
            P.append(f'<a class="card" href="{f}" data-f="{f}"><span class="ct">{g.esc(nom)}</span><span class="cd">{desc.get(f, "Toda la guía en un documento para imprimir o guardar en PDF.")}</span></a>')
        P.append('</div>')
        P.append(f'<p class="aviso">Cobertura del currículo: {len(SABERES) - len(falt)} de {len(SABERES)} saberes básicos trabajados en algún tema'
                 + (' ✓' if not falt else f' (faltan {", ".join(falt)})') + '. <a href="curriculo.html">Ver el detalle</a>.</p>')
        return concha(G, g, 'Portada', f'Guía gratuita de {G["nombre"]} ({G["curso"]}): {n} temas con reels, simuladores, ejemplos resueltos y test.', None, '\n'.join(P))

    def examenes(G, g):
        P = [f'<div class="sh"><span class="badge" aria-hidden="true">★</span><div><p class="kick">Repasar y examinarse</p><h1>{g.esc(pau.TITULO)}</h1></div></div>',
             f'<p class="obj"><b>Cómo es el examen</b>{pau.INTRO}</p>',
             '<p class="aviso">' + getattr(pau, 'AVISO', 'Los enunciados están <b>redactados con nuestras palabras</b> conservando los datos.') + f' Las soluciones son propias{pau.VERIFICADO}. '
             'Consulta siempre el examen original: ' + ' · '.join(f'<a href="{u}" rel="noopener" target="_blank">{g.esc(nm)}</a>' for nm, u in pau.FUENTES) + '.</p>',
             '<nav class="secnav">' + ''.join(f'<a href="#{ex["id"]}">{g.esc(ex["nombre"])}</a>' for ex in pau.EXAMENES) + '</nav>']
        for ex in pau.EXAMENES:
            P.append(f'<h2 id="{ex["id"]}">{g.esc(ex["nombre"])}</h2>')
            if ex.get('nota'):
                P.append(f'<p class="muted">{ex["nota"]}</p>')
            for q in ex['q']:
                P.append(f'<div class="prob" id="{ex["id"]}-{q["id"]}"><div class="enun"><p class="et">{g.esc(q.get("pre", "Cuestión"))} {q["id"]} · {g.esc(q["t"])} · tema{"s" if "," in q["temas"] else ""} {q["temas"]}</p>{q["enun"]}</div>'
                         f'<details class="paso"><summary>✓ Ver la solución paso a paso</summary><div class="inner">{q["sol"]}</div></details></div>')
        return concha(G, g, pau.TITULO, f'{pau.TITULO}: {G["nombre"]}, resueltos paso a paso.', 'Exámenes resueltos', '\n'.join(P))

    CH = [(t, n, [i.replace("\\'", "'") for i in items]) for t, n, items in C['chuleta']]

    def chuleta(G, g):
        P = ['<div class="sh"><span class="badge" aria-hidden="true">✎</span><div><p class="kick">Repasar y examinarse</p><h1>Chuleta</h1></div></div>',
             '<p class="obj"><b>Para qué</b>Repasar en 10 minutos antes de un examen. Cada bloque enlaza con su tema para entenderlo.</p>',
             '<p><button type="button" class="btn" data-imprimir>🖨 Imprimir la chuleta</button></p>']
        for t, n, items in CH:
            P.append(f'<h2>{g.esc(t)} <small><a href="tema-{n}.html">→ tema</a></small></h2><div class="min1"><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul></div>')
        return concha(G, g, 'Chuleta', f'Chuleta de {G["nombre"]}: lo esencial de cada tema.', 'Chuleta', '\n'.join(P))

    def reels(G, g):
        V = g.V
        P = ['<div class="sh"><span class="badge" aria-hidden="true">▶</span><div><p class="kick">Repasar</p><h1>Reels de la guía</h1></div></div>',
             '<p class="obj"><b>Cómo funcionan</b>Un vídeo vertical de unos dos minutos por tema, dibujado con código en tu navegador (no se descarga nada). Toca para pausar; con 🔈 se activa la voz en español de tu navegador; también puedes cambiar la velocidad. A mitad de cada reel hay una pregunta.</p>',
             '<div class="reel-chips" id="reels-f" role="group" aria-label="Filtrar por bloque"></div><div class="reels" id="reels"></div>']
        return concha(G, g, 'Reels', f'Reels animados de {G["nombre"]} con voz y preguntas.', 'Reels', '\n'.join(P),
                      f'<script defer src="reels-data.js?v={V}"></script>\n<script defer src="{G["raiz"]}comun/reels.js?v={V}"></script>\n')

    def curriculo(G, g):
        cov = cobertura(G)
        P = ['<div class="sh"><span class="badge" aria-hidden="true">☑</span><div><p class="kick">Currículo</p><h1>Qué pide el currículo y dónde está</h1></div></div>',
             f'<p class="obj"><b>De dónde sale</b>De los saberes básicos y las competencias específicas de {g.esc(G["nombre"])} del currículo LOMLOE de la Región de Murcia (<a href="{G["decreto_url"]}" rel="noopener" target="_blank">{g.esc(G["decreto"])}</a>). '
             'Están resumidos con nuestras palabras; los códigos son una numeración de esta guía para agruparlos. Para el texto exacto, consulta el BORM.</p>']
        for letra, nom in cur.SENTIDOS:
            P.append(f'<h2>{letra}. {g.esc(nom)}</h2><table class="tabla"><thead><tr><th>Código</th><th>Saber básico</th><th>Dónde se trabaja</th></tr></thead><tbody>')
            for c, txt in SABERES.items():
                if not c.startswith(letra) or not c[len(letra):].isdigit():
                    continue
                donde = ' · '.join(f'<a href="tema-{T["n"]:02d}.html">T{T["n"]}</a>' for T in cov[c]) or '<b>pendiente</b>'
                P.append(f'<tr><td><b>{c}</b></td><td>{g.esc(txt)}</td><td>{donde}</td></tr>')
            P.append('</tbody></table>')
        P.append('<h2>Competencias específicas</h2><table class="tabla"><thead><tr><th>Código</th><th>Competencia</th><th>Partes de la guía que la trabajan</th></tr></thead><tbody>')
        for c, txt in cur.COMPETENCIAS:
            partes = [p for p, l in cur.PARTES_CE.items() if c in l]
            P.append(f'<tr><td><b>{c}</b></td><td>{g.esc(txt)}</td><td>{g.esc(", ".join(partes))}</td></tr>')
        P.append('</tbody></table>')
        return concha(G, g, 'Currículo', f'Saberes básicos de {G["nombre"]} (LOMLOE Murcia) y el tema de la guía donde se trabaja cada uno.', 'Currículo', '\n'.join(P))

    def imprimir(G, g):
        P = ['<div class="sh"><span class="badge" aria-hidden="true">🖨</span><div><p class="kick">PDF</p><h1>Guía completa para imprimir</h1></div></div>',
             '<p class="obj no-print"><b>Cómo guardarla en PDF</b>Pulsa el botón y elige «Guardar como PDF» como impresora. Se imprimen la teoría, las figuras, los ejemplos con su solución, los trucos y la chuleta; los reels, simuladores y vídeos solo funcionan en la web.</p>',
             '<p class="no-print"><button type="button" class="btn pri" data-imprimir>🖨 Imprimir o guardar en PDF</button></p>']
        for T in G['temas']:
            P.append(f'<h2 id="t{T["n"]}">Tema {T["n"]}. {g.esc(T["titulo"])}</h2><p class="obj"><b>Objetivo</b>{T["objetivo"]}</p>')
            P.append('<div class="min1"><p class="ft">Resumen flash</p><ul>' + ''.join(f'<li>{x}</li>' for x in T['flash']) + '</ul></div>')
            P.append('<div class="zero">' + ''.join(f'<p>{p}</p>' for p in T['cero']) + '</div><div class="deep">')
            for i, (h, body) in enumerate(T['fondo']):
                P.append(f'<h4><span class="hn">{i + 1}</span>{h}</h4>{body}')
            P.append('</div><div class="figs2">' + ''.join(f'<figure class="fig"><p class="ft">{g.esc(t)}</p>{s}<figcaption>{c}</figcaption></figure>' for t, s, c in T['figs']) + '</div>')
            for i, e in enumerate(T['ejemplos']):
                P.append(f'<div class="prob"><div class="enun"><p class="et">Ejemplo {i + 1} · {g.esc(e["t"])}</p><p>{e["enun"]}</p></div><div class="inner">{e["sol"]}</div></div>')
            P.append('<div class="trucos"><div class="box key"><b>Trucos</b><ul>' + ''.join(f'<li>{x}</li>' for x in T['trucos']) + '</ul></div>'
                     '<div class="box trap"><b>Errores típicos</b><ul>' + ''.join(f'<li>{x}</li>' for x in T['errores']) + '</ul></div></div>')
        P.append('<h2>Chuleta</h2>')
        for t, n, items in CH:
            P.append(f'<h3>{g.esc(t)}</h3><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
        return concha(G, g, 'Imprimible', f'{G["nombre"]} completa en una página para imprimir o guardar en PDF.', 'Imprimible', '\n'.join(P))

    L = [('index.html', portada)]
    if pau:
        L.append(('examenes.html', examenes))
    L += [('chuleta.html', chuleta), ('reels.html', reels), ('curriculo.html', curriculo), ('imprimir.html', imprimir)]
    return L
