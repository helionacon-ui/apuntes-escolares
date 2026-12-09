from svgs import *
from ._fig import tabla, rejilla


def figs():
    filas = [('Fechas', ['h. 1760-1870', 'h. 1870-1914']), ('Energía', ['carbón, vapor', 'electricidad, petróleo']), ('Sectores', ['textil, siderurgia', 'química, acero, automóvil']),
             ('Países', ['Gran Bretaña', 'EE. UU., Alemania']), ('Transporte', ['ferrocarril, barco de vapor', 'automóvil, avión'])]
    f1 = rejilla(['Primera', 'Segunda'], filas, w0=90, cw=160, rh=28, size=11, label='Primera y segunda Revolución industrial')
    rows = [('Ludismo', 'destrucción de máquinas', MU), ('Sindicatos', 'unión de trabajadores por oficios', AC), ('Marxismo', 'lucha de clases, partido obrero, socialismo', C4),
            ('Anarquismo', 'abolir el Estado; Bakunin', C5), ('AIT', 'Primera Internacional (1864)', C2), ('Murcia', 'minería de La Unión: huelgas y cante de las minas', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Movimiento obrero')
    return [('Dos revoluciones', f1, 'Cambian las energías, los sectores y los países líderes.'),
            ('Respuestas obreras', f2, 'Ante las duras condiciones, los obreros se organizan.')]


T = dict(
    n=4, id='industrializacion', titulo='La Revolución industrial y el movimiento obrero', bloque='Sociedades y territorios', saberes=['B3', 'C1'],
    objetivo='Explicar las causas y los cambios de la Revolución industrial, la sociedad de clases, el nacimiento del movimiento obrero y la industrialización en España y en la Sierra Minera de Cartagena-La Unión.',
    flash=[
        'Empieza en Gran Bretaña hacia 1760: revolución agrícola, demográfica, máquina de vapor.',
        'Fábricas, ciudades industriales, ferrocarril; capitalismo y liberalismo económico.',
        'Sociedad de clases: burguesía y proletariado.',
        'Movimiento obrero: ludismo, sindicatos, marxismo, anarquismo.',
        'España: industria textil catalana, siderurgia vasca, minería (La Unión, Río Tinto).',
    ],
    cero=[
        'Hace unos 250 años, las máquinas empezaron a sustituir a las manos.',
        'Mucha gente dejó el campo para trabajar en fábricas, con jornadas durísimas.',
        'Los obreros se unieron para reclamar mejores condiciones.',
    ],
    fondo=[
        ('Causas y cambios', r'''<p>En Gran Bretaña coincidieron una revolución agrícola (más alimentos), el crecimiento de la población, capital de comercio, carbón y hierro, y un mercado colonial. La <b>máquina de vapor</b> mecanizó el textil y el transporte (ferrocarril). La segunda Revolución industrial (desde 1870) trajo la electricidad, el petróleo, el acero, la química y la producción en cadena.</p>'''),
        ('Sociedad de clases y movimiento obrero', r'''<p>La sociedad se divide en clases según la riqueza: <b>burguesía</b> (dueña de los medios de producción) y <b>proletariado</b> (vende su trabajo). Jornadas de 14 horas, trabajo infantil y barrios insalubres provocaron protestas: primero el <b>ludismo</b>, luego <b>sindicatos</b> y partidos. <b>Marx</b> defendió la lucha de clases y un partido obrero; <b>Bakunin</b>, el anarquismo. Poco a poco se lograron leyes laborales y el sufragio universal masculino.</p>'''),
        ('España y la Región de Murcia', r'''<p>La industrialización española fue tardía y concentrada: textil en Cataluña, siderurgia en el País Vasco, minería en Asturias, Huelva y la <b>Sierra Minera de Cartagena-La Unión</b>, una de las principales productoras de plomo de Europa en el siglo XIX. Allí llegaron miles de trabajadores; las condiciones eran durísimas y hubo huelgas. De esa cultura minera nació el <b>cante de las minas</b>, que hoy celebra un festival internacional en La Unión.</p>
<div class="box trap"><b>Cuidado</b> Marxistas y anarquistas coincidían en criticar el capitalismo, pero no en la forma de cambiarlo.</div>'''),
    ],
    reel='gh4-t4-industria', sim=('industria', 'Primera o segunda', 'Clasifica inventos, energías y países en la primera o la segunda Revolución industrial.'),
    ejemplos=[
        dict(t='Comparar', enun='¿Qué diferencias hay entre la primera y la segunda Revolución industrial?',
             sol='<p>Energía (vapor → electricidad y petróleo), sectores (textil → química y automóvil) y países líderes (Gran Bretaña → EE. UU. y Alemania).</p><p class="sol-ok">Energía, sectores y países.</p>'),
        dict(t='Ideologías', enun='Un obrero dice: «Hay que destruir el Estado y organizarnos libremente». ¿Qué ideología es?',
             sol='<p>Rechazo del Estado y de los partidos.</p><p class="sol-ok">Anarquismo.</p>'),
        dict(t='Región', enun='¿Qué mineral se extraía sobre todo en la Sierra Minera de Cartagena-La Unión?',
             sol='<p>Plomo (con plata y cinc), exportado por el puerto de Cartagena.</p><p class="sol-ok">Plomo.</p>'),
    ],
    test=[
        dict(q='La Revolución industrial comenzó en…', o=[
            ('Gran Bretaña', True, 'Hacia 1760.'),
            ('Francia', False, 'Llegó después.'),
            ('España', False, 'Fue tardía.'),
            ('Alemania', False, 'Lideró la segunda.')]),
        dict(q='La fuente de energía de la primera industrialización fue…', o=[
            ('el carbón', True, 'Máquina de vapor.'),
            ('el petróleo', False, 'Segunda revolución.'),
            ('la electricidad', False, 'Segunda revolución.'),
            ('la energía solar', False, 'No.')]),
        dict(q='Los luditas…', o=[
            ('destruían máquinas', True, 'Las culpaban del paro.'),
            ('fundaron la Internacional', False, 'Fue en 1864.'),
            ('eran empresarios', False, 'No.'),
            ('defendían el absolutismo', False, 'No.')]),
        dict(q='El festival del Cante de las Minas se celebra en…', o=[
            ('La Unión', True, 'Herencia de la cultura minera.'),
            ('Lorca', False, 'No.'),
            ('Yecla', False, 'No.'),
            ('Murcia', False, 'No.')]),
    ],
    trucos=['Tabla comparativa de las dos revoluciones.', 'Marx = partido y Estado obrero; Bakunin = sin Estado.', 'Relaciona industria y movimiento obrero como causa y efecto.'],
    errores=['Pensar que la industrialización fue igual en todos los países.', 'Confundir clase y estamento.', 'Olvidar el trabajo infantil.'],
    videos=[('A1lacXFaKow', 'La Revolución industrial: resumen', 'A toda leche')],
    mas=r'''<p>Visita virtualmente el Parque Minero de La Unión y la mina Agrupa Vicenta. ¿Cómo eran las condiciones de trabajo de los mineros?</p>''',
)
