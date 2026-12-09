from svgs import *

TEXTO = r'''<blockquote class="texto"><p>Durante décadas, el Mar Menor fue la postal perfecta del verano murciano: aguas tranquilas, poco profundas y templadas, donde generaciones enteras aprendieron a nadar. Hoy esa imagen convive con otra muy distinta, la de miles de peces muertos en la orilla de Lo Pagán. La laguna no ha enfermado de repente; lleva años recibiendo nitratos de la agricultura intensiva del Campo de Cartagena, aguas residuales y la presión de un urbanismo que la rodeó de cemento.</p>
<p>Se suele decir que el problema es demasiado complejo para resolverlo. Sin embargo, la ciencia lleva tiempo señalando qué hay que hacer: reducir los vertidos en origen, recuperar los humedales que actuaban como filtro y vigilar de forma continua la calidad del agua. Lo que ha faltado no es conocimiento, sino voluntad y coordinación entre administraciones.</p>
<p>En 2022 el Mar Menor se convirtió en el primer ecosistema europeo con personalidad jurídica propia. La ley es un paso simbólico importante, pero los símbolos no oxigenan el agua. Si queremos que nuestros hijos aprendan a nadar en la laguna, habrá que pasar de las palabras a los hechos.</p></blockquote>'''


def figs():
    tipos = [('Analizante (deductiva)', 'tesis → args.', [0], C4), ('Sintetizante (inductiva)', 'args. → tesis', [2], C6), ('Encuadrada', 'tesis → args. → tesis', [0, 2], AC), ('Paralela', 'mismo rango', [], C3)]
    b = ''
    for k, (n, d, pos, c) in enumerate(tipos):
        x = 10 + k * 103
        b += txt(x + 48, 22, n.split(' ')[0], c, 12.5, bold=True) + (txt(x + 48, 38, n.split(' ', 1)[1], MU, 10.5) if ' ' in n else '')
        for j in range(3):
            y = 52 + j * 42
            tesis = j in pos
            b += f'<rect x="{x + 8}" y="{y}" width="80" height="32" rx="6" fill="{c if tesis else LN}" opacity="{.75 if tesis else .35}"/>' + txt(x + 48, y + 21, 'TESIS' if tesis else 'idea', '#fff' if tesis else FG, 11, bold=tesis)
        b += txt(x + 48, 196, d, FG, 10)
    f1 = svg(420, 205, b, 'Cuatro tipos de estructura según dónde aparece la tesis')
    pasos = [('1', 'Lee dos veces y subraya', C3), ('2', 'Idea por párrafo', C6), ('3', 'Jerarquiza y enlaza', AC), ('4', 'Redacta con tus palabras', C4)]
    b = arrow_defs()
    for k, (n, t, c) in enumerate(pasos):
        x = 10 + k * 103
        b += f'<circle cx="{x + 46}" cy="40" r="22" fill="{c}" opacity=".85"/>' + txt(x + 46, 47, n, '#fff', 18, bold=True) + txt(x + 46, 90, t.split(' ', 2)[0] + ' ' + t.split(' ', 2)[1], FG, 12, bold=True) + txt(x + 46, 106, t.split(' ', 2)[2] if t.count(' ') > 1 else '', FG, 12, bold=True)
        if k < 3:
            b += line(x + 72, 40, x + 120, 40, MU, 2, arrow=True)
    b += f'<rect x="20" y="130" width="380" height="60" rx="10" fill="{AC}" opacity=".1" stroke="{AC}"/>' + txt(210, 154, 'Resumen: entre ¼ y ⅓ del original, objetivo,', FG, 12.5, bold=True) + txt(210, 174, 'sin opiniones ni «el autor dice».', FG, 12.5, bold=True)
    f2 = svg(420, 200, b, 'Cuatro pasos para hacer un resumen')
    return [('Estructuras', f1, 'Localiza la tesis: al principio (analizante), al final (sintetizante) o en los dos sitios (encuadrada).'),
            ('Cómo resumir', f2, 'El resumen recoge las ideas principales enlazadas, con palabras propias y sin valoraciones.')]


