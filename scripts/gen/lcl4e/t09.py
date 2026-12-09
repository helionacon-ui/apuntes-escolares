from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1835, 'Rivas: Don Álvaro', AC, 0), (1840, 'Espronceda: poesías', AC, 1), (1844, 'Zorrilla: Tenorio', AC, 2),
              (1871, 'Bécquer: Rimas', C5, 0), (1884, 'Clarín: La Regenta', C2, 1), (1886, 'Pardo Bazán: Los pazos', C2, 2), (1887, 'Galdós: Fortunata', C2, 3)],
             1830, 1895, label='Romanticismo y Realismo en España')
    rows = [('Romanticismo', 'yo, libertad, rebeldía, pasado medieval, noche', AC), ('Realismo', 'observación, sociedad burguesa, narrador omnisciente', C2),
            ('Naturalismo', 'herencia y ambiente determinan al personaje', C4), ('Géneros', 'romántico: poesía y drama; realista: novela', C6)]
    f2 = tabla(rows, x2=125, size=12.5, label='Rasgos de cada movimiento')
    return [('Cronología', f1, 'El Romanticismo llega tarde a España (años 30) y el Realismo triunfa en la segunda mitad del siglo.'),
            ('Rasgos', f2, 'Del sentimiento subjetivo a la observación de la sociedad.')]


