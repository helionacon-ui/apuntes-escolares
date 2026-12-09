from svgs import *
from ._fig import eje, flujo


def figs():
    f1 = eje([(1975.9, 'Juan Carlos I', C2, 0), (1976.9, 'Ley para la Reforma', AC, 1), (1977.45, 'Elecciones', C5, 2), (1978.9, 'Constitución', C6, 3),
              (1981.15, '23-F', C4, 0), (1982.4, 'Estatuto de Murcia', C2, 1), (1982.8, 'Gobierno del PSOE', MU, 2), (1986, 'CEE y OTAN', AC, 3)],
             1975, 1987.5, w=560, label='Transición y democracia')
    f2 = flujo([('Globalización', ['comercio e internet', 'interdependencia'], AC), ('Clima', ['calentamiento', 'Mar Menor'], C5),
                ('Desigualdad', ['norte-sur', 'migraciones'], C4), ('Retos', ['ODS 2030', 'democracia'], C2)], label='Retos del mundo actual')
    return [('Transición', f1, 'De la dictadura a la democracia y a Europa.'),
            ('Mundo actual', f2, 'Problemas globales que piden respuestas comunes.')]


T = dict(
    n=12, id='democracia-retos', titulo='La Transición, la democracia, la Unión Europea y los retos actuales', bloque='Retos del mundo actual', saberes=['A1', 'A2', 'B5', 'C1'],
    objetivo='Explicar la Transición y la Constitución de 1978, la integración en la Unión Europea, el Estado autonómico y la Región de Murcia, y analizar los retos del mundo globalizado con fuentes fiables.',
    flash=[
        '1975: muere Franco; Juan Carlos I, rey. Adolfo Suárez dirige la reforma.',
        '1977: primeras elecciones democráticas; Pactos de la Moncloa.',
        'Constitución de 1978: monarquía parlamentaria, derechos y Estado autonómico.',
        'Región de Murcia: Estatuto de Autonomía de 1982; Asamblea Regional en Cartagena.',
        'España en la CEE desde 1986; retos: globalización, clima, desigualdad, desinformación.',
    ],
    cero=[
        'Tras la muerte de Franco, España pasó de forma pacífica a una democracia.',
        'La Constitución de 1978 garantiza derechos y creó las comunidades autónomas.',
        'Hoy compartimos con el resto del mundo retos como el cambio climático o la desigualdad.',
    ],
    fondo=[
        ('La Transición', r'''<p>El rey Juan Carlos I encargó a <b>Adolfo Suárez</b> la reforma. La Ley para la Reforma Política (1976) abrió paso a la legalización de partidos (también el PCE en 1977) y a las <b>elecciones de junio de 1977</b>. Los partidos pactaron una Constitución por consenso, aprobada en referéndum el <b>6 de diciembre de 1978</b>. Hubo amenazas: terrorismo de ETA y el intento de golpe de Estado del <b>23-F</b> (1981), que fracasó.</p>'''),
        ('Democracia y Europa', r'''<p>La Constitución establece una monarquía parlamentaria, derechos fundamentales y un Estado de las autonomías. La <b>Región de Murcia</b> aprobó su Estatuto en 1982; su Asamblea Regional tiene sede en Cartagena. En 1986 España entró en la <b>CEE</b> (hoy Unión Europea), lo que trajo fondos, autovías y modernización; en 2002 llegó el euro.</p>'''),
        ('Retos del presente', r'''<p>Vivimos en un mundo globalizado: comercio, internet y migraciones nos conectan. Los grandes retos son el <b>cambio climático</b> (sequías, la crisis ecológica del Mar Menor), la desigualdad entre países, la igualdad de género, las migraciones y la <b>desinformación</b>. Para analizarlos hay que contrastar fuentes, distinguir hechos de opiniones y conocer los Objetivos de Desarrollo Sostenible (ODS).</p>
<div class="box trap"><b>Cuidado</b> Que una noticia se comparta mucho no la hace verdadera: comprueba quién la publica y con qué datos.</div>'''),
    ],
    reel='gh4-t12-democracia', sim=('europa', 'Construye Europa', 'Ordena los hitos de la construcción europea y explora cuándo entró cada país.'),
    ejemplos=[
        dict(t='Constitución', enun='¿Por qué se dice que la Constitución de 1978 fue «de consenso»?',
             sol='<p>Porque la redactaron y apoyaron partidos de ideologías distintas, desde la derecha hasta los comunistas, y se aprobó en referéndum.</p><p class="sol-ok">Acuerdo amplio.</p>'),
        dict(t='Fuentes', enun='Lees en una red social un dato sobre el Mar Menor sin fuente. ¿Qué haces?',
             sol='<p>Buscar el dato en fuentes fiables (organismos científicos, universidades, medios contrastados) antes de creerlo o compartirlo.</p><p class="sol-ok">Contrastar antes de compartir.</p>'),
        dict(t='Europa', enun='Cita dos efectos de la entrada de España en la CEE.',
             sol='<p>Fondos europeos para infraestructuras, libre circulación de personas y mercancías, y después el euro.</p><p class="sol-ok">Modernización e integración.</p>'),
    ],
    test=[
        dict(q='La Constitución española se aprobó en referéndum en…', o=[
            ('1978', True, 'El 6 de diciembre.'),
            ('1975', False, 'Muerte de Franco.'),
            ('1981', False, '23-F.'),
            ('1986', False, 'Entrada en la CEE.')]),
        dict(q='El presidente que dirigió la Transición fue…', o=[
            ('Adolfo Suárez', True, 'Desde 1976.'),
            ('Felipe González', False, 'Gobernó desde 1982.'),
            ('Carrero Blanco', False, 'Murió en 1973.'),
            ('Manuel Azaña', False, 'Segunda República.')]),
        dict(q='La Asamblea Regional de Murcia tiene su sede en…', o=[
            ('Cartagena', True, 'Así lo fija el Estatuto.'),
            ('Murcia', False, 'Allí está el Gobierno regional.'),
            ('Lorca', False, 'No.'),
            ('Madrid', False, 'No.')]),
        dict(q='España entró en la CEE en…', o=[
            ('1986', True, 'Junto con Portugal.'),
            ('1978', False, 'Constitución.'),
            ('2002', False, 'Llegada del euro.'),
            ('1957', False, 'Tratado de Roma, sin España.')]),
    ],
    trucos=['Fechas clave: 75, 77, 78, 81, 82, 86.', 'Comprueba siempre la fuente de un dato.', 'Relaciona cada reto global con un ejemplo de la Región.'],
    errores=['Pensar que la Transición fue automática.', 'Confundir Gobierno regional (Murcia) y Asamblea (Cartagena).', 'Creer que la UE solo es económica.'],
    videos=[('vDCjvkS_yUw', 'La Transición a la democracia (1975-1981)', 'La cuna de Halicarnaso'), ('rIqo7mNqLYI', 'Cronología de la aprobación de la Constitución de 1978', 'Congreso - Canal Parlamento')],
    mas=r'''<p>Visita la web del Congreso de los Diputados y lee el preámbulo de la Constitución. Después, elige un ODS y propón una acción concreta para tu barrio.</p>''',
)
