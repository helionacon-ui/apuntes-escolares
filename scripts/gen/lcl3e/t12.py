from svgs import *
from ._fig import tabla, linea_tiempo


def figs():
    f1 = linea_tiempo([(1726, 'Feijoo', C3), (1789, 'Cartas marruecas', C2), (1806, 'El sí de las niñas', AC), (1833, 'Larra', C4), (1835, 'Don Álvaro', C6), (1840, 'Espronceda', C5), (1844, 'Don Juan Tenorio', AC), (1871, 'Rimas de Bécquer', C4)],
                      1700, 1880, 'Del siglo XVIII al Romanticismo')
    rows = [('Ilustración', 'razón, utilidad, educación, crítica de costumbres', AC), ('Neoclasicismo', 'normas, tres unidades, finalidad didáctica', C2),
            ('Romanticismo', 'sentimiento, libertad, yo, rebeldía', C4), ('Temas románticos', 'amor imposible, muerte, destino, naturaleza salvaje, Edad Media', C6), ('Posromanticismo', 'Bécquer y Rosalía: intimismo', C3)]
    f2 = tabla(rows, x2=140, size=12.5, label='Movimientos de los siglos XVIII y XIX')
    return [('Cronología', f1, 'Del gusto por la razón al estallido del sentimiento.'),
            ('Movimientos', f2, 'El Romanticismo reacciona contra las normas neoclásicas.')]