T = dict(
    n=2, id='comprension', titulo='Comprensión: tema, resumen y estructura', bloque='Comunicación', saberes=['B2'],
    objetivo='Enunciar el tema de un texto, distinguir ideas principales y secundarias, describir su estructura y redactar un resumen objetivo y bien enlazado.',
    flash=[
        'Tema: una frase nominal breve que diga de qué trata y qué enfoque tiene (≈ 10–15 palabras).',
        'Resumen: entre ¼ y ⅓ del texto, en tercera persona, objetivo y con tus palabras.',
        'Estructura externa: párrafos. Interna: partes según el contenido (introducción, desarrollo, conclusión).',
        'Tesis al principio: analizante; al final: sintetizante; en los dos: encuadrada.',
        'Nunca copies frases ni empieces con «el autor dice».',
    ],
    cero=[
        'Comprender un texto es poder contarlo en pocas palabras sin traicionarlo. En la PAU se pide casi siempre el tema, las ideas o el resumen, y la estructura.',
        'El tema es la etiqueta: «La degradación del Mar Menor y la falta de voluntad política para salvarlo». El resumen es la historia contada en pequeño, con las ideas en orden y enlazadas.',
        'La estructura explica cómo se organizan esas ideas: dónde está la opinión principal (la tesis) y cómo la defiende el autor.',
    ],
    fondo=[
        ('Texto de trabajo', TEXTO + '<p class="muted">Texto de elaboración propia para practicar.</p>'),
        ('Tema e ideas', r'''<p>Para el <b>tema</b>, usa un sintagma nominal (sin verbo conjugado) que combine asunto e intención: no basta «el Mar Menor». Para las <b>ideas</b>, busca una principal por párrafo y distingue las secundarias (ejemplos, datos, matices).</p>
<div class="box key"><b>Idea clave</b> Pregúntate: ¿qué quiere que piense el lector cuando acabe? Esa es la tesis.</div>'''),
        ('Resumen y estructura', r'''<p>El resumen se escribe en un solo párrafo, con conectores («sin embargo», «por ello», «en conclusión») que muestren la relación entre las ideas. La estructura se presenta con las líneas o párrafos de cada parte y su contenido.</p>
<div class="box trap"><b>Cuidado</b> No mezcles resumen y opinión: tu valoración va en otra pregunta.</div>'''),
    ],
    reel='l-t2-resumen', sim=('resumen', 'Taller de resumen', 'Escribe tu resumen del texto del Mar Menor: el taller cuenta palabras, calcula la proporción y avisa de los errores típicos.'),
    ejemplos=[
        dict(t='Tema', enun=r'Enuncia el tema del texto sobre el Mar Menor.',
             sol=r'''<p class="sol-ok">La degradación del Mar Menor y la necesidad de pasar de las medidas simbólicas a acciones reales para recuperarlo.</p><p>Sintagma nominal, menciona el asunto (degradación) y el enfoque (crítica a la falta de acción).</p>'''),
        dict(t='Resumen', enun=r'Resume el texto en unas 60 palabras.',
             sol=r'''<p class="sol-ok">El Mar Menor, antes símbolo del veraneo murciano, sufre un deterioro causado durante años por los nitratos agrícolas, los vertidos y el urbanismo. Aunque se presenta como un problema insoluble, los científicos conocen las soluciones; lo que falta es voluntad política. Su reconocimiento como persona jurídica es un gesto positivo, pero insuficiente si no va acompañado de hechos.</p>'''),
        dict(t='Estructura', enun=r'Describe la estructura del texto.',
             sol=r'''<p>Externa: tres párrafos. Interna: 1) planteamiento (párrafo 1): contraste entre el Mar Menor de antes y el actual y causas; 2) desarrollo (párrafo 2): refutación de la idea de que no hay solución; 3) conclusión (párrafo 3): la ley es insuficiente sin acciones.</p><p class="sol-ok">Estructura sintetizante: la tesis (hay que pasar a los hechos) llega al final.</p>'''),
    ],
    test=[
        dict(q='¿Cuál es el mejor enunciado de un tema?', o=[
            ('La necesidad de actuar para recuperar el Mar Menor', True, 'Sintagma nominal con asunto y enfoque.'),
            ('El Mar Menor', False, 'Demasiado general.'),
            ('El autor dice que el Mar Menor está mal', False, 'Lleva verbo y no da el enfoque.'),
            ('Me parece que hay que salvarlo', False, 'Es una opinión.')]),
        dict(q='Si la tesis aparece al principio y al final, la estructura es…', o=[
            ('Encuadrada', True, 'Enmarca los argumentos.'),
            ('Analizante', False, 'Solo al principio.'),
            ('Sintetizante', False, 'Solo al final.'),
            ('Paralela', False, 'No hay tesis destacada.')]),
        dict(q='Un buen resumen…', o=[
            ('Recoge las ideas principales enlazadas y con palabras propias', True, 'Objetivo y breve.'),
            ('Copia las frases más importantes', False, 'Hay que reformular.'),
            ('Incluye tu opinión', False, 'Debe ser objetivo.'),
            ('Sigue el texto línea a línea', False, 'Debe condensar.')]),
        dict(q='La estructura externa de un texto es…', o=[
            ('Su división visible en párrafos', True, 'La interna es la de las ideas.'),
            ('Su tema', False, 'No.'),
            ('El orden de los argumentos', False, 'Eso es la interna.'),
            ('Su tipología', False, 'No.')]),
    ],
    trucos=['Para el tema, termina la frase «Este texto trata de…» y quédate con lo que sigue.', 'Cuenta las palabras del resumen: mejor 60 bien elegidas que 150.', 'Marca con corchetes en el texto las partes antes de escribir la estructura.'],
    errores=['Tema demasiado general o demasiado concreto.', 'Resumen que copia frases o que opina.', 'Confundir estructura con resumen párrafo a párrafo.'],
    videos=[('SsrRWYWmItQ', 'Cómo encontrar el tema de un texto', 'lengualdia'),
            ('WIcJuvVSWHo', 'Cómo hacer un resumen: comentario de texto', 'LenGuay')],
    mas=r'''<p>Practica con columnas de opinión de periódicos de la Región: elige una a la semana, escribe su tema en una línea y su resumen en cinco. En un mes notarás la diferencia.</p>''',
)
