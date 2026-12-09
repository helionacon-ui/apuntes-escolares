from svgs import *
from ._fig import tabla, eje


def figs():
    abuelos = [('Isabel de Castilla', 'Castilla, Canarias, Indias', C4, 14), ('Fernando de Aragón', 'Aragón, Nápoles, Sicilia, Cerdeña, Navarra', AC, 112),
               ('Maximiliano de Austria', 'Austria, derechos al Imperio', C6, 222), ('María de Borgoña', 'Países Bajos, Franco Condado', C3, 318)]
    b = arrow_defs()
    for n, t, c, x in abuelos:
        b += f'<rect x="{x}" y="8" width="92" height="34" rx="6" fill="{c}" opacity=".12" stroke="{c}"/>' + txt(x + 46, 22, n.split(' de ')[0], c, 11.5, 'middle', True) + txt(x + 46, 36, 'de ' + n.split(' de ')[1], c, 10.5, 'middle')
    b += line(106, 25, 112, 25, MU, 1) + line(314, 25, 318, 25, MU, 1)
    b += f'<rect x="20" y="64" width="180" height="30" rx="6" fill="{MU}" opacity=".1"/>' + txt(110, 84, 'Juana I «la Loca»', FG, 12, 'middle', True)
    b += f'<rect x="228" y="64" width="180" height="30" rx="6" fill="{MU}" opacity=".1"/>' + txt(318, 84, 'Felipe «el Hermoso»', FG, 12, 'middle', True)
    b += line(110, 42, 110, 64, MU, 1.5) + line(318, 42, 318, 64, MU, 1.5) + line(200, 79, 228, 79, MU, 1.5)
    b += line(214, 79, 214, 120, C5, 2, arrow=True)
    b += f'<rect x="110" y="124" width="208" height="34" rx="8" fill="{C5}" opacity=".14" stroke="{C5}"/>' + txt(214, 146, 'Carlos I (V del Imperio)', C5, 13.5, 'middle', True)
    for k, (n, t, c, x) in enumerate(abuelos):
        b += txt(14, 182 + k * 18, '• ' + t, c, 11, 'start')
    f1 = svg(420, 254, b, 'Árbol genealógico de Carlos I y territorios heredados de cada abuelo')
    f2 = eje([(1469, 'boda RRCC', C4, 0), (1479, 'unión dinástica', C4, 1), (1492, 'Granada · Colón', C4, 2), (1521, 'Villalar', AC, 3),
              (1571, 'Lepanto', C6, 0), (1580, 'Portugal', C6, 1), (1609, 'moriscos', C3, 2), (1640, 'Cataluña y Portugal', C3, 3), (1700, 'muere Carlos II', MU, 0)], 1460, 1710,
             label='Línea de tiempo de los Reyes Católicos a Carlos II')
    return [('La herencia de Carlos I', f1, 'Carlos I reunió por herencia cuatro grandes bloques de territorios: de ahí su enorme poder y sus muchos conflictos.'),
            ('Dos siglos de monarquía hispánica', f2, 'Del esplendor del siglo XVI a la crisis del XVII.')]


