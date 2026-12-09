from svgs import *


def seg(x, y, partes):
    b, cx = '', x
    for p, tipo in partes:
        c = {'lex': AC, 'pre': C4, 'suf': C6, 'inf': C3, 'int': MU}[tipo]
        w = 13 * len(p) + 14
        b += f'<rect x="{cx}" y="{y}" width="{w}" height="30" rx="6" fill="{c}" opacity=".18" stroke="{c}"/>' + txt(cx + w / 2, y + 21, p, c, 15, bold=True)
        cx += w + 4
    return b


def figs():
    b = seg(10, 14, [('in', 'pre'), ('mort', 'lex'), ('al', 'suf'), ('idad', 'suf')]) + txt(410, 34, 'derivada', FG, 13, 'end', True)
    b += seg(10, 64, [('saca', 'lex'), ('corch', 'lex'), ('o', 'inf'), ('s', 'inf')]) + txt(410, 84, 'compuesta', FG, 13, 'end', True)
    b += seg(10, 114, [('en', 'pre'), ('trist', 'lex'), ('ec', 'suf'), ('er', 'inf')]) + txt(410, 134, 'parasintética', FG, 13, 'end', True)
    b += seg(10, 164, [('pesc', 'lex'), ('a', 'int'), ('dor', 'suf'), ('a', 'inf')]) + txt(410, 184, 'derivada (con interfijo)', FG, 12, 'end', True)
    ley = [('lexema', AC), ('prefijo', C4), ('sufijo', C6), ('flexivo', C3), ('interfijo', MU)]
    for k, (n, c) in enumerate(ley):
        b += f'<rect x="{12 + k * 82}" y="212" width="12" height="12" fill="{c}" opacity=".6"/>' + txt(28 + k * 82, 222, n, FG, 11, 'start')
    f1 = svg(420, 232, b, 'Segmentación en morfemas de cuatro palabras con su procedimiento de formación')
    rel = [('Sinonimia', 'afortunado / dichoso', C6), ('Antonimia', 'alegre / triste · vivo / muerto', C4), ('Polisemia', 'banco (asiento, entidad): un origen', AC), ('Homonimia', 'vino (bebida) / vino (de venir)', C3), ('Hiperonimia', 'flor → rosa, clavel, azahar', C5), ('Connotación', 'zorro: «astuto»; rata: «tacaño»', C2)]
    b = ''
    for k, (n, e, c) in enumerate(rel):
        y = 8 + k * 36
        b += f'<rect x="8" y="{y}" width="404" height="30" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(18, y + 20, n, c, 13, 'start', True) + txt(130, y + 20, e, FG, 12.5, 'start')
    f2 = svg(420, 225, b, 'Relaciones de significado entre palabras con ejemplos')
    return [('Morfemas', f1, 'Derivada: lexema y afijos. Compuesta: dos o más lexemas. Parasintética: prefijo y sufijo a la vez (no existe «entriste» ni «tristecer»).'),
            ('Relaciones semánticas', f2, 'Polisemia: un solo origen y varios sentidos. Homonimia: palabras distintas que coinciden en la forma.')]


