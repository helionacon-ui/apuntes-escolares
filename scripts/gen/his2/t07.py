from svgs import *
from ._fig import tabla, eje


def figs():
    pasos = [('1 · Crisis de Gobierno', 'el partido en el poder se desgasta', MU), ('2 · El rey llama al otro partido', 'nombra un nuevo presidente', AC),
             ('3 · Disolución de las Cortes', 'se convocan elecciones', C3), ('4 · Encasillado', 'el ministro de Gobernación reparte los escaños', C5),
             ('5 · Caciques', 'controlan el voto en pueblos y comarcas', C4), ('6 · Pucherazo', 'si hace falta, se falsean las actas', C4),
             ('7 · Mayoría para el Gobierno', 'el turno vuelve a empezar', C6)]
    f1 = tabla(pasos, x2=200, size=11.5, label='Funcionamiento del turno de partidos en la Restauración')
    f2 = eje([(1876, 'Constitución', AC, 0), (1885, 'Pacto de El Pardo', AC, 1), (1890, 'sufragio univ. masc.', C6, 2), (1898, 'Desastre', C4, 3),
              (1909, 'Semana Trágica', C5, 0), (1917, 'crisis de 1917', C5, 1), (1921, 'Annual', C4, 2), (1923, 'Primo de Rivera', MU, 3), (1931, '14 de abril', C6, 0)], 1872, 1934,
             label='Línea de tiempo de la Restauración 1874-1931')
    return [('Así funcionaba el turno', f1, 'Las elecciones no decidían quién gobernaba: lo decidía el rey, y las elecciones solo lo confirmaban.'),
            ('De Cánovas a la República', f2, 'El sistema fue estable hasta 1898 y entró en crisis en el siglo XX.')]


