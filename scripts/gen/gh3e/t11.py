from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Malas cosechas', ['clima frío', 'hambre'], C4), ('Epidemias', ['peste', 'menos gente'], C2), ('Guerras', ['Treinta Años', 'impuestos'], AC),
                ('Crisis', ['revueltas', 'decadencia'], C5)], label='La crisis del siglo XVII', bw=104)
    rows = [('Absolutismo', 'el rey concentra todos los poderes (Luis XIV)', AC), ('Parlamentarismo', 'Inglaterra: el Parlamento limita al rey (1689)', C2),
            ('Revolución científica', 'Galileo, Kepler, Newton: observación y experimento', C3), ('Método', 'hipótesis, experimento y matemáticas', C4),
            ('España', 'Austrias menores: validos, 1640 Cataluña y Portugal', C5), ('Región', 'peste de 1648 en Murcia; riadas del Segura', C6)]
    f2 = tabla(rows, x2=165, size=12.5, label='Un siglo de cambios')
    return [('Causas de la crisis', f1, 'El siglo XVII fue de estancamiento demográfico y económico en gran parte de Europa.'),
            ('Política y ciencia', f2, 'Mientras unos reyes se hacían absolutos, la ciencia moderna nacía en las academias.')]


T = dict(
    n=11, id='siglo-xvii', titulo='El siglo XVII: crisis, absolutismo y ciencia', bloque='Sociedades y territorios: la Edad Moderna', saberes=['B5', 'B6'],
    objetivo='Explicar la crisis demográfica y económica del siglo XVII, comparar el absolutismo francés con el parlamentarismo inglés, analizar el reinado de los Austrias menores y valorar la revolución científica.',
    flash=[
        'Crisis: malas cosechas, peste y guerras (Guerra de los Treinta Años, 1618-1648).',
        'Absolutismo: Luis XIV de Francia, «el Rey Sol», Versalles.',
        'Inglaterra: revoluciones de 1642 y 1688; Declaración de Derechos (1689).',
        'Austrias menores: Felipe III, Felipe IV y Carlos II; gobierno de validos (Lerma, Olivares).',
        'Revolución científica: Galileo, Kepler, Newton; método científico.',
    ],
    cero=[
        'Después de un siglo de grandeza, llegan tiempos difíciles.',
        'Un rey absoluto no rinde cuentas a nadie.',
        'La ciencia empieza a fiarse del experimento más que de la autoridad.',
    ],
    fondo=[
        ('La crisis', r'''<p>El enfriamiento del clima, las malas cosechas y las epidemias de <b>peste</b> frenaron el crecimiento de la población. La <b>Guerra de los Treinta Años</b> arrasó Europa central y terminó con la <b>paz de Westfalia</b> (1648). En Murcia, la peste de 1648 causó una gran mortandad y las riadas del Segura dañaban a menudo la huerta.</p>'''),
        ('Absolutismo y parlamentarismo', r'''<p>En Francia, <b>Luis XIV</b> gobernó sin consultar a los Estados Generales, con un ejército y una burocracia fuertes, y construyó <b>Versalles</b>. La teoría del derecho divino justificaba que el poder del rey venía de Dios. En Inglaterra, en cambio, tras una guerra civil y la «Revolución Gloriosa» (1688), el <b>Parlamento</b> impuso la <b>Declaración de Derechos</b> (1689): el rey no podía crear impuestos ni leyes sin él.</p>'''),
        ('España y la ciencia', r'''<p>Los <b>Austrias menores</b> delegaron el gobierno en <b>validos</b> (duque de Lerma, conde-duque de Olivares). Se expulsó a los moriscos (1609), afectando mucho a Valencia y Aragón y también al reino de Murcia (valle de Ricote, cuyos moriscos fueron expulsados hacia 1613-1614). En 1640 se sublevaron Cataluña y Portugal, que recuperó su independencia. La muerte sin hijos de <b>Carlos II</b> (1700) abrió la guerra de Sucesión. Mientras, <b>Galileo</b> usó el telescopio, <b>Kepler</b> describió las órbitas elípticas y <b>Newton</b> formuló la gravitación universal (1687).</p>
<div class="box trap"><b>Cuidado</b> Crisis en España no significa crisis cultural: es el Siglo de Oro de las letras y la pintura.</div>'''),
    ],
    reel='gh3-t11-siglo-xvii', sim=('crisis', 'Población en crisis', 'Ajusta natalidad, cosechas, peste y guerra y mira cómo evoluciona la población de una ciudad durante 50 años.'),
    ejemplos=[
        dict(t='Comparar', enun='Compara el poder de Luis XIV con el del rey inglés después de 1689.',
             sol='<p>¿Quién limita al rey?</p><p class="sol-ok">Luis XIV concentraba los poderes sin control; el rey inglés debía respetar las leyes y pedir permiso al Parlamento para los impuestos.</p>'),
        dict(t='Validos', enun='¿Qué era un valido? Pon un ejemplo.',
             sol='<p>Persona de confianza del rey.</p><p class="sol-ok">Un noble en quien el rey delegaba el gobierno, como el conde-duque de Olivares con Felipe IV.</p>'),
        dict(t='Ciencia', enun='¿Por qué se habla de «revolución» científica?',
             sol='<p>Cambia la forma de conocer.</p><p class="sol-ok">Porque se sustituye la autoridad de los antiguos por la observación, el experimento y las matemáticas, y se acepta el heliocentrismo.</p>'),
    ],
    test=[
        dict(q='La Guerra de los Treinta Años terminó con…', o=[
            ('la paz de Westfalia (1648)', True, 'Fin de la hegemonía española.'),
            ('el Tratado de Tordesillas', False, 'Es de 1494.'),
            ('la paz de Augsburgo', False, 'Es de 1555.'),
            ('Lepanto', False, 'Es una batalla de 1571.')]),
        dict(q='Luis XIV es el ejemplo de…', o=[
            ('monarquía absoluta', True, '«El Rey Sol».'),
            ('monarquía parlamentaria', False, 'Eso es Inglaterra.'),
            ('república', False, 'No.'),
            ('valido', False, 'No.')]),
        dict(q='Formuló la ley de la gravitación universal…', o=[
            ('Newton', True, 'Principia, 1687.'),
            ('Galileo', False, 'Telescopio y caída de los cuerpos.'),
            ('Copérnico', False, 'Heliocentrismo.'),
            ('Kepler', False, 'Órbitas elípticas.')]),
        dict(q='En 1640 se sublevaron contra Felipe IV…', o=[
            ('Cataluña y Portugal', True, 'Portugal logró la independencia.'),
            ('Murcia y Valencia', False, 'No.'),
            ('Castilla y Aragón', False, 'No.'),
            ('Navarra', False, 'No.')]),
    ],
    trucos=['Crisis = hambre + peste + guerra.', 'Francia absoluta, Inglaterra parlamentaria.', 'Galileo mira, Kepler calcula, Newton une.'],
    errores=['Pensar que el absolutismo existió en toda Europa igual.', 'Confundir Westfalia y Augsburgo.', 'Decir que el siglo XVII fue malo también en la cultura española.'],
    videos=[('RapD4_tu7F8', 'La revolución científica de los siglos XVI y XVII', 'Cuaderno de Historia')],
    mas=r'''<p>Repite el experimento del péndulo de Galileo con un hilo y una piedra: mide con el móvil el tiempo de 10 oscilaciones con hilos de 25, 50 y 100 cm. ¿Qué observas?</p>''',
)