T = dict(
    n=5, id='lexico', titulo='El léxico: formación de palabras y significado', bloque='Reflexión sobre la lengua', saberes=['D2', 'D3'],
    objetivo='Segmentar palabras en morfemas, explicar su procedimiento de formación, reconocer las relaciones semánticas y definir palabras con precisión según su contexto.',
    flash=[
        'Lexema (raíz con significado) + morfemas: flexivos (género, número, persona) y derivativos (prefijos, sufijos, interfijos).',
        'Derivación: lexema + afijos (mar-ino). Composición: dos lexemas (sacacorchos). Parasíntesis: prefijo + sufijo a la vez (en-trist-ecer) o composición + derivación (siete-mes-ino).',
        'Otros: siglas (ONU), acrónimos (ovni), acortamientos (bici), préstamos (wifi), calcos (rascacielos).',
        'Denotación: significado objetivo. Connotación: valores añadidos.',
        'Definir en contexto: misma categoría que la palabra (verbo → infinitivo), sin usar la palabra ni su familia.',
    ],
    cero=[
        'Las palabras se pueden desmontar como piezas de LEGO: «panaderas» = pan + -ad- + -er- + -a + -s. Cada pieza aporta algo.',
        'Con esas piezas el español fabrica palabras nuevas todo el tiempo: «tuitear», «influencer», «bocadillería». Conocer los procedimientos te ayuda a entender palabras que nunca habías visto.',
        'En la PAU suelen pedir dos cosas: analizar cómo está formada una palabra y explicar el significado de otra tal como aparece en el texto.',
    ],
    fondo=[
        ('Análisis de la estructura', r'''<p>Separa primero los morfemas flexivos del final (género y número, o persona, tiempo y modo en el verbo), localiza el lexema buscando la familia léxica y después los derivativos. Indica si los sufijos son <b>apreciativos</b> (diminutivos, aumentativos, despectivos: «casica», «cochazo») o <b>no apreciativos</b> (cambian el significado o la categoría: «lavadora»).</p>'''),
        ('Procedimientos de formación', r'''<ul><li><b>Derivación</b>: «re-hacer», «nacion-al».</li><li><b>Composición</b>: propia (girasol), sintagmática (ojo de buey), con elementos cultos (termómetro, biología).</li><li><b>Parasíntesis</b>: «a-terr-izar», «en-roj-ecer», «quince-añ-ero».</li><li><b>Acronimia, siglas, acortamiento, préstamo y calco</b>.</li></ul>
<div class="box trap"><b>Cuidado</b> Para que sea parasintética no puede existir la palabra con solo el prefijo ni con solo el sufijo.</div>'''),
        ('Significado y definición', r'''<p>Para definir una palabra del texto: sinónimo o perífrasis de la misma categoría, adaptado al contexto. «Desfachatez»: <i>falta de vergüenza, descaro</i>. «Erraba» (de errar, «vagar»): <i>andaba sin rumbo</i>; ojo, no es «se equivocaba» si el contexto habla de caminar.</p>'''),
    ],
    reel='l-t5-palabras', sim=('palabras', 'Desmonta palabras', 'Elige una palabra: verás sus morfemas en colores, su procedimiento de formación y su familia léxica.'),
    ejemplos=[
        dict(t='Segmentar y clasificar', enun=r'Analiza la estructura y el procedimiento de formación de «ribereños», «aterrizaje» y «agridulce».',
             sol=r'''<p>«Ribereños»: riber- (lexema) + -eñ- (sufijo derivativo) + -o (género) + -s (número): <b>derivada</b>. «Aterrizaje»: a- (prefijo) + terr- (lexema) + -iz- (sufijo) + -aje (sufijo): se forma sobre «aterrizar», que es <b>parasintética</b> (no existen «aterra» con ese sentido ni «terrizar»), y después se deriva con -aje. «Agridulce»: agr(i)- + dulce: <b>compuesta</b> con vocal de enlace -i-.</p>'''),
        dict(t='Definir en contexto', enun=r'Define «postal» y «oxigenan» tal como aparecen en el texto del Mar Menor (tema 2).',
             sol=r'''<p>«Postal»: imagen típica y bonita que representa un lugar (sentido figurado de la tarjeta con fotografía). «Oxigenan»: aportan oxígeno; en el texto, de forma figurada, «no resuelven el problema real».</p>'''),
        dict(t='Polisemia u homonimia', enun=r'¿«Cabo» (accidente geográfico) y «cabo» (grado militar) son polisemia u homonimia? ¿Y «haya» (árbol) y «haya» (verbo haber)?',
             sol=r'''<p>«Cabo»: <b>polisemia</b>, ambos vienen del latín <i>caput</i> («cabeza, extremo»). «Haya»: <b>homonimia</b>: el árbol viene de <i>fagea</i> y la forma verbal de <i>habere</i>; coinciden por casualidad.</p>'''),
    ],
    test=[
        dict(q='«Enrojecer» es una palabra…', o=[
            ('Parasintética', True, 'No existen «enrojo» ni «rojecer».'),
            ('Derivada', False, 'Tiene prefijo y sufijo simultáneos.'),
            ('Compuesta', False, 'Solo un lexema.'),
            ('Simple', False, 'Tiene afijos.')]),
        dict(q='«Ovni» es un…', o=[
            ('Acrónimo que se ha lexicalizado', True, 'Objeto volador no identificado.'),
            ('Préstamo', False, 'Se formó en español.'),
            ('Calco', False, 'No traduce palabra a palabra.'),
            ('Acortamiento', False, 'Eso es «bici».')]),
        dict(q='En «casita», «-ita» es un sufijo…', o=[
            ('Apreciativo (diminutivo)', True, 'Aporta tamaño o afecto.'),
            ('Flexivo', False, 'No marca género o número.'),
            ('Interfijo', False, 'Va al final.'),
            ('Prefijo', False, 'Va detrás del lexema.')]),
        dict(q='La definición correcta de «erraba» en «erraba por las calles de noche» es…', o=[
            ('Vagaba sin rumbo', True, 'Mismo tiempo verbal y sentido del contexto.'),
            ('Se equivocaba', False, 'No encaja con el contexto.'),
            ('Errar', False, 'Usa la misma palabra.'),
            ('Error', False, 'Cambia la categoría.')]),
    ],
    trucos=['Busca la familia léxica: mar, marino, marea, marisco… ayuda a encontrar el lexema.', 'Verbo en el texto: defínelo con un verbo en el mismo tiempo.', 'Comprueba la parasíntesis quitando prefijo o sufijo: si ninguna existe, lo es.'],
    errores=['Confundir morfema flexivo con sufijo.', 'Definir con la palabra de la misma familia.', 'Llamar polisemia a cualquier homonimia.'],
    videos=[('CeD0Yf9-ZhA', 'Simple, derivada, compuesta o parasintética', 'AnaProfedeLengua'),
            ('1EWHRCHGmUU', 'Procedimientos de formación de palabras', 'Lengua de taco')],
    mas=r'''<p>El <a href="https://dle.rae.es/" rel="noopener" target="_blank">Diccionario de la lengua española</a> indica la etimología de cada palabra: así sabrás si dos formas iguales son polisemia u homonimia.</p>''',
)