T = dict(
    n=9, id='siglo19', titulo='Romanticismo y Realismo', bloque='Educación literaria', saberes=['C2', 'C1'],
    objetivo='Situar el Romanticismo y el Realismo en su contexto, reconocer sus rasgos y sus autores principales, y leer e interpretar fragmentos de Bécquer, Espronceda, Zorrilla, Galdós, Clarín y Pardo Bazán.',
    flash=[
        'Romanticismo (1830-1850 en España): exaltación del yo, libertad, rebeldía, evasión.',
        'Espronceda («Canción del pirata»), Zorrilla (Don Juan Tenorio), Rivas (Don Álvaro).',
        'Posromanticismo: Bécquer (Rimas, Leyendas) y Rosalía de Castro.',
        'Realismo (1870-1890): novela, observación, sociedad burguesa, narrador omnisciente.',
        'Galdós (Fortunata y Jacinta), Clarín (La Regenta), Pardo Bazán (Naturalismo).',
    ],
    cero=[
        'El Romanticismo pone los sentimientos y la libertad por encima de las normas.',
        'El Realismo quiere retratar la sociedad tal como es, como un espejo.',
        'Uno mira hacia dentro y hacia el pasado; el otro, hacia la calle y el presente.',
    ],
    fondo=[
        ('El Romanticismo', r'''<p>Movimiento europeo de finales del XVIII y primera mitad del XIX que se rebela contra las normas neoclásicas. Valora el <b>yo</b>, la <b>libertad</b> (política, artística, amorosa), la naturaleza salvaje, la noche, las ruinas y la Edad Media. El héroe romántico es rebelde y suele acabar mal. En España triunfa a partir de 1833, con el regreso de los liberales exiliados. Destacan Espronceda (el pirata como símbolo de libertad), el Duque de Rivas (<i>Don Álvaro o la fuerza del sino</i>) y Zorrilla, con el drama de don Juan que aún se representa en noviembre.</p>'''),
        ('Bécquer y Rosalía', r'''<p>En la segunda mitad del siglo, <b>Bécquer</b> escribe una poesía breve, íntima y musical: las <i>Rimas</i> tratan de la poesía, el amor y el desengaño. Sus <i>Leyendas</i> en prosa mezclan misterio y tradición. <b>Rosalía de Castro</b> escribe en gallego y en castellano sobre la saudade y el dolor de su tierra.</p>'''),
        ('El Realismo', r'''<p>A partir de 1870 la novela retrata la sociedad contemporánea con un narrador <b>omnisciente</b>, descripciones minuciosas y personajes de la burguesía. <b>Galdós</b> crea un gran fresco del Madrid de su tiempo (<i>Fortunata y Jacinta</i>) y de la historia de España (<i>Episodios nacionales</i>). <b>Clarín</b>, en <i>La Regenta</i>, retrata la vida asfixiante de Vetusta. El <b>Naturalismo</b>, defendido por Pardo Bazán, añade la idea de que la herencia y el ambiente determinan la conducta.</p>
<div class="box trap"><b>Cuidado</b> Bécquer es posromántico: escribe cuando el Romanticismo ya ha pasado, con un tono más íntimo.</div>'''),
    ],
    reel='l4-t9-siglo19', sim=('siglo19', 'Romántico o realista', 'Clasifica rasgos y explora las fichas de autores y obras del siglo XIX.'),
    ejemplos=[
        dict(t='Rasgos', enun='Un poema presenta a un pirata que no teme a nada y canta a su barco y a la libertad. ¿Qué movimiento refleja?',
             sol='<p>Rebeldía, libertad, héroe marginal.</p><p class="sol-ok">Romanticismo (Espronceda).</p>'),
        dict(t='Narrador', enun='Un narrador conoce los pensamientos de todos los personajes y describe con detalle una ciudad de provincias. ¿Qué tipo de narrador y qué movimiento?',
             sol='<p>Narrador omnisciente, rasgo típico de la novela realista.</p><p class="sol-ok">Realismo (por ejemplo, La Regenta).</p>'),
        dict(t='Comentario', enun='¿Qué temas son frecuentes en las Rimas de Bécquer?',
             sol='<p>La poesía y su misterio, el amor ideal, el desengaño y la soledad.</p><p class="sol-ok">Poesía, amor, desengaño, soledad.</p>'),
    ],
    test=[
        dict(q='Don Juan Tenorio es obra de…', o=[
            ('Zorrilla', True, 'Drama romántico de 1844.'),
            ('Espronceda', False, 'Escribió El estudiante de Salamanca.'),
            ('Bécquer', False, 'No escribió teatro romántico de ese tipo.'),
            ('Galdós', False, 'Es realista.')]),
        dict(q='Un rasgo del Realismo es…', o=[
            ('el narrador omnisciente', True, 'Lo sabe todo de los personajes.'),
            ('la evasión a la Edad Media', False, 'Es romántico.'),
            ('el héroe rebelde y solitario', False, 'Es romántico.'),
            ('la poesía como género principal', False, 'Predomina la novela.')]),
        dict(q='La Regenta transcurre en…', o=[
            ('Vetusta, trasunto de Oviedo', True, 'Ciudad de provincias.'),
            ('Madrid', False, 'Es el escenario de Galdós.'),
            ('Sevilla', False, 'No.'),
            ('Galicia', False, 'Es el de Pardo Bazán.')]),
        dict(q='El Naturalismo sostiene que…', o=[
            ('la herencia y el ambiente determinan al personaje', True, 'Influencia de Zola.'),
            ('el poeta es un genio rebelde', False, 'Es romántico.'),
            ('el arte debe ser bello y exótico', False, 'Es modernista.'),
            ('la razón y las normas son lo primero', False, 'Es neoclásico.')]),
    ],
    trucos=['Romántico = yo; realista = sociedad.', 'Fíjate en el narrador y en las descripciones para identificar una novela realista.', 'Asocia cada autor con una obra y un rasgo.'],
    errores=['Poner a Bécquer en pleno Romanticismo sin matices.', 'Confundir Realismo con «literatura que cuenta cosas reales».', 'Olvidar a las autoras (Rosalía, Pardo Bazán).'],
    videos=[('72vs0Z0HqLc', 'Romanticismo y Realismo español', 'Óscar Rodríguez'), ('zZFHjZZCE9Q', 'El Realismo español: autores, características y temas', 'Óscar Cortina, profe de Lengua')],
    mas=r'''<p>Lee una de las <i>Leyendas</i> de Bécquer (son de dominio público y breves, como «El monte de las ánimas») y transfórmala en un pódcast de cinco minutos con efectos de sonido.</p>''',
)
