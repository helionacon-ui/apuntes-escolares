from svgs import *
from ._fig import caja
import math


def figs():
    b = ''
    pasos = [('1 Catalogación', ['título, autor', 'cronología, estilo'], AC), ('2 Análisis formal', ['materiales, técnica', 'composición, luz'], C2),
             ('3 Significado', ['tema, iconografía', 'función'], C3), ('4 Contexto', ['época, cliente', 'influencias'], C4)]
    for k, (t, l, c) in enumerate(pasos):
        x = 10 + k * 128
        b += caja(x, 20, 112, 70, t, l, c, 11)
        if k < 3:
            b += line(x + 113, 55, x + 127, 55, MU, 1.6, arrow=True)
    b += txt(260, 118, 'Siempre terminar con una valoración: importancia, novedad, influencia posterior', MU, 11)
    f1 = svg(520, 132, arrow_defs() + b, 'Los cuatro pasos del comentario de una obra de arte')
    # arco de medio punto con sus partes
    cx, cy, r1, r2 = 220, 170, 90, 120
    b = ''
    n = 9
    for i in range(n):
        a0, a1 = math.pi * i / n, math.pi * (i + 1) / n
        p = [(cx + r1 * math.cos(a0), cy - r1 * math.sin(a0)), (cx + r2 * math.cos(a0), cy - r2 * math.sin(a0)),
             (cx + r2 * math.cos(a1), cy - r2 * math.sin(a1)), (cx + r1 * math.cos(a1), cy - r1 * math.sin(a1))]
        c = C4 if i == n // 2 else (C3 if i in (0, n - 1) else AC)
        b += '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in p) + f'" fill="{c}" opacity=".22" stroke="{c}"/>'
    b += f'<rect x="{cx - r2}" y="{cy}" width="{r2 - r1}" height="60" fill="{MU}" opacity=".18" stroke="{MU}"/><rect x="{cx + r1}" y="{cy}" width="{r2 - r1}" height="60" fill="{MU}" opacity=".18" stroke="{MU}"/>'
    b += line(cx - r1, cy + 18, cx + r1, cy + 18, FG, 1.2, '4 3') + txt(cx, cy + 34, 'luz', FG, 11.5)
    b += line(cx, cy, cx, cy - r1, FG, 1.2, '4 3') + txt(cx + 8, cy - 40, 'flecha', FG, 11.5, 'start')
    b += txt(cx, cy - r2 - 8, 'clave', C4, 12, 'middle', True) + txt(cx - r2 - 6, cy - 14, 'salmer', C3, 12, 'end', True)
    b += txt(cx + 150, cy - 90, 'dovelas', AC, 12, 'start', True) + line(cx + 148, cy - 94, cx + 88, cy - 76, AC, 1)
    b += txt(cx - r2 - 6, cy + 34, 'pilar o', MU, 11, 'end') + txt(cx - r2 - 6, cy + 48, 'estribo', MU, 11, 'end')
    b += txt(cx + 150, cy - 10, 'intradós: cara interior', MU, 11, 'start') + txt(cx + 150, cy + 6, 'extradós: cara exterior', MU, 11, 'start')
    f2 = svg(560, 245, b, 'Partes de un arco de medio punto')
    return [('El método del comentario', f1, 'En la PAU cada lámina se comenta con este orden: identificar, analizar, interpretar y situar en su época.'),
            ('Vocabulario básico: el arco', f2, 'El arco reparte el peso hacia los apoyos. Las piezas en cuña se llaman dovelas; la central, clave.')]


