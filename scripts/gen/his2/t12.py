from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1975, 'Juan Carlos I rey', C4, 0), (1976, 'Suárez · Ley Reforma Política', AC, 1), (1977, 'elecciones · Moncloa', C6, 2), (1978, 'Constitución', C4, 3),
              (1981, '23-F', C5, 0), (1982, 'PSOE · Estatuto de Murcia', C3, 1), (1986, 'CEE', AC, 2)], 1974, 1987,
             label='Línea de tiempo de la Transición')
    rows = [('Forma de Estado', 'monarquía parlamentaria (art. 1.3)', C4), ('Soberanía', 'nacional, reside en el pueblo español (art. 1.2)', AC),
            ('Derechos', 'amplia declaración; abolición de la pena de muerte', C6), ('Territorio', 'Estado de las autonomías (título VIII)', C3),
            ('Religión', 'aconfesional, con cooperación con las confesiones (art. 16.3)', MU), ('Cortes', 'bicamerales: Congreso y Senado', C5),
            ('Aprobación', 'referéndum del 6 de diciembre de 1978', C4)]
    f2 = tabla(rows, x2=130, size=11.5, label='Principios de la Constitución de 1978')
    return [('De la dictadura a la democracia', f1, 'En once años España pasó de la muerte de Franco a la integración europea.'),
            ('La Constitución de 1978', f2, 'Fruto del consenso entre fuerzas políticas muy distintas.')]