T = dict(
    n=7, id='restauracion', titulo='La Restauración (1874-1931): turnismo, 1898 y Primo de Rivera', bloque='Siglo XIX y XX', saberes=['A6', 'A1'],
    objetivo='Explicar el sistema político de la Restauración (Constitución de 1876, turnismo y caciquismo), la oposición al sistema, la crisis de 1898, la crisis del sistema en el reinado de Alfonso XIII y la dictadura de Primo de Rivera.',
    flash=[
        'Cánovas del Castillo diseña el sistema: Constitución de 1876 (soberanía compartida) y turno pacífico de conservadores (Cánovas) y liberales (Sagasta).',
        'Caciquismo, encasillado y pucherazo: elecciones manipuladas. Sufragio universal masculino desde 1890.',
        'Fuera del sistema: carlistas, republicanos, nacionalismos (Lliga, PNV) y movimiento obrero (PSOE, UGT, CNT).',
        '1898: guerra con EE. UU.; Tratado de París: pérdida de Cuba, Puerto Rico y Filipinas. Regeneracionismo.',
        'Alfonso XIII: Semana Trágica (1909), crisis de 1917, Annual (1921) → dictadura de Primo de Rivera (1923-1930).',
    ],
    cero=[
        'Después de tanta inestabilidad, la Restauración buscó la calma: dos partidos se turnarían pacíficamente en el poder, sin pronunciamientos.',
        'El truco era que las elecciones estaban amañadas. En cada pueblo, un cacique (un propietario poderoso) se encargaba de que ganara quien tenía que ganar.',
        'El sistema dejó fuera a obreros, republicanos y nacionalistas, que crecieron con fuerza en el siglo XX, hasta que el sistema se hundió.',
    ],
    fondo=[
        ('El sistema canovista', r'''<p>Alfonso XII llegó al trono en 1875. <b>Cánovas</b> buscaba estabilidad: la <b>Constitución de 1876</b> estableció la soberanía compartida, unas Cortes bicamerales, la confesionalidad del Estado con tolerancia de otros cultos y unos derechos que se regulaban por leyes ordinarias. Dos partidos dinásticos, el <b>Conservador</b> (Cánovas) y el <b>Liberal</b> (Sagasta), se alternaban en el Gobierno (Pacto de El Pardo, 1885, ante la muerte del rey). Las elecciones se preparaban desde el Ministerio de la Gobernación (<b>encasillado</b>) y las ejecutaban los <b>caciques</b>; si hacía falta, se recurría al <b>pucherazo</b>. Ni siquiera el sufragio universal masculino (1890) cambió el resultado.</p>'''),
        ('Oposición y 1898', r'''<p>Quedaron fuera del turno los carlistas, los republicanos, el <b>catalanismo</b> (Bases de Manresa 1892, Lliga Regionalista 1901), el <b>nacionalismo vasco</b> (Sabino Arana, PNV 1895) y el <b>movimiento obrero</b> socialista (PSOE 1879, UGT 1888) y anarquista (CNT 1910). En 1895 empezó la guerra de independencia de Cuba; en 1898 EE. UU. intervino tras la explosión del Maine y derrotó a la flota española en Cavite y Santiago. Por el <b>Tratado de París</b> (diciembre de 1898) España perdió Cuba, Puerto Rico, Filipinas y Guam. El «Desastre» provocó una crisis moral y el <b>regeneracionismo</b> (Joaquín Costa).</p>'''),
        ('Crisis del sistema y dictadura', r'''<p>Con <b>Alfonso XIII</b> (desde 1902) los partidos se fragmentaron. La guerra de Marruecos provocó la <b>Semana Trágica</b> de Barcelona (1909). En la <b>crisis de 1917</b> coincidieron el malestar militar (Juntas de Defensa), la Asamblea de Parlamentarios y una huelga general. Tras el desastre de <b>Annual</b> (1921), el general <b>Primo de Rivera</b> dio un golpe de Estado (13 de septiembre de 1923) con el consentimiento del rey. Su dictadura acabó con la guerra de Marruecos (desembarco de Alhucemas, 1925) e impulsó obras públicas, pero suspendió la Constitución. Perdió apoyos y dimitió en 1930. Las elecciones municipales del <b>12 de abril de 1931</b>, con victoria republicana en las grandes ciudades, llevaron a la proclamación de la República el 14 de abril.</p>
<div class="box trap"><b>Cuidado</b> El turnismo no era democrático aunque hubiera elecciones: el Gobierno se nombraba antes y las elecciones se fabricaban después.</div>'''),
    ],
    reel='h-t7-restauracion', sim=('turno', 'Fabrica unas elecciones', 'Recorre paso a paso unas elecciones de la Restauración en una provincia imaginaria: verás cómo el encasillado y los caciques deciden el resultado antes de votar.'),
    ejemplos=[
        dict(t='Concepto', enun=r'''<p>Define caciquismo.</p>''',
             sol=r'''<p>Sistema de control político local de la Restauración: el cacique, persona influyente por su riqueza o su cargo, conseguía los votos de su zona mediante favores, presiones o fraude, a cambio de ventajas del Gobierno. Garantizaba que las elecciones dieran la mayoría al partido que el rey había llamado a gobernar.</p>'''),
        dict(t='Pregunta de desarrollo (esquema)', enun=r'''<p>Esquema para el tema «La crisis de 1898 y sus consecuencias».</p>''',
             sol=r'''<ol><li><b>Antecedentes</b>: Cuba y Filipinas, guerra de los Diez Años (1868-1878), Paz de Zanjón, reformas que no llegan.</li><li><b>Guerra de Cuba</b> (1895): Martí, Maceo; Weyler y la reconcentración.</li><li><b>Intervención de EE. UU.</b>: el Maine, Cavite y Santiago (1898).</li><li><b>Tratado de París</b>: pérdida de Cuba, Puerto Rico, Filipinas y Guam; venta de las Carolinas y Marianas a Alemania (1899).</li><li><b>Consecuencias</b>: crisis moral (Generación del 98), regeneracionismo, auge de los nacionalismos, desprestigio del ejército y del sistema, repatriación de capitales.</li></ol>'''),
        dict(t='Causas', enun=r'''<p>¿Por qué cayó la dictadura de Primo de Rivera?</p>''',
             sol=r'''<p>Perdió apoyos: intelectuales y estudiantes, parte del ejército (reforma de los ascensos), los catalanistas, los republicanos y los socialistas; la crisis económica de 1929 agravó la situación. El rey le retiró la confianza y dimitió en enero de 1930. La Corona quedó desprestigiada por haber apoyado la dictadura.</p>'''),
    ],
    test=[
        dict(q='El «encasillado» era…', o=[
            ('El reparto previo de escaños desde el Ministerio de la Gobernación', True, 'Antes de votar.'),
            ('Un impuesto', False, 'No.'),
            ('Un tipo de pronunciamiento', False, 'No.'),
            ('La lista de votantes', False, 'Era el reparto de los resultados.')]),
        dict(q='Por el Tratado de París (1898) España perdió…', o=[
            ('Cuba, Puerto Rico, Filipinas y Guam', True, 'El «Desastre».'),
            ('Marruecos', False, 'No.'),
            ('Gibraltar', False, 'Fue en 1713.'),
            ('Las Canarias', False, 'No.')]),
        dict(q='El golpe de Primo de Rivera fue en…', o=[
            ('1923', True, '13 de septiembre.'),
            ('1909', False, 'Semana Trágica.'),
            ('1917', False, 'Crisis de 1917.'),
            ('1931', False, 'Proclamación de la República.')]),
        dict(q='Los partidos del turno eran…', o=[
            ('Conservador (Cánovas) y Liberal (Sagasta)', True, 'Partidos dinásticos.'),
            ('PSOE y CNT', False, 'Estaban fuera del sistema.'),
            ('Carlistas y republicanos', False, 'Estaban fuera del sistema.'),
            ('Moderados y progresistas', False, 'Eran los de Isabel II.')]),
    ],
    trucos=['Restauración = Cánovas + 1876 + turno + caciques.', 'Crisis: 1898, 1909, 1917, 1921, 1923.', 'Diferencia bien sistema político (dentro) y oposición (fuera).'],
    errores=['Pensar que el sufragio universal de 1890 democratizó el sistema.', 'Confundir la Lliga (catalanista) con la CNT (anarquista).', 'Olvidar el papel del rey en el golpe de 1923.'],
    videos=[('eJc2-gA5jDw', 'La Restauración borbónica (1875-1902)', 'La cuna de Halicarnaso'), ('rMdXjg1uV5I', 'La crisis de la Restauración (1902-1931)', 'La cuna de Halicarnaso')],
    mas=r'''<p>Lee algún artículo de Joaquín Costa o un fragmento de la Generación del 98: entenderás por qué el «Desastre» fue sobre todo una crisis de confianza.</p>''',
)
