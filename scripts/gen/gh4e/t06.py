from svgs import *
from ._fig import eje, tabla


def figs():
    f1 = eje([(1876, 'Constitución', AC, 0), (1890, 'Sufragio masculino', C2, 1), (1898, 'Desastre', C4, 2), (1909, 'Semana Trágica', C5, 0),
              (1917, 'Crisis de 1917', C4, 1), (1921, 'Annual', MU, 2), (1923, 'Primo de Rivera', C3, 3), (1931, 'II República', C6, 0)],
             1872, 1934, w=560, label='La Restauración (1874-1931)')
    rows = [('Turno pacífico', 'conservadores (Cánovas) y liberales (Sagasta)', AC), ('Caciquismo', 'control del voto por los notables locales', C4),
            ('Oposición', 'republicanos, carlistas, nacionalistas, obreros', C2), ('Regeneracionismo', 'modernizar España tras 1898', C5)]
    f2 = tabla(rows, x2=140, size=12.5, label='Claves del sistema')
    return [('Cronología', f1, 'De la estabilidad inicial a la crisis y la dictadura.'),
            ('Sistema', f2, 'Un sistema liberal en apariencia, pero falseado por el fraude electoral.')]


T = dict(
    n=6, id='restauracion', titulo='España de 1874 a 1931: la Restauración', bloque='Sociedades y territorios', saberes=['B2', 'B3'],
    objetivo='Explicar el sistema político de la Restauración, el caciquismo, la crisis de 1898 y de 1917, la dictadura de Primo de Rivera y los cambios sociales y económicos de la época.',
    flash=[
        'Constitución de 1876: soberanía compartida rey-Cortes.',
        'Turno pacífico entre conservadores y liberales; caciquismo y fraude.',
        'Oposición: republicanos, nacionalismos catalán y vasco, movimiento obrero (PSOE, UGT, CNT).',
        'Crisis: 1898, Semana Trágica (1909), crisis de 1917, Annual (1921).',
        'Dictadura de Primo de Rivera (1923-1930) y caída de la monarquía (1931).',
    ],
    cero=[
        'Tras el Sexenio volvieron los Borbones.',
        'Dos partidos se turnaban el gobierno, pero las elecciones estaban amañadas.',
        'Las crisis acumuladas acabaron con el sistema y con la monarquía.',
    ],
    fondo=[
        ('El sistema canovista', r'''<p>Cánovas del Castillo diseñó un sistema estable: la <b>Constitución de 1876</b> y el <b>turno pacífico</b> entre el Partido Conservador y el Partido Liberal de Sagasta. Desde 1890 votaban todos los hombres, pero el <b>caciquismo</b> y el <b>pucherazo</b> (fraude) decidían los resultados.</p>'''),
        ('Oposición y crisis', r'''<p>Fuera del turno quedaban republicanos, carlistas, nacionalistas catalanes y vascos y el movimiento obrero: el <b>PSOE</b> (1879) y la <b>UGT</b> (1888), socialistas, y la <b>CNT</b> (1910), anarquista. Tras el <b>Desastre de 1898</b> surgió el regeneracionismo. La guerra de Marruecos provocó la Semana Trágica (1909) y el desastre de Annual (1921). En 1917 coincidieron una crisis militar, política y social.</p>'''),
        ('Dictadura y fin de la monarquía', r'''<p>En 1923 el general <b>Primo de Rivera</b> dio un golpe con el apoyo de Alfonso XIII; terminó la guerra de Marruecos y realizó obras públicas, pero sin libertades. Su caída (1930) arrastró a la monarquía: tras las elecciones municipales de abril de 1931, se proclamó la Segunda República. En la Región de Murcia, la Restauración coincidió con el auge minero de La Unión, la llegada del ferrocarril y la expansión de la huerta y la industria conservera.</p>
<div class="box trap"><b>Cuidado</b> Hubo sufragio universal masculino desde 1890, pero no elecciones limpias.</div>'''),
    ],
    reel='gh4-t6-restauracion', sim=('restauracion', 'La Restauración', 'Responde preguntas clave y explora las fichas de personajes y conceptos de 1874 a 1931.'),
    ejemplos=[
        dict(t='Caciquismo', enun='Explica qué era el «pucherazo».',
             sol='<p>Manipulación de las elecciones: votos de muertos, urnas cambiadas, presiones del cacique.</p><p class="sol-ok">Fraude electoral.</p>'),
        dict(t='Oposición', enun='Clasifica: PSOE, CNT, Lliga Regionalista, PNV.',
             sol='<p>PSOE (socialista), CNT (anarcosindicalista), Lliga (nacionalismo catalán), PNV (nacionalismo vasco).</p><p class="sol-ok">Dos obreros y dos nacionalistas.</p>'),
        dict(t='Fin', enun='¿Por qué unas elecciones municipales acabaron con la monarquía en 1931?',
             sol='<p>En las ciudades ganaron los republicanos; el rey interpretó que había perdido el apoyo y se exilió.</p><p class="sol-ok">Se leyeron como un plebiscito.</p>'),
    ],
    test=[
        dict(q='El turno pacífico era…', o=[
            ('la alternancia pactada de conservadores y liberales', True, 'Con elecciones amañadas.'),
            ('un acuerdo con los obreros', False, 'No.'),
            ('una tregua en Marruecos', False, 'No.'),
            ('el voto de las mujeres', False, 'No.')]),
        dict(q='La CNT era una organización…', o=[
            ('anarcosindicalista', True, 'Fundada en 1910.'),
            ('socialista', False, 'Esa era la UGT.'),
            ('carlista', False, 'No.'),
            ('patronal', False, 'No.')]),
        dict(q='Primo de Rivera llegó al poder en…', o=[
            ('1923', True, 'Golpe de Estado.'),
            ('1898', False, 'Desastre colonial.'),
            ('1931', False, 'Proclamación de la República.'),
            ('1876', False, 'Constitución.')]),
        dict(q='El regeneracionismo pedía…', o=[
            ('modernizar España', True, 'Tras el 98: «escuela y despensa».'),
            ('volver al absolutismo', False, 'No.'),
            ('nuevas colonias', False, 'No.'),
            ('la independencia de Cataluña', False, 'No.')]),
    ],
    trucos=['Recuerda la secuencia de crisis: 98, 09, 17, 21, 23.', 'Asocia partidos con sindicatos: PSOE-UGT.', 'El cacique es la pieza clave del sistema.'],
    errores=['Pensar que las elecciones eran limpias.', 'Confundir PSOE y CNT.', 'Situar Primo de Rivera durante la República.'],
    videos=[('eJc2-gA5jDw', 'La Restauración borbónica (1875-1902)', 'La cuna de Halicarnaso'), ('rMdXjg1uV5I', 'La crisis de la Restauración (1902-1931)', 'La cuna de Halicarnaso')],
    mas=r'''<p>Busca fotos antiguas de la llegada del tranvía o del ferrocarril a Murcia o Cartagena a principios del siglo XX. ¿Qué cambios en la ciudad se ven?</p>''',
)
