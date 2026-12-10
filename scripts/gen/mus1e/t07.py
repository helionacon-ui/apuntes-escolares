from svgs import *
from ._fig import tabla


def figs():
    rows = [('Época', 'Edad Media (s. V-XV) → Renacimiento (s. XV-XVI)', AC), ('Textura', 'monodia → polifonía (varias voces)', C2), ('Religiosa', 'canto gregoriano · misa y motete polifónicos', C3),
            ('Profana', 'trovadores · madrigal y villancico', C4), ('Instrumentos', 'laúd, fídula, órgano · vihuela, viola, flauta', C5), ('Nombres', 'Alfonso X · Josquin, Palestrina, T. L. de Victoria', C6)]
    f1 = tabla(rows, x2=120, size=12, label='Edad Media y Renacimiento')
    b = ''
    for k, (lab, n, c) in enumerate([('Monodia', 1, AC), ('Organum', 2, C2), ('Polifonía', 3, C4)]):
        x0 = 20 + k * 175
        b += txt(x0 + 75, 22, lab, c, 13.5, 'middle', True)
        for v in range(n):
            pts = ' '.join(f'{x0 + i * 15},{70 + v * 30 - [0, 6, 12, 6, 0, 10, 4, 0, 8, 0][i] + (0 if lab != "Polifonía" else [0, 8, -6][v] * (i % 2))}' for i in range(10))
            b += f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
    f2 = svg(540, 165, b, 'Monodia, organum y polifonía')
    return [('Dos épocas', f1, 'Alfonso X el Sabio, muy unido a Murcia, reunió las Cantigas de Santa María.'),
            ('Texturas', f2, 'En el organum la segunda voz va paralela; en la polifonía cada voz es independiente.')]


T = dict(
    n=7, id='medieval', titulo='Música en la Edad Media y el Renacimiento', bloque='Historia de la música', saberes=['A2', 'A4'],
    objetivo='Reconocer los rasgos del canto gregoriano, la música de los trovadores, las Cantigas de Alfonso X y la polifonía renacentista, y relacionar cada estilo con su contexto.',
    flash=[
        'Canto gregoriano: monódico, a capela, en latín, ritmo libre.',
        'Trovadores: canciones profanas de amor en lenguas romances.',
        'Cantigas de Santa María: Alfonso X, en galaicoportugués.',
        'Polifonía: varias melodías a la vez; nace en la Edad Media.',
        'Renacimiento: polifonía equilibrada (Victoria, Palestrina); madrigal y villancico.',
    ],
    cero=[
        'La música antigua se conserva porque se empezó a escribir.',
        'La Iglesia era el gran centro musical en la Edad Media.',
        'Con el tiempo se pasa de una melodía sola a varias a la vez.',
    ],
    fondo=[
        ('Música medieval', r'''<p>El <b>canto gregoriano</b> es la música de la liturgia cristiana: una sola melodía (<b>monodia</b>), sin instrumentos (<b>a capela</b>), en latín y con un ritmo libre que sigue el texto. Junto a ella existió música <b>profana</b>: los <b>trovadores</b> cantaban el amor cortés en lenguas romances, y los juglares recorrían plazas. En Castilla, <b>Alfonso X el Sabio</b> reunió las <b>Cantigas de Santa María</b>, más de 400 canciones en galaicoportugués con preciosas miniaturas de instrumentos. Alfonso X tuvo una relación especial con Murcia, donde se guardan sus entrañas, en la catedral.</p>'''),
        ('Nace la polifonía', r'''<p>Hacia el siglo IX aparece el <b>organum</b>: a la melodía gregoriana se le añade otra voz paralela. Poco a poco las voces se independizan y nace la <b>polifonía</b> (escuela de Notre Dame de París, siglos XII-XIII). Se perfecciona la escritura musical: el monje Guido d’Arezzo dio nombre a las notas a partir de un himno a san Juan.</p>'''),
        ('El Renacimiento', r'''<p>En los siglos XV y XVI la polifonía alcanza el equilibrio: voces que imitan unas a otras y un texto que se entiende. Música religiosa: <b>misa</b> y <b>motete</b> (Josquin des Prez, Palestrina, el español <b>Tomás Luis de Victoria</b>). Música profana: <b>madrigal</b> italiano y <b>villancico</b> español (Juan del Encina). Instrumentos: <b>vihuela</b> (Luis de Milán), órgano (Antonio de Cabezón), flautas y violas.</p>
<div class="box"><b>Escucha</b> Busca en la biblioteca o en la radio pública grabaciones de las Cantigas: muchas suenan con flautas, laúdes y percusión.</div>'''),
    ],
    reel='mu1-t7-medieval', sim=('organum', 'De la monodia a la polifonía', 'Escucha la misma melodía sola, con una voz paralela (organum) y con una segunda voz independiente.'),
    ejemplos=[
        dict(t='Rasgos', enun='Escuchas una melodía en latín, cantada por voces masculinas al unísono, sin instrumentos. ¿Qué es?',
             sol='<p>Monodia, a capela y en latín.</p><p class="sol-ok">Canto gregoriano.</p>'),
        dict(t='Comparar', enun='Diferencia entre una cantiga y un motete renacentista.',
             sol='<p>Época, lengua, textura.</p><p class="sol-ok">La cantiga es medieval, en galaicoportugués, monódica y con instrumentos; el motete es renacentista, en latín y polifónico.</p>'),
        dict(t='Nombres', enun='¿Qué tienen en común Victoria y Palestrina?',
             sol='<p>Época y género.</p><p class="sol-ok">Son compositores de polifonía religiosa del Renacimiento (siglo XVI).</p>'),
    ],
    test=[
        dict(q='El canto gregoriano es…', o=[
            ('monódico y a capela', True, 'Una melodía sin instrumentos.'),
            ('polifónico con orquesta', False, 'No.'),
            ('profano', False, 'Es religioso.'),
            ('en castellano', False, 'En latín.')]),
        dict(q='Las Cantigas de Santa María se deben a…', o=[
            ('Alfonso X el Sabio', True, 'Siglo XIII.'),
            ('Bach', False, 'Barroco.'),
            ('Juan del Encina', False, 'Renacimiento.'),
            ('Mozart', False, 'Clasicismo.')]),
        dict(q='La polifonía es…', o=[
            ('varias melodías sonando a la vez', True, 'Muchas voces.'),
            ('una sola melodía', False, 'Eso es monodia.'),
            ('música sin texto', False, 'No.'),
            ('un instrumento', False, 'No.')]),
        dict(q='Instrumento típico del Renacimiento español:', o=[
            ('la vihuela', True, 'Antecesora de la guitarra.'),
            ('el saxofón', False, 'Siglo XIX.'),
            ('el piano', False, 'Siglo XVIII.'),
            ('la guitarra eléctrica', False, 'Siglo XX.')]),
    ],
    trucos=['Gregoriano: una voz, latín, sin instrumentos.', 'Medieval → monodia; Renacimiento → polifonía.', 'Victoria: el gran polifonista español.'],
    errores=['Pensar que en la Edad Media no había música profana.', 'Confundir monodia y polifonía.', 'Situar a Victoria en el Barroco.'],
    videos=[('y_1uu1q4L8k', 'La historia de la música: de la Edad Media al Renacimiento', 'AlOído')],
    mas=r'''<p>Busca una miniatura de las Cantigas con músicos e identifica los instrumentos que tocan. ¿A qué instrumentos actuales se parecen?</p>''',
)
