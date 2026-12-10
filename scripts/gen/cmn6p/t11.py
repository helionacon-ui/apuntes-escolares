from svgs import *
from ._fig import eje, tabla


def figs():
    ev = [(711, '711', AC, 0), (1266, '1266 Murcia castellana', C2, 1), (1492, '1492', C4, 0), (1700, '1700 Borbones', C3, 1), (1812, '1812', C5, 0), (1931, '1931', C6, 1), (1978, '1978', AC, 0)]
    f1 = eje(ev, 650, 2030, w=460, label='Línea del tiempo de España')
    rows = [('Edad Media', '476-1492: castillos, al-Ándalus, reinos cristianos', AC), ('Edad Moderna', '1492-1789: América, Austrias, Borbones', C2), ('Edad Contemporánea', 'desde 1789: industria, democracia', C4)]
    f2 = tabla(rows, x2=170, size=14, label='Las edades de la historia')
    return [('Momentos clave', f1, '1492: fin de al-Ándalus y llegada a América. 1812: primera Constitución. 1978: Constitución actual.'),
            ('Tres edades', f2, 'La Edad Contemporánea empieza con la Revolución francesa (1789).')]


T = dict(
    n=11, id='historia', titulo='La historia de España: de la Edad Media a hoy', bloque='Sociedades y territorios', saberes=['C2'],
    objetivo='Situar en una línea del tiempo los principales hechos de la historia de España y de la Región de Murcia desde la Edad Media hasta hoy, y valorar el patrimonio que nos han dejado.',
    flash=[
        'Edad Media: 711 al-Ándalus · 1266 Murcia castellana · 1492 Granada.',
        'Edad Moderna: 1492 América · Austrias · 1700 Borbones.',
        'Siglo XVIII: Arsenal de Cartagena.',
        'Edad Contemporánea: 1812 Constitución de Cádiz · minería · 1931 República.',
        '1936-1939 Guerra Civil · dictadura hasta 1975 · 1978 Constitución.',
    ],
    cero=[
        'Las murallas, iglesias y palacios de tu ciudad cuentan su historia.',
        'La catedral de Murcia mezcla estilos de varias épocas.',
        'La democracia actual existe desde hace menos de 50 años.',
    ],
    fondo=[
        ('La Edad Media', r'''<p>En 711 los musulmanes llegaron a la península y fundaron <b>al-Ándalus</b>. En 825 se fundó <b>Murcia</b> (Mursiya). Los reinos cristianos del norte fueron avanzando; el reino de Murcia pasó a Castilla en el siglo XIII, con <b>Alfonso X el Sabio</b> (1266). En <b>1492</b> los Reyes Católicos conquistaron Granada.</p>'''),
        ('La Edad Moderna', r'''<p>En <b>1492</b> Colón llegó a <b>América</b>. Con los <b>Austrias</b> (Carlos I y Felipe II) España tuvo un enorme imperio y vivió el <b>Siglo de Oro</b> de las artes. En <b>1700</b> llegaron los <b>Borbones</b>. En el siglo XVIII se construyó el <b>Arsenal de Cartagena</b>, base de la Armada en el Mediterráneo.</p>'''),
        ('La Edad Contemporánea', r'''<p>En 1808 empezó la <b>Guerra de la Independencia</b> contra Napoleón y en 1812 se aprobó en Cádiz la primera <b>Constitución</b>. En el siglo XIX llegaron el ferrocarril y la industria; en la sierra minera de Cartagena-La Unión se extraía mucho plomo y plata. En 1931 se proclamó la <b>Segunda República</b>; de 1936 a 1939 hubo una <b>Guerra Civil</b> y después una <b>dictadura</b> hasta 1975. En <b>1978</b> se aprobó la Constitución democrática y en 1982 el <b>Estatuto de Autonomía</b> de la Región de Murcia. En 1986 España entró en la actual Unión Europea.</p>
<div class="box key"><b>Idea clave</b> Conocer el pasado nos ayuda a entender el presente y a no repetir sus errores.</div>'''),
    ],
    reel='c6p-t11-historia', sim=('linea', 'Ordena la historia', 'Pulsa los hechos del más antiguo al más reciente.'),
    ejemplos=[
        dict(t='Siglo', enun='¿En qué siglo es el año 1492?',
             sol='<p>Del 1401 al 1500 es el siglo XV.</p><p class="sol-ok">Siglo XV.</p>'),
        dict(t='Ordenar', enun='Ordena: Constitución de 1978, llegada a América, Guerra de la Independencia.',
             sol='<p>Fíjate en los años.</p><p class="sol-ok">1492 América → 1808 Guerra de la Independencia → 1978 Constitución.</p>'),
        dict(t='Patrimonio', enun='Di un monumento de la Región de la Edad Moderna o Contemporánea.',
             sol='<p>Piensa en Cartagena o Murcia.</p><p class="sol-ok">El Arsenal de Cartagena (siglo XVIII) o el Palacio Consistorial de Cartagena (principios del siglo XX).</p>'),
    ],
    test=[
        dict(q='¿Qué pasó en 1492?', o=[
            ('Colón llegó a América', True, 'Y se conquistó Granada.'),
            ('Se aprobó la Constitución', False, 'Eso fue en 1978.'),
            ('Empezó la Guerra Civil', False, 'Fue en 1936.'),
            ('Llegaron los Borbones', False, 'Fue en 1700.')]),
        dict(q='La Edad Contemporánea empieza en…', o=[
            ('1789', True, 'Con la Revolución francesa.'),
            ('1492', False, 'Esa es la Edad Moderna.'),
            ('711', False, 'Es Edad Media.'),
            ('1978', False, 'No.')]),
        dict(q='La primera Constitución española se aprobó en…', o=[
            ('Cádiz, en 1812', True, 'La llamaban «la Pepa».'),
            ('Madrid, en 1978', False, 'Esa es la actual.'),
            ('Murcia, en 1266', False, 'No.'),
            ('Toledo, en 589', False, 'No.')]),
        dict(q='El Estatuto de Autonomía de la Región de Murcia es de…', o=[
            ('1982', True, 'Cuatro años después de la Constitución.'),
            ('1931', False, 'No.'),
            ('1700', False, 'No.'),
            ('2000', False, 'No.')]),
    ],
    trucos=['Siglo: quita las dos últimas cifras y suma 1 (1492 → 14 + 1 = XV).', 'Haz una línea del tiempo con colores por edades.'],
    errores=['Confundir el año 1500 (siglo XV) con el siglo XVI.', 'Mezclar las fechas de las dos Constituciones.', 'Pensar que la historia solo pasa lejos de aquí.'],
    videos=[('0CfKXpyQTXo', 'La Edad Media: 5 cosas que deberías saber', 'Smile and Learn - Español')],
    mas=r'''<p>Pregunta a tus abuelos cómo era su escuela y compárala con la tuya. En ESO estudiarás cada edad de la historia con mucho más detalle.</p>''',
)
