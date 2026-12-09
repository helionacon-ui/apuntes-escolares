"""Páginas fijas de la guía de Matemáticas II: portada, PAU, chuleta, reels, currículo e imprimible."""
from .curriculo import SENTIDOS, SABERES, COMPETENCIAS, PARTES_CE
from .pau import EXAMENES, FUENTES


def concha(G, g, titulo, desc, miga, cuerpo, extra=''):
    return '\n'.join([g.cabeza(G, f'{titulo} · {G["nombre"]} · Apuntes Escolares', desc, extra), '<body>',
                      g.crumb(G, f'<a href="index.html">{g.esc(G["nombre"])}</a>', miga) if miga else g.crumb(G, g.esc(G['nombre'])),
                      '<div class="wrap" id="top">', g.toc(G), '<main>', cuerpo, g.pie(G), '</main></div></body></html>'])


def cobertura(G):
    cov = {c: [] for c in SABERES}
    for T in G['temas']:
        for c in T['saberes']:
            cov[c].append(T)
    return cov


# ---------- portada ----------
def portada(G, g):
    cov = cobertura(G)
    falt = [c for c, v in cov.items() if not v]
    P = [f'<div class="sh"><span class="badge" aria-hidden="true">{G["icono"]}</span><div><p class="kick">{g.esc(G["curso"])} · Guía completa</p><h1>{g.esc(G["nombre"])}</h1>'
         '<div class="tags"><span class="pill p-reel">▶ 12 reels</span><span class="pill p-sim">🎛 12 simuladores</span><span class="pill p-ex">✎ 36 ejemplos + PAU 2025</span><span class="pill">✔ Test en cada tema</span></div></div></div>',
         '<p class="obj"><b>Para qué sirve esta guía</b>Para preparar Matemáticas II desde cero hasta el nivel de la PAU de la Región de Murcia. Cada tema sigue el mismo camino: un resumen de un minuto, la explicación desde cero, el desarrollo a fondo, dibujos, un reel, un simulador, tres ejemplos resueltos, un test y trucos de examen.</p>',
         '<div class="min1"><p class="ft">Cómo usarla</p><ul><li>Si vas con prisa: <b>resumen flash</b> + <b>reel</b> + <b>test</b> de cada tema.</li><li>Si quieres entenderlo: «Desde cero» y «A fondo», y luego los ejemplos <b>sin mirar la solución</b>.</li><li>Antes del examen: la <a href="chuleta.html">chuleta</a> y las <a href="examenes.html">PAU resueltas</a>.</li></ul></div>',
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
    desc = {'reels.html': 'Los 12 reels seguidos, con preguntas y voz.', 'examenes.html': 'Ordinaria y extraordinaria 2025, paso a paso.',
            'chuleta.html': 'Todas las fórmulas en una página.', 'curriculo.html': 'Qué saberes del decreto cubre cada tema.', 'imprimible': ''}
    for nom, f in G['extra']:
        P.append(f'<a class="card" href="{f}" data-f="{f}"><span class="ct">{g.esc(nom)}</span><span class="cd">{desc.get(f, "Toda la guía en un documento para imprimir o guardar en PDF.")}</span></a>')
    P.append('</div>')
    P.append(f'<p class="aviso">Cobertura del currículo: {len(SABERES) - len(falt)} de {len(SABERES)} saberes básicos trabajados en algún tema'
             + (' ✓' if not falt else f' (faltan {", ".join(falt)})') + '. <a href="curriculo.html">Ver el detalle</a>.</p>')
    return concha(G, g, 'Portada', f'Guía gratuita de {G["nombre"]} ({G["curso"]}) para la PAU de Murcia: 12 temas con reels, simuladores, ejemplos y exámenes resueltos.', None, '\n'.join(P))


# ---------- PAU ----------
def examenes(G, g):
    P = ['<div class="sh"><span class="badge" aria-hidden="true">★</span><div><p class="kick">Repasar y examinarse</p><h1>PAU de Murcia 2025 resueltas</h1></div></div>',
         '<p class="obj"><b>Cómo es el examen</b>Cuatro cuestiones (una por bloque: álgebra, análisis, geometría y probabilidad) de 2,5 puntos cada una. En cada cuestión eliges la opción A o la B. Tiempo: 90 minutos.</p>',
         '<p class="aviso">Los enunciados están <b>redactados con nuestras palabras</b> conservando todos los datos. Las soluciones son propias y cada resultado está comprobado con Python (SymPy). '
         'Consulta siempre el examen original: ' + ' · '.join(f'<a href="{u}" rel="noopener" target="_blank">{g.esc(n)}</a>' for n, u in FUENTES) + '.</p>',
         '<nav class="secnav">' + ''.join(f'<a href="#{ex["id"]}">{g.esc(ex["nombre"])}</a>' for ex in EXAMENES) + '</nav>']
    for ex in EXAMENES:
        P.append(f'<h2 id="{ex["id"]}">{g.esc(ex["nombre"])}</h2>')
        if ex.get('nota'):
            P.append(f'<p class="muted">{ex["nota"]}</p>')
        for q in ex['q']:
            P.append(f'<div class="prob" id="{ex["id"]}-{q["id"]}"><div class="enun"><p class="et">Cuestión {q["id"]} · {g.esc(q["t"])} · tema{"s" if "," in q["temas"] else ""} {q["temas"]}</p>{q["enun"]}</div>'
                     f'<details class="paso"><summary>✓ Ver la solución paso a paso</summary><div class="inner">{q["sol"]}</div></details></div>')
    return concha(G, g, 'PAU resueltas', f'Exámenes PAU de Matemáticas II de la Región de Murcia (2025, ordinaria y extraordinaria) resueltos paso a paso.', 'PAU resueltas', '\n'.join(P))


# ---------- chuleta ----------
CHULETA = [
    ('Matrices y determinantes', [r'\((AB)_{ij}=\text{fila } i \text{ de } A\cdot\text{columna } j \text{ de } B\); en general \(AB\neq BA\)',
                                  r'\((AB)^t=B^tA^t\quad (AB)^{-1}=B^{-1}A^{-1}\)',
                                  r'\(\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc\); 3 × 3: Sarrus o adjuntos',
                                  r'\(|AB|=|A||B|\quad |kA|=k^n|A|\quad |A^t|=|A|\quad |A^{-1}|=1/|A|\)',
                                  r'\(A^{-1}=\frac{1}{|A|}(\operatorname{Adj}A)^t\) si \(|A|\neq0\)',
                                  r'Ecuaciones matriciales: \(AX=B\Rightarrow X=A^{-1}B\); \(XA=B\Rightarrow X=BA^{-1}\)']),
    ('Sistemas', [r'Rouché: \(\operatorname{rg}A=\operatorname{rg}A^*=n\) SCD; \(=\,<n\) SCI; \(\operatorname{rg}A\neq\operatorname{rg}A^*\) SI',
                  r'Cramer: \(x_i=\frac{|A_i|}{|A|}\) (columna \(i\) cambiada por los términos independientes)',
                  r'Con parámetro: resuelve \(|A|=0\) y estudia aparte cada valor']),
    ('Vectores, rectas y planos', [r'\(\vec u\cdot\vec v=|\vec u||\vec v|\cos\alpha=u_1v_1+u_2v_2+u_3v_3\)',
                                   r'\(|\vec u\times\vec v|\) = área del paralelogramo; triángulo: la mitad',
                                   r'\(|[\vec u,\vec v,\vec w]|\) = volumen del paralelepípedo; tetraedro: \(\frac16\)',
                                   r'Recta: \(P+\lambda\vec v\); plano: \(Ax+By+Cz+D=0\), normal \((A,B,C)\)',
                                   r'Rectas: \(\det(\vec u,\vec v,\vec{PQ})\neq0\) se cruzan; \(=0\) coplanarias',
                                   r'\(d(P,\pi)=\frac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}}\qquad d(r,s)=\frac{|[\vec{PQ},\vec u,\vec v]|}{|\vec u\times\vec v|}\)',
                                   r'Simétrico: \(P\'=2M-P\) con \(M\) la proyección',
                                   r'Ángulo recta-plano: \(\operatorname{sen}\alpha=\frac{|\vec v\cdot\vec n|}{|\vec v||\vec n|}\)']),
    ('Límites y derivadas', [r'\(\lim\frac{f}{g}=\lim\frac{f\'}{g\'}\) (L’Hôpital, solo en \(\frac00\) o \(\frac\infty\infty\))',
                             r'\(1^\infty\): \(\lim f^g=e^{\lim (f-1)g}\)',
                             r'Continua en \(a\): \(\lim_{x\to a^-}f=\lim_{x\to a^+}f=f(a)\)',
                             r'Tangente: \(y-f(a)=f\'(a)(x-a)\)',
                             r'\((x^n)\'=nx^{n-1}\quad(e^u)\'=u\'e^u\quad(\ln u)\'=\frac{u\'}{u}\quad(\operatorname{sen}u)\'=u\'\cos u\quad(\operatorname{tg}u)\'=\frac{u\'}{\cos^2u}\)',
                             r'Producto \((fg)\'=f\'g+fg\'\); cociente \(\left(\frac fg\right)\'=\frac{f\'g-fg\'}{g^2}\); cadena \((f\circ g)\'=f\'(g)\,g\'\)',
                             r'Máximo: \(f\'=0,\ f\'\'<0\); mínimo: \(f\'=0,\ f\'\'>0\)',
                             r'Bolzano: \(f\) continua en \([a,b]\) y \(f(a)f(b)<0\Rightarrow\exists c:\ f(c)=0\)']),
    ('Integrales', [r'Por partes: \(\int u\,dv=uv-\int v\,du\)',
                    r'Racionales: divide si hace falta y descompón en fracciones simples',
                    r'\(\int\frac{u\'}{u}=\ln|u|\quad\int u\'e^u=e^u\quad\int u\'\cos u=\operatorname{sen}u\quad\int\operatorname{tg}x=-\ln|\cos x|\)',
                    r'Barrow: \(\int_a^bf=F(b)-F(a)\)',
                    r'Área: busca los cortes y suma \(\left|\int\right|\) de cada trozo; entre curvas \(\int|f-g|\)']),
    ('Probabilidad', [r'\(P(A\cup B)=P(A)+P(B)-P(A\cap B)\quad P(\bar A)=1-P(A)\)',
                      r'\(P(A|B)=\frac{P(A\cap B)}{P(B)}\); independientes: \(P(A\cap B)=P(A)P(B)\)',
                      r'Total: \(P(B)=\sum P(A_i)P(B|A_i)\); Bayes: \(P(A_k|B)=\frac{P(A_k)P(B|A_k)}{P(B)}\)',
                      r'Binomial: \(P(X=k)=\binom nk p^k(1-p)^{n-k}\), \(\mu=np\), \(\sigma=\sqrt{np(1-p)}\)',
                      r'Normal: \(Z=\frac{X-\mu}{\sigma}\); \(P(Z\le-a)=1-P(Z\le a)\)',
                      r'Aproximación: \(np\ge5\), \(n(1-p)\ge5\); corrección \(\pm0{,}5\)']),
]

CHULETA = [(t, [i.replace("\\'", "'") for i in items]) for t, items in CHULETA]


def chuleta(G, g):
    P = ['<div class="sh"><span class="badge" aria-hidden="true">✎</span><div><p class="kick">Repasar y examinarse</p><h1>Chuleta y formulario</h1></div></div>',
         '<p class="obj"><b>Para qué</b>Repasar en 10 minutos antes de un examen. Cada línea enlaza con su tema para entenderla. En la PAU no se puede llevar formulario: lo importante es saber de dónde sale cada fórmula.</p>',
         '<p><button type="button" class="btn" data-imprimir>🖨 Imprimir la chuleta</button></p>']
    temas = {'Matrices y determinantes': '01', 'Sistemas': '03', 'Vectores, rectas y planos': '04', 'Límites y derivadas': '07', 'Integrales': '09', 'Probabilidad': '11'}
    for t, items in CHULETA:
        P.append(f'<h2>{g.esc(t)} <small><a href="tema-{temas[t]}.html">→ tema</a></small></h2><div class="min1"><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul></div>')
    return concha(G, g, 'Chuleta', f'Formulario de {G["nombre"]}: matrices, sistemas, geometría, análisis y probabilidad.', 'Chuleta', '\n'.join(P))


# ---------- reels ----------
def reels(G, g):
    V = g.V
    P = ['<div class="sh"><span class="badge" aria-hidden="true">▶</span><div><p class="kick">Repasar</p><h1>Reels de la guía</h1></div></div>',
         '<p class="obj"><b>Cómo funcionan</b>Un vídeo vertical de unos dos minutos por tema, dibujado con código en tu navegador (no se descarga nada). Toca para pausar; con 🔈 se activa la voz en español de tu navegador; también puedes cambiar la velocidad. A mitad de cada reel hay una pregunta.</p>',
         '<div class="reel-chips" id="reels-f" role="group" aria-label="Filtrar por bloque"></div><div class="reels" id="reels"></div>']
    return concha(G, g, 'Reels', f'Reels animados de {G["nombre"]} con voz y preguntas.', 'Reels', '\n'.join(P),
                  f'<script defer src="reels-data.js?v={V}"></script>\n<script defer src="{G["raiz"]}comun/reels.js?v={V}"></script>\n')


# ---------- currículo ----------
def curriculo(G, g):
    cov = cobertura(G)
    P = ['<div class="sh"><span class="badge" aria-hidden="true">☑</span><div><p class="kick">Currículo</p><h1>Qué pide el currículo y dónde está</h1></div></div>',
         f'<p class="obj"><b>De dónde sale</b>De los saberes básicos y las competencias específicas de Matemáticas II del currículo LOMLOE de la Región de Murcia (<a href="{G["decreto_url"]}" rel="noopener" target="_blank">{g.esc(G["decreto"])}</a>). '
         'Están resumidos con nuestras palabras; los códigos A1, B2… son una numeración de esta guía para agruparlos. Para el texto exacto, consulta el BORM.</p>']
    for letra, nom in SENTIDOS:
        P.append(f'<h2>{letra}. {g.esc(nom)}</h2><table class="tabla"><thead><tr><th>Código</th><th>Saber básico</th><th>Dónde se trabaja</th></tr></thead><tbody>')
        for c, txt in SABERES.items():
            if c[0] != letra:
                continue
            donde = ' · '.join(f'<a href="tema-{T["n"]:02d}.html">T{T["n"]}</a>' for T in cov[c]) or '<b>pendiente</b>'
            P.append(f'<tr><td><b>{c}</b></td><td>{g.esc(txt)}</td><td>{donde}</td></tr>')
        P.append('</tbody></table>')
    P.append('<h2>Competencias específicas</h2><table class="tabla"><thead><tr><th>Código</th><th>Competencia</th><th>Partes de la guía que la trabajan</th></tr></thead><tbody>')
    for c, txt in COMPETENCIAS:
        partes = [p for p, l in PARTES_CE.items() if c in l]
        P.append(f'<tr><td><b>{c}</b></td><td>{g.esc(txt)}</td><td>{g.esc(", ".join(partes))}</td></tr>')
    P.append('</tbody></table>')
    return concha(G, g, 'Currículo', f'Saberes básicos de {G["nombre"]} (LOMLOE Murcia) y el tema de la guía donde se trabaja cada uno.', 'Currículo', '\n'.join(P))


# ---------- imprimible ----------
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
    for t, items in CHULETA:
        P.append(f'<h3>{g.esc(t)}</h3><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
    return concha(G, g, 'Imprimible', f'{G["nombre"]} completa en una página para imprimir o guardar en PDF.', 'Imprimible', '\n'.join(P))


PAGINAS = [('index.html', portada), ('examenes.html', examenes), ('chuleta.html', chuleta), ('reels.html', reels),
           ('curriculo.html', curriculo), ('imprimir.html', imprimir)]
