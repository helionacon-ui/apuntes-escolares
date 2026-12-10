from svgs import *
from ._fig import tabla


def figs():
    b = ''
    tipos = [('Relieve', 'la tinta en lo que sobresale', AC, [(0, 1), (1, 0), (2, 1), (3, 0), (4, 1)]), ('Hueco', 'la tinta dentro de los surcos', C2, [(0, 0), (1, 1), (2, 0), (3, 1), (4, 0)]),
             ('Plano', 'zonas que aceptan o rechazan la tinta', C3, [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)])]
    for j, (n, d, c, perf) in enumerate(tipos):
        y = 20 + j * 66
        b += txt(12, y + 18, n, c, 13, 'start', True) + txt(12, y + 36, d, MU, 11, 'start')
        for i, alto in perf:
            h = 26 if alto else 14
            b += f'<rect x="{220 + i * 36}" y="{y + 30 - h}" width="36" height="{h}" fill="{MU}" fill-opacity=".35" stroke="{MU}"/>'
            if (n == 'Relieve' and alto) or (n == 'Hueco' and not alto):
                b += f'<rect x="{220 + i * 36}" y="{y + 30 - h - (4 if n == "Relieve" else -h + 8)}" width="36" height="5" fill="{c}"/>'
        if n == 'Plano':
            b += f'<rect x="220" y="{y + 12}" width="72" height="5" fill="{c}"/><rect x="328" y="{y + 12}" width="36" height="5" fill="{c}"/>'
    f1 = svg(420, 220, b, 'Tipos de grabado según dónde queda la tinta')
    rows = [('Matriz', 'plancha que se talla o prepara', AC), ('Estampa', 'cada copia en papel', C2), ('Tirada', 'número total de copias, numeradas (3/20)', C3),
            ('Prueba de artista', 'copias de prueba, marcadas P/A', C4), ('Imagen invertida', 'la estampa sale como en un espejo', C5), ('Collage', 'composición con materiales pegados', C6)]
    f2 = tabla(rows, x2=140, size=12, label='Vocabulario de la estampación')
    return [('Tipos de grabado', f1, 'Linóleo y madera: relieve. Metal: hueco. Serigrafía y litografía: plano o permeable.'),
            ('Vocabulario', f2, 'La estampación permite obtener muchas copias de una misma imagen.')]


T = dict(
    n=4, id='estampacion', titulo='Estampación, grabado y técnicas mixtas', bloque='Técnicas y volumen', saberes=['B2'],
    objetivo='Distinguir los procedimientos de estampación (relieve, hueco, plano y permeable), realizar estampas sencillas con seguridad y experimentar con collage y técnicas mixtas.',
    flash=[
        'Estampar: pasar una imagen de una matriz a un papel.',
        'Relieve (linóleo, madera), hueco (metal), permeable (serigrafía).',
        'La imagen sale invertida: textos al revés en la matriz.',
        'Tirada numerada: 3/20 = copia 3 de 20.',
        'Collage, frottage y estarcido: técnicas experimentales.',
    ],
    cero=[
        'Un sello de caucho ya es una matriz de estampación.',
        'Con una plancha se pueden hacer muchas copias.',
        'Pegar, frotar y recortar también es hacer arte.',
    ],
    fondo=[
        ('Procedimientos', r'''<p>En el <b>grabado en relieve</b> (xilografía en madera, linograbado en linóleo) se quita con gubias lo que debe quedar blanco; se entinta lo que sobresale. En el <b>grabado en hueco</b> (calcografía: aguafuerte, punta seca) la tinta queda en los surcos de una plancha de metal y se estampa con prensa. En la <b>serigrafía</b> la tinta atraviesa una malla. El <b>monotipo</b> da una sola copia.</p>'''),
        ('Estampar', r'''<p>Se entinta la matriz con un rodillo, se coloca el papel y se presiona (con prensa, cuchara o tórculo). Como en un espejo, la estampa sale <b>invertida</b>: los textos se tallan al revés. Cada copia se firma y se numera: 5/30 es la quinta de una tirada de treinta. Goya hizo con grabado series enteras de estampas.</p>'''),
        ('Técnicas experimentales', r'''<p>El <b>collage</b> pega papeles, fotos o telas; los cubistas lo convirtieron en arte. El <b>frottage</b> recoge texturas frotando un lápiz sobre un relieve. El <b>estarcido</b> aplica color a través de una plantilla, base de mucho arte urbano. El <b>ensamblaje</b> combina objetos en tres dimensiones.</p>
<div class="box trap"><b>Cuidado</b> Las gubias cortan mucho: sujeta la plancha con un tope y empuja siempre hacia fuera, lejos de la otra mano.</div>'''),
    ],
    reel='pl4-t4-estampacion', sim=('estampacion', 'Explorador de estampación', 'Elige una técnica de estampación: cómo se hace, cuántas copias da, qué materiales necesita y un dato curioso.'),
    ejemplos=[
        dict(t='Invertir', enun='Quieres estampar la palabra «MURCIA» en linóleo. ¿Cómo la tallas?',
             sol='<p>Al revés, como en un espejo, y quitando el fondo: las letras deben quedar en relieve.</p><p class="sol-ok">Texto invertido.</p>'),
        dict(t='Numeración', enun='¿Qué significa «12/40» escrito a lápiz bajo una estampa?',
             sol='<p>Es la copia número 12 de una tirada de 40.</p><p class="sol-ok">Copia 12 de 40.</p>'),
        dict(t='Clasificar', enun='Clasifica: punta seca, linograbado, serigrafía, xilografía.',
             sol='<p>Relieve: linograbado y xilografía. Hueco: punta seca. Permeable: serigrafía.</p><p class="sol-ok">Tres familias.</p>'),
    ],
    test=[
        dict(q='En el linograbado, la tinta queda…', o=[
            ('en las zonas en relieve', True, 'Lo tallado queda blanco.'),
            ('dentro de los surcos', False, 'Eso en hueco.'),
            ('en una malla', False, 'Serigrafía.'),
            ('en el papel directamente', False, 'No.')]),
        dict(q='La estampa respecto a la matriz sale…', o=[
            ('invertida', True, 'Como un espejo.'),
            ('igual', False, 'No.'),
            ('girada 90°', False, 'No.'),
            ('ampliada', False, 'No.')]),
        dict(q='La técnica que da una sola copia es…', o=[
            ('el monotipo', True, 'Mono = uno.'),
            ('la serigrafía', False, 'Muchas.'),
            ('la xilografía', False, 'Muchas.'),
            ('el linograbado', False, 'Muchas.')]),
        dict(q='El frottage consiste en…', o=[
            ('frotar un lápiz sobre un relieve', True, 'Recoge texturas.'),
            ('pegar papeles', False, 'Collage.'),
            ('pintar con plantilla', False, 'Estarcido.'),
            ('tallar madera', False, 'Xilografía.')]),
    ],
    trucos=['Matriz = espejo.', 'Relieve sobresale; hueco, surco.', 'Numera a lápiz.'],
    errores=['Tallar el texto al derecho.', 'Usar la gubia hacia la mano.', 'Entintar demasiado y emborronar.'],
    videos=[('pv_6DQKldCM', 'Grabado y técnicas de estampación', 'Escuela de Arte Zaragoza')],
    mas=r'''<p>Diseña un ex libris (sello para tus libros) y estámpalo con una plancha de goma EVA o de linóleo.</p>''',
)