T = dict(
    n=12, id='transicion', titulo='La Transición y la democracia (1975-actualidad)', bloque='Siglo XX y XXI', saberes=['A10', 'B1', 'C1'],
    objetivo='Explicar el proceso de transición de la dictadura a la democracia, la Constitución de 1978, el Estado de las autonomías (con el caso de la Región de Murcia), los gobiernos democráticos y la integración en Europa.',
    flash=[
        'Juan Carlos I (noviembre 1975) → Adolfo Suárez (julio 1976) → Ley para la Reforma Política (referéndum, diciembre 1976).',
        '1977: legalización del PCE, primeras elecciones democráticas (15 de junio), Pactos de la Moncloa, Ley de Amnistía.',
        'Constitución de 1978 (referéndum 6 de diciembre): monarquía parlamentaria, derechos, autonomías.',
        '23-F (1981): golpe fallido. 1982: victoria del PSOE; Estatuto de Autonomía de la Región de Murcia.',
        '1986: entrada en la Comunidad Económica Europea (hoy Unión Europea).',
    ],
    cero=[
        'Cuando murió Franco, nadie sabía qué iba a pasar. En pocos años se pasó de una dictadura a una democracia «de la ley a la ley»: usando las leyes del franquismo para desmontarlo.',
        'Fue posible por el acuerdo entre reformistas del régimen y la oposición, y por la presión de la calle. No fue un camino fácil: hubo terrorismo, crisis económica y un intento de golpe de Estado.',
        'El resultado fue la Constitución de 1978, que es la que rige hoy, y la España de las autonomías, de la que forma parte la Región de Murcia.',
    ],
    fondo=[
        ('De la reforma a las elecciones', r'''<p>El primer Gobierno del rey (Arias Navarro) no quiso cambios profundos. En julio de 1976 el rey nombró a <b>Adolfo Suárez</b>, que impulsó la <b>Ley para la Reforma Política</b>: las Cortes franquistas aprobaron su propia disolución y la ley fue ratificada en referéndum (diciembre de 1976). En 1977 se legalizaron los partidos, incluido el <b>PCE</b> (abril), y el 15 de junio se celebraron las primeras <b>elecciones democráticas</b> desde 1936, que ganó la UCD de Suárez. Para afrontar la crisis económica se firmaron los <b>Pactos de la Moncloa</b> (octubre de 1977), y se aprobó la Ley de Amnistía. El terrorismo (ETA, GRAPO, extrema derecha: matanza de Atocha, enero de 1977) amenazó el proceso.</p>'''),
        ('La Constitución de 1978', r'''<p>Redactada por una ponencia de siete diputados de distintos partidos (los «padres de la Constitución»), fue aprobada por las Cortes y ratificada en <b>referéndum el 6 de diciembre de 1978</b>. Define España como un Estado social y democrático de derecho, con <b>monarquía parlamentaria</b>, soberanía nacional, amplios derechos y libertades, Estado <b>aconfesional</b> y el <b>Estado de las autonomías</b>. La Región de Murcia aprobó su <b>Estatuto de Autonomía</b> en 1982; su Asamblea Regional tiene sede en Cartagena.</p>'''),
        ('La consolidación democrática', r'''<p>El intento de golpe de Estado del <b>23 de febrero de 1981</b> fracasó. En octubre de 1982 ganó el <b>PSOE</b> de Felipe González, primera alternancia pacífica. España entró en la <b>OTAN</b> (1982) y en la <b>Comunidad Económica Europea</b> (1 de enero de 1986). Desde entonces se han sucedido gobiernos de distintos partidos, se ha construido el Estado del bienestar y España ha participado en la integración europea (euro, 2002).</p>
<div class="box trap"><b>Cuidado</b> La fecha del referéndum es el 6 de diciembre de 1978; el rey sancionó la Constitución el 27 y se publicó en el BOE el 29 de diciembre.</div>'''),
    ],
    reel='h-t12-transicion', sim=('ordena', 'Ordena la Transición', 'Pulsa los hechos de la Transición en el orden en que ocurrieron. Si te equivocas, el simulador te dice la fecha del hecho que has pulsado.'),
    ejemplos=[
        dict(t='Fuente', enun=r'''<blockquote class="texto"><p>«Art. 1.2. La soberanía nacional reside en el pueblo español, del que emanan los poderes del Estado. 1.3. La forma política del Estado español es la Monarquía parlamentaria.»</p><p class="muted">Constitución española, 1978.</p></blockquote><p>Comenta el texto y relaciónalo con la Transición.</p>''',
             sol=r'''<p>Fuente primaria jurídica: artículo 1 de la Constitución vigente, aprobada en referéndum en 1978. Establece la <b>soberanía nacional</b>, que reside en el pueblo, frente a la concentración de poder de la dictadura, y la <b>monarquía parlamentaria</b>: el rey es jefe del Estado sin poder político efectivo. Es el resultado del consenso de la Transición entre los reformistas del régimen, que aceptaban la democracia, y la oposición de izquierdas, que aceptaba la monarquía.</p>'''),
        dict(t='Pregunta de desarrollo (esquema)', enun=r'''<p>Esquema para el tema «La Transición democrática (1975-1982)».</p>''',
             sol=r'''<ol><li>Muerte de Franco y proclamación de Juan Carlos I; Gobierno de Arias Navarro.</li><li>Suárez y la Ley para la Reforma Política (1976).</li><li>1977: legalización de partidos, elecciones del 15 de junio, Pactos de la Moncloa, amnistía.</li><li>Constitución de 1978: proceso y contenido.</li><li>Dificultades: terrorismo, crisis económica, involucionismo; 23-F.</li><li>Elecciones de 1982 y alternancia: fin de la Transición.</li></ol>'''),
        dict(t='Región de Murcia', enun=r'''<p>¿Cómo se convirtió Murcia en comunidad autónoma?</p>''',
             sol=r'''<p>Tras un régimen preautonómico (Consejo Regional de Murcia, 1978), las Cortes aprobaron el <b>Estatuto de Autonomía de la Región de Murcia</b> en 1982 (Ley Orgánica 4/1982). Se constituyó como comunidad uniprovincial, con una Asamblea Regional con sede en Cartagena y un Gobierno con sede en Murcia.</p>'''),
    ],
    test=[
        dict(q='¿Quién impulsó la Ley para la Reforma Política?', o=[
            ('Adolfo Suárez', True, 'Aprobada en referéndum en 1976.'),
            ('Felipe González', False, 'Gobernó desde 1982.'),
            ('Arias Navarro', False, 'Se resistía a la reforma.'),
            ('Carrero Blanco', False, 'Murió en 1973.')]),
        dict(q='Las primeras elecciones democráticas tras la dictadura fueron…', o=[
            ('El 15 de junio de 1977', True, 'Ganó la UCD.'),
            ('El 6 de diciembre de 1978', False, 'Fue el referéndum constitucional.'),
            ('En 1982', False, 'Ganó el PSOE.'),
            ('En 1975', False, 'Murió Franco.')]),
        dict(q='La Constitución de 1978 define el Estado como…', o=[
            ('Monarquía parlamentaria, aconfesional y de las autonomías', True, 'Arts. 1.3, 16 y título VIII.'),
            ('República federal', False, 'No.'),
            ('Monarquía absoluta', False, 'No.'),
            ('Estado confesional católico', False, 'Es aconfesional.')]),
        dict(q='España entró en la CEE en…', o=[
            ('1986', True, '1 de enero.'),
            ('1977', False, 'Pidió el ingreso entonces.'),
            ('1992', False, 'Tratado de Maastricht.'),
            ('2002', False, 'Llega el euro en monedas y billetes.')]),
    ],
    trucos=['Orden: 1975 rey → 1976 Suárez → 1977 elecciones → 1978 Constitución → 1981 23-F → 1982 PSOE → 1986 CEE.', '«De la ley a la ley»: reforma, no ruptura.', 'Usa el caso de Murcia: Estatuto de 1982, Asamblea en Cartagena.'],
    errores=['Confundir el referéndum de 1976 (reforma política) con el de 1978 (Constitución).', 'Decir que la Transición fue pacífica y sin violencia.', 'Olvidar los Pactos de la Moncloa.'],
    videos=[('vDCjvkS_yUw', 'La Transición a la democracia (1975-1981)', 'La cuna de Halicarnaso'), ('rIqo7mNqLYI', 'Cronología de la aprobación de la Constitución de 1978', 'Congreso - Canal Parlamento')],
    mas=r'''<p>Lee el <a href="https://www.boe.es/eli/es/lo/1982/06/09/4" rel="noopener" target="_blank">Estatuto de Autonomía de la Región de Murcia (1982)</a> en el BOE: verás que la Asamblea Regional tiene su sede en Cartagena (art. 5).</p>''',
)