T = dict(
    n=3, id='monarquia', titulo='Los Reyes Católicos y la Monarquía hispánica de los Austrias', bloque='Edad Moderna', saberes=['A3'],
    objetivo='Explicar la unión dinástica de los Reyes Católicos, la expansión atlántica y la conquista de América, y la Monarquía hispánica de los Austrias en los siglos XVI y XVII.',
    flash=[
        'Isabel y Fernando (boda en 1469): unión dinástica, no unificación; cada reino conserva sus leyes.',
        'Guerra de sucesión castellana (1475-1479) contra Juana «la Beltraneja» y Portugal.',
        '1492: conquista de Granada, expulsión de los judíos, Capitulaciones de Santa Fe y viaje de Colón.',
        'Carlos I (1516-1556): herencia enorme, Comunidades y Germanías, guerras con Francia y protestantes.',
        'Felipe II: Lepanto (1571), unión con Portugal (1580), Armada (1588). Siglo XVII: validos y crisis de 1640.',
    ],
    cero=[
        'Isabel y Fernando no crearon «España» como Estado único: cada reino siguió con sus leyes, monedas y Cortes. Lo que compartían era la monarquía.',
        'En pocos años esa monarquía pasó a gobernar territorios en Europa y en América: fue la mayor potencia del siglo XVI.',
        'Mantener tantos territorios costó guerras casi continuas, y en el siglo XVII llegó la crisis económica, demográfica y política.',
    ],
    fondo=[
        ('Los Reyes Católicos', r'''<p>Al morir Enrique IV (1474), Isabel se proclamó reina; su sobrina Juana, apoyada por Portugal, también reclamaba el trono. La <b>guerra de sucesión castellana</b> terminó con la victoria de Isabel (Tratado de Alcáçovas, 1479). Ese mismo año Fernando heredó Aragón: era una <b>unión dinástica</b>. Reforzaron el poder real con la <b>Santa Hermandad</b>, los corregidores, el control de las órdenes militares y la <b>Inquisición</b> (1478). En 1492 conquistaron Granada y decretaron la expulsión de los judíos. Por las <b>Capitulaciones de Santa Fe</b> (abril de 1492) concedieron a Colón los títulos de almirante, virrey y gobernador de las tierras que descubriera y una parte de las riquezas. En 1512 Fernando incorporó Navarra.</p>'''),
        ('Carlos I y Felipe II', r'''<p><b>Carlos I</b> heredó Castilla y América, la Corona de Aragón con sus posesiones italianas, los Países Bajos y los derechos al Imperio, que obtuvo en 1519. Al principio se enfrentó a la revuelta de las <b>Comunidades</b> de Castilla (derrotadas en Villalar, 1521) y a las <b>Germanías</b> de Valencia y Mallorca. Su política exterior buscó la hegemonía en Europa: guerras con <b>Francia</b> por Italia (victoria de Pavía, 1525), lucha contra los protestantes y contra los turcos. <b>Felipe II</b> gobernó desde Madrid con un sistema de <b>consejos</b>; venció a los turcos en Lepanto (1571), unió Portugal (1580) y fracasó con la Armada contra Inglaterra (1588) y frente a la rebelión de los Países Bajos.</p>'''),
        ('El siglo XVII: crisis', r'''<p>Los «Austrias menores» (Felipe III, Felipe IV, Carlos II) delegaron en <b>validos</b> (Lerma, Olivares). Hubo crisis demográfica (pestes, expulsión de los <b>moriscos</b> en 1609), bancarrotas y guerras. El proyecto de Olivares de repartir los gastos militares (Unión de Armas) provocó las rebeliones de <b>Cataluña y Portugal</b> en 1640; Portugal se independizó. La Paz de Westfalia (1648) y la de los Pirineos (1659) marcaron el fin de la hegemonía española. Carlos II murió sin hijos en 1700.</p>'''),
    ],
    reel='h-t3-monarquia', sim=('herencia', 'La herencia de Carlos I', 'Elige un territorio de la monarquía de Carlos I: el simulador te dice de qué abuelo procedía, cuándo se incorporó y qué conflicto provocó.'),
    ejemplos=[
        dict(t='Pregunta corta', enun=r'''<p>Explica las Capitulaciones de Santa Fe.</p>''',
             sol=r'''<p>Acuerdo firmado en abril de 1492, en Santa Fe (Granada), entre los Reyes Católicos y Cristóbal Colón para financiar su viaje a las Indias por el oeste. Colón recibiría los títulos de <b>almirante</b>, <b>virrey</b> y <b>gobernador</b> de las tierras descubiertas, con carácter hereditario, y la décima parte de las riquezas obtenidas. Las tierras quedaban bajo soberanía de Castilla. Los pleitos colombinos posteriores muestran que la Corona limitó después esos privilegios.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Explica las relaciones entre Francia y la monarquía de Carlos I.</p>''',
             sol=r'''<p>Fueron de rivalidad constante. Francia, rodeada por los territorios de Carlos I, disputó el control de <b>Italia</b> (el Milanesado) y de Borgoña. Hubo varias guerras con <b>Francisco I</b>: en <b>Pavía</b> (1525) el rey francés fue capturado, pero las guerras continuaron; Francia llegó a aliarse con los turcos y con los príncipes protestantes. Los conflictos agotaron la Hacienda castellana.</p>'''),
        dict(t='Concepto', enun=r'''<p>Define unión dinástica.</p>''',
             sol=r'''<p>Unión de varios reinos bajo los mismos monarcas sin fusionar sus instituciones: cada reino conserva sus leyes, Cortes, moneda y fronteras aduaneras. Es el caso de Castilla y Aragón con los Reyes Católicos.</p>'''),
    ],
    test=[
        dict(q='La unión de Castilla y Aragón con los Reyes Católicos fue…', o=[
            ('Dinástica: cada reino conservó sus leyes e instituciones', True, 'Unión de coronas, no de Estados.'),
            ('Una fusión total en un Estado centralizado', False, 'Eso no llegó hasta mucho después.'),
            ('Una conquista de Aragón por Castilla', False, 'No.'),
            ('Una república', False, 'No.')]),
        dict(q='Los Países Bajos llegaron a Carlos I por herencia de…', o=[
            ('María de Borgoña', True, 'Su abuela paterna.'),
            ('Isabel de Castilla', False, 'Aportó Castilla e Indias.'),
            ('Fernando de Aragón', False, 'Aportó Aragón e Italia.'),
            ('Juana la Beltraneja', False, 'No.')]),
        dict(q='La revuelta de las Comunidades de Castilla terminó en…', o=[
            ('Villalar (1521)', True, 'Derrota comunera.'),
            ('Pavía (1525)', False, 'Fue contra Francia.'),
            ('Lepanto (1571)', False, 'Fue contra los turcos.'),
            ('Rocroi (1643)', False, 'Fue contra Francia, siglo XVII.')]),
        dict(q='En 1640 se rebelaron…', o=[
            ('Cataluña y Portugal', True, 'Contra la Unión de Armas.'),
            ('Los moriscos de Granada', False, 'Fue en 1568.'),
            ('Las Comunidades', False, 'Fue en 1520.'),
            ('Los Países Bajos', False, 'Su rebelión empezó en 1568.')]),
    ],
    trucos=['1469, 1479, 1492: boda, unión, gran año.', 'Para Carlos I, dibuja los cuatro abuelos.', 'Siglo XVII = validos + crisis + 1640.'],
    errores=['Decir que los Reyes Católicos «unificaron España».', 'Confundir Comunidades (Castilla) con Germanías (Valencia y Mallorca).', 'Situar Lepanto en el reinado de Carlos I.'],
    videos=[('yTWoWOcUODg', 'La Edad Moderna: Reyes Católicos y Austrias', 'La cuna de Halicarnaso'), ('dUrgyGffHgw', 'Los Reyes Católicos y el reino nazarí de Granada', 'Pero eso es otra Historia')],
    mas=r'''<p>El <a href="https://pares.cultura.gob.es/inicio.html" rel="noopener" target="_blank">Portal de Archivos Españoles (PARES)</a> permite ver documentos originales digitalizados, como las Capitulaciones de Santa Fe, que se conservan en el Archivo de la Corona de Aragón.</p>''',
)