T = dict(
    n=1, id='lenguaje', titulo='El lenguaje del arte y el comentario de obras', bloque='El lenguaje del arte', saberes=['A1', 'A2', 'C1'],
    objetivo='Definir qué es el arte y cómo ha cambiado su función, dominar el vocabulario básico de la arquitectura, la escultura y la pintura, y aplicar un método ordenado para comentar cualquier obra.',
    flash=[
        'El arte es una forma de comunicación: cada obra tiene forma (cómo es), significado (qué cuenta) y función (para qué se hizo).',
        'Arquitectura: planta, alzado, sección; elementos sustentantes (muro, columna, pilar) y sustentados (dintel, arco, bóveda, cúpula).',
        'Escultura: exenta o en relieve (alto, medio, bajo); técnicas de talla, modelado y fundición; materiales y policromía.',
        'Pintura: soporte (muro, tabla, lienzo), técnica (fresco, temple, óleo), dibujo y color, luz, composición y perspectiva.',
        'Comentario: catalogación → análisis formal → significado e iconografía → contexto y función → valoración.',
    ],
    cero=[
        'Mirar una obra de arte es como leer un texto: tiene un vocabulario y una gramática que se aprenden.',
        'Antes de opinar, describe: qué es, de qué está hecho, cómo está organizado.',
        'Después, explica por qué es así: quién lo encargó, para qué y en qué época.',
    ],
    fondo=[
        ('Qué es el arte y para qué sirve', r'''<p>Llamamos <b>arte</b> a las creaciones humanas que buscan comunicar ideas, emociones o creencias por medios estéticos. Su <b>función</b> ha cambiado con el tiempo: <b>religiosa</b> (templos, imágenes de culto), <b>política</b> o propagandística (arcos de triunfo, retratos reales), <b>conmemorativa</b>, <b>decorativa</b>, <b>didáctica</b> (los relieves románicos enseñaban la Biblia a quien no sabía leer) y, desde el siglo XIX, <b>expresiva y autónoma</b> («el arte por el arte»). También ha cambiado la figura del <b>artista</b>: artesano anónimo en la Edad Media, creador reconocido desde el Renacimiento, genio independiente en el Romanticismo; y la del <b>cliente</b>: la Iglesia, los reyes y nobles (<b>mecenazgo</b>), las academias, la burguesía y el mercado del arte, los museos y el Estado.</p>'''),
        ('El vocabulario de la arquitectura', r'''<p>La arquitectura se representa con la <b>planta</b> (corte horizontal), el <b>alzado</b> (vista de una fachada) y la <b>sección</b> (corte vertical). Hay <b>elementos sustentantes</b>, que reciben el peso (muro, columna, pilar, contrafuerte), y <b>sustentados</b>, que cubren (dintel, arco, bóveda, cúpula). El <b>sistema adintelado</b> usa vigas horizontales sobre soportes (templo griego); el <b>abovedado</b>, arcos y bóvedas que reparten el peso y producen <b>empujes laterales</b> que hay que contrarrestar. Tipos de arco: de medio punto, de herradura, apuntado, lobulado, peraltado. Tipos de bóveda: de cañón, de arista, de crucería, y la <b>cúpula</b>, a menudo sobre <b>pechinas</b> o trompas. En la columna clásica se distinguen <b>basa</b>, <b>fuste</b> y <b>capitel</b>, y sobre ella el <b>entablamento</b> (arquitrabe, friso y cornisa).</p>'''),
        ('Escultura y pintura', r'''<p>La <b>escultura</b> puede ser <b>exenta</b> (de bulto redondo, se rodea) o en <b>relieve</b> (alto, medio o bajo, según cuánto sobresale del fondo). Se hace por <b>talla</b> (quitando material: piedra, madera), <b>modelado</b> (añadiendo: barro, cera) o <b>fundición</b> (vaciado en bronce a partir de un molde). Se analizan el <b>canon</b> (proporciones), el movimiento, la expresión, el tratamiento de la superficie y la <b>policromía</b> (la imaginería española en madera policromada). En la <b>pintura</b> se distinguen el <b>soporte</b> (muro, tabla, lienzo), la <b>técnica</b>: <b>fresco</b> (pigmentos sobre el mortero húmedo), <b>temple</b> (pigmento con huevo o cola), <b>óleo</b> (con aceite, secado lento, permite veladuras); y los valores plásticos: predominio del <b>dibujo</b> o del <b>color</b>, la <b>luz</b> (homogénea, tenebrista, natural), la <b>composición</b> (simétrica, triangular, en diagonal) y la <b>perspectiva</b> (lineal, aérea).</p>'''),
        ('Cómo se comenta una obra en la PAU', r'''<p><b>1. Catalogación</b>: título, autor (o escuela), cronología aproximada, estilo, localización actual. <b>2. Análisis formal</b>: materiales y técnica; en arquitectura, planta, alzado, elementos constructivos y decorativos; en escultura y pintura, composición, línea y color, luz, volumen, movimiento, expresión. <b>3. Significado</b>: tema e <b>iconografía</b> (qué representa y cómo se reconoce: los atributos de los santos, los símbolos), mensaje. <b>4. Contexto y función</b>: época, cliente, para qué se hizo, relación con otras obras del autor y del estilo. <b>5. Valoración</b>: qué aporta y qué influencia tuvo. Usa siempre vocabulario técnico y relaciona lo que <i>ves</i> con lo que <i>sabes</i>.</p>
<div class="box trap"><b>Cuidado</b> En la PAU no basta con describir: cada rasgo formal debe explicarse con el estilo y la época.</div>'''),
    ],
    reel='a-t1-lenguaje', sim=('comenta', 'Ordena el comentario', 'Ve eligiendo, de las frases que aparecen, la que corresponde al siguiente paso del comentario: catalogación, análisis formal, significado, contexto y valoración.'),
    ejemplos=[
        dict(t='Sustentante o sustentado', enun=r'''<p>Clasifica: columna, bóveda, muro, dintel, contrafuerte, cúpula, pilar, arco.</p>''',
             sol=r'''<p><b>Sustentantes</b> (reciben y transmiten el peso al suelo): columna, muro, contrafuerte, pilar. <b>Sustentados</b> (cubren un espacio y descargan sobre los anteriores): bóveda, dintel, cúpula, arco. El arco y la bóveda producen además <b>empujes laterales</b>, que se contrarrestan con muros gruesos o contrafuertes.</p>'''),
        dict(t='Técnicas pictóricas', enun=r'''<p>¿Por qué el óleo permitió a los pintores flamencos del siglo XV un detalle y una luminosidad nuevos frente al temple?</p>''',
             sol=r'''<p>El óleo usa aceite como aglutinante: <b>seca lentamente</b>, lo que permite corregir y fundir los tonos, y se aplica en <b>veladuras</b> (capas finas y transparentes) que dejan pasar la luz y dan profundidad y brillo al color. El temple seca muy deprisa y es más opaco. Por eso Van Eyck y otros flamencos lograron calidades de texturas (telas, metales, piel) y un detalle minucioso. Desde el siglo XVI el óleo sobre <b>lienzo</b> se generaliza en Venecia y en toda Europa.</p>'''),
        dict(t='Catalogar', enun=r'''<p>Escribe la ficha de catalogación del Teatro Romano de Cartagena.</p>''',
             sol=r'''<p><b>Obra</b>: Teatro Romano de Carthago Nova. <b>Cronología</b>: época de Augusto, finales del siglo I a. C. <b>Estilo</b>: arquitectura romana imperial. <b>Localización</b>: Cartagena, en la ladera del cerro de la Concepción; redescubierto en las excavaciones iniciadas en 1988 y abierto al público con el museo de Rafael Moneo (2008). <b>Función</b>: espectáculos teatrales y propaganda de la dinastía imperial (inscripciones dedicadas a los nietos de Augusto, Cayo y Lucio César).</p>'''),
    ],
    test=[
        dict(q='La talla es una técnica escultórica que…', o=[
            ('Quita material a un bloque', True, 'Piedra o madera.'),
            ('Añade material blando', False, 'Es el modelado.'),
            ('Vierte metal en un molde', False, 'Es la fundición.'),
            ('Pinta la superficie', False, 'Es la policromía.')]),
        dict(q='La pieza central de un arco se llama…', o=[
            ('Clave', True, 'Cierra el arco.'),
            ('Salmer', False, 'Es la primera dovela.'),
            ('Imposta', False, 'Es la moldura donde arranca.'),
            ('Flecha', False, 'Es la altura del arco.')]),
        dict(q='En el fresco, los pigmentos se aplican…', o=[
            ('Sobre el mortero húmedo', True, 'Al secar quedan fijados.'),
            ('Mezclados con aceite', False, 'Es el óleo.'),
            ('Mezclados con huevo', False, 'Es el temple.'),
            ('Sobre lienzo', False, 'No.')]),
        dict(q='La iconografía estudia…', o=[
            ('Los temas y símbolos representados', True, 'Qué significa lo que vemos.'),
            ('Los materiales', False, 'Es el análisis técnico.'),
            ('La cronología', False, 'Es la catalogación.'),
            ('El precio de las obras', False, 'No.')]),
    ],
    trucos=['Usa siempre el mismo orden en todas las láminas: no olvidarás nada.', 'Un rasgo formal + su explicación histórica = un punto ganado.', 'Aprende 10 términos por estilo y úsalos.'],
    errores=['Describir sin explicar.', 'Confundir alzado (fachada) y sección (corte).', 'Poner fechas exactas inventadas: mejor una aproximación correcta («hacia 1500»).'],
    videos=[('_STjmr5_3Aw', 'Cómo hacer un comentario de historia del arte', 'Pedro Menchén')],
    mas=r'''<p>El <a href="https://www.museodelprado.es/coleccion/obras-de-arte" rel="noopener" target="_blank">buscador de obras del Museo del Prado</a> tiene fichas con imagen ampliable y comentario. Elige una pintura y escribe su catalogación y su análisis formal siguiendo los pasos del tema.</p>''',
)