T = dict(
    n=12, id='romanticismo', titulo='Ilustración y Romanticismo', bloque='Educación literaria', saberes=['C5'],
    objetivo='Explicar la literatura de la Ilustración y el Neoclasicismo y la del Romanticismo, y comentar textos de Moratín, Larra, Espronceda, Zorrilla, el duque de Rivas y Bécquer.',
    flash=[
        'Siglo XVIII: ensayo (Feijoo, Jovellanos), Cadalso (Cartas marruecas), fábulas (Iriarte, Samaniego).',
        'Moratín, El sí de las niñas (1806): critica los matrimonios concertados; respeta las tres unidades.',
        'Romanticismo: libertad, sentimiento, individualismo; Larra, Espronceda, Rivas, Zorrilla.',
        'Don Juan Tenorio (1844), de Zorrilla: el seductor se salva por el amor de doña Inés.',
        'Bécquer, Rimas y Leyendas: poesía intimista, breve y sugerente.',
    ],
    cero=[
        'En el siglo XVIII los escritores quieren educar con la razón.',
        'En el XIX los románticos ponen los sentimientos y la libertad por encima de todo.',
        'Bécquer escribe poemas breves sobre el amor y la poesía.',
    ],
    fondo=[
        ('Ilustración y Neoclasicismo', r'''<p>La <b>Ilustración</b> confía en la razón y el progreso. Predomina la prosa de ideas: el padre <b>Feijoo</b> combate las supersticiones en su <i>Teatro crítico universal</i>; <b>Jovellanos</b> escribe informes sobre educación y economía; <b>Cadalso</b>, en las <i>Cartas marruecas</i>, critica las costumbres españolas a través de la mirada de un viajero. Las fábulas de <b>Iriarte</b> y <b>Samaniego</b> enseñan deleitando.</p>'''),
        ('Moratín', r'''<p><b>Leandro Fernández de Moratín</b> renueva la comedia con normas neoclásicas: unidad de acción, lugar y tiempo, verosimilitud y propósito educativo. En <i>El sí de las niñas</i> (1806), doña Paquita, de 16 años, va a casarse con don Diego, de 59, por decisión de su madre; resulta que ama al sobrino de don Diego. La obra defiende la libertad de elección y la educación sincera de los jóvenes.</p>'''),
        ('El Romanticismo', r'''<p>Llega a España hacia 1833-1835, con la vuelta de los liberales exiliados. <b>Larra</b> escribe artículos de costumbres y políticos con ironía y amargura («Vuelva usted mañana»). <b>Espronceda</b> canta a los marginados y a la libertad: «Con diez cañones por banda, / viento en popa a toda vela». El <b>duque de Rivas</b> estrena <i>Don Álvaro o la fuerza del sino</i> (1835), con un héroe perseguido por la fatalidad. <b>José Zorrilla</b> escribe <i>Don Juan Tenorio</i> (1844), que aún se representa en noviembre.</p>'''),
        ('Bécquer y Rosalía', r'''<p><b>Gustavo Adolfo Bécquer</b> (1836-1870) publica en prensa sus <i>Leyendas</i>, relatos de misterio en ambientes medievales, y deja sus <i>Rimas</i>, publicadas tras su muerte (1871): poemas breves, de lenguaje sencillo y gran musicalidad, sobre la poesía, el amor y el desengaño. Rima LIII: «Volverán las oscuras golondrinas / en tu balcón sus nidos a colgar». <b>Rosalía de Castro</b> escribe en gallego y en castellano (<i>En las orillas del Sar</i>, 1884). Ambos abren camino a la poesía moderna.</p>
<div class="box trap"><b>Cuidado</b> Neoclásico no es «romántico»: Moratín sigue reglas y busca enseñar; Zorrilla las rompe y busca emocionar.</div>'''),
    ],
    reel='l3-t12-romanticismo', sim=('romanticismo', 'Neoclásico o romántico', 'Explora las fichas de autores y obras y clasifica rasgos: ¿son neoclásicos o románticos?'),
    ejemplos=[
        dict(t='Rasgos románticos', enun='Señala rasgos románticos en «Que es mi barco mi tesoro, / que es mi Dios la libertad, / mi ley, la fuerza y el viento, / mi única patria, la mar» (Espronceda).',
             sol=r'''<p>Exaltación de la libertad, personaje marginal (el pirata), rechazo de las normas sociales, naturaleza grandiosa (el mar, el viento), primera persona exaltada.</p><p class="sol-ok">Libertad, rebeldía, individualismo y naturaleza.</p>'''),
        dict(t='El sí de las niñas', enun='¿Qué critica Moratín y cómo lo hace?',
             sol=r'''<p>Critica los matrimonios impuestos y la educación que enseña a las jóvenes a ocultar sus sentimientos. Lo hace con una comedia sencilla, verosímil, de un solo espacio (una posada de Alcalá) y una noche.</p><p class="sol-ok">Crítica social con finalidad didáctica y normas neoclásicas.</p>'''),
        dict(t='Bécquer', enun='¿Qué tema y qué recursos aparecen en «Volverán las oscuras golondrinas… pero aquellas… ¡esas… no volverán!»?',
             sol=r'''<p>Paralelismo y anáfora («volverán»), antítesis entre lo que vuelve y lo que se pierde, tono íntimo.</p><p class="sol-ok">El amor perdido que no volverá; desengaño amoroso.</p>'''),
    ],
    test=[
        dict(q='El sí de las niñas es una obra…', o=[('neoclásica', True, 'Moratín, 1806.'), ('romántica', False, 'No.'), ('barroca', False, 'No.'), ('medieval', False, 'No.')]),
        dict(q='«Vuelva usted mañana» es un artículo de…', o=[('Larra', True, 'Crítica a la burocracia.'), ('Bécquer', False, 'No.'), ('Feijoo', False, 'No.'), ('Zorrilla', False, 'No.')]),
        dict(q='Las Rimas de Bécquer se publicaron…', o=[('tras su muerte, en 1871', True, 'Póstumas.'), ('en 1806', False, 'No.'), ('en 1844', False, 'Es el Tenorio.'), ('en 1605', False, 'No.')]),
        dict(q='¿Cuál es un rasgo romántico?', o=[('exaltación del yo y de la libertad', True, 'Individualismo.'), ('respeto a las tres unidades', False, 'Neoclásico.'), ('finalidad didáctica', False, 'Ilustrado.'), ('imitación de los clásicos', False, 'Neoclásico.')]),
    ],
    trucos=['Ilustración: razón y enseñar. Romanticismo: sentimiento y libertad.', 'Asocia cada autor con una obra y un año.', 'En Bécquer, busca paralelismos y anáforas.'],
    errores=['Situar a Moratín en el Romanticismo.', 'Pensar que el Romanticismo dura hasta hoy.', 'Olvidar a Rosalía de Castro.'],
    videos=[('2f4kLnL-yrg', 'El Romanticismo literario español: características, temas y autores', 'Óscar Cortina, profe de Lengua')],
    mas=r'''<p>Lee una leyenda de Bécquer, como «Los ojos verdes» o «El monte de las ánimas», y busca los rasgos románticos: ambiente medieval, misterio, amor imposible y castigo final.</p>''',
)
