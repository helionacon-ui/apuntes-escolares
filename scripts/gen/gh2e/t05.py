from svgs import *
from ._fig import tabla


def figs():
    w, b = 440, ''
    pts = [(220, 20), (60, 200), (380, 200)]
    lv = [(20, 58, 'Rey', AC), (58, 100, 'Nobleza', C2), (100, 145, 'Clero', C3), (145, 200, 'Campesinos', C5)]
    for y1, y2, t, c in lv:
        xl1 = 220 - (y1 - 20) * 160 / 180; xr1 = 220 + (y1 - 20) * 160 / 180
        xl2 = 220 - (y2 - 20) * 160 / 180; xr2 = 220 + (y2 - 20) * 160 / 180
        b += f'<polygon points="{xl1},{y1} {xr1},{y1} {xr2},{y2} {xl2},{y2}" fill="{c}" opacity=".35" stroke="{FG}" stroke-width="1"/>'
        b += txt(220, (y1 + y2) / 2 + 5, t, FG, 13, bold=True)
    b += txt(400, 80, 'privilegiados:', MU, 11, 'end') + txt(400, 95, 'no pagan impuestos', MU, 11, 'end')
    b += txt(400, 160, 'no privilegiados:', MU, 11, 'end') + txt(400, 175, 'trabajan y pagan', MU, 11, 'end')
    b += txt(220, 222, 'Rey, nobles y clero mandan; la mayoría, campesina, trabaja', FG, 12)
    f1 = svg(w, 232, b, 'La pirámide feudal')
    rows = [('Vasallaje', 'un noble jura fidelidad (vasallo) a otro más poderoso (señor)', AC), ('Feudo', 'tierra que el señor entrega al vasallo', C2), ('Señorío', 'tierras de un noble o de la Iglesia', C3),
            ('Reserva', 'parte del señorío que trabajan los campesinos para el señor', C4), ('Mansos', 'parcelas que cultivan los campesinos a cambio de rentas', C5), ('Siervos', 'campesinos sin libertad, ligados a la tierra', C6)]
    f2 = tabla(rows, x2=100, size=12.5, label='Vocabulario feudal')
    return [('Una sociedad estamental', f1, 'Se nacía en un estamento y era muy difícil cambiar de grupo.'),
            ('El feudalismo', f2, 'Las relaciones de dependencia personal sostenían el poder en Europa occidental.')]


T = dict(
    n=5, id='feudalismo', titulo='El feudalismo', bloque='Sociedades y territorios: la Edad Media', saberes=['B3'],
    objetivo='Explicar el origen del feudalismo, describir las relaciones de vasallaje y la sociedad estamental, y analizar la vida de los campesinos en el señorío.',
    flash=[
        'Feudalismo: sistema basado en relaciones de dependencia personal y en la tierra.',
        'Vasallaje: fidelidad y ayuda militar a cambio de protección y un feudo.',
        'Estamentos: nobleza y clero (privilegiados) y campesinos (no privilegiados).',
        'Señorío: reserva del señor y mansos de los campesinos.',
        'Rotación trienal, arado y molinos mejoran las cosechas en la Plena Edad Media.',
    ],
    cero=[
        'En la Alta Edad Media casi todo el mundo vivía en el campo.',
        'Los castillos protegían, pero también mostraban el poder del señor.',
        'El campesino trabajaba para sí, para el señor y para la Iglesia.',
    ],
    fondo=[
        ('Origen', r'''<p>Tras la división del Imperio carolingio y las invasiones de normandos, magiares y musulmanes (siglos IX-X), los reyes eran débiles. Los <b>nobles</b> con castillos y caballeros protegían a la población a cambio de obediencia. Se generalizaron las relaciones de <b>vasallaje</b>: un noble se convertía en vasallo de otro más poderoso, al que juraba fidelidad y ayuda militar; a cambio recibía protección y un <b>feudo</b>, normalmente tierras.</p>'''),
        ('La sociedad estamental', r'''<p>La sociedad se dividía en <b>estamentos</b>, grupos a los que se pertenecía por nacimiento. Según la idea de la época, unos <b>rezaban</b> (el clero), otros <b>combatían</b> (la nobleza) y otros <b>trabajaban</b> (los campesinos). Nobles y clérigos eran <b>privilegiados</b>: no pagaban impuestos y tenían leyes propias. Los campesinos podían ser libres o <b>siervos</b>, que no podían abandonar la tierra sin permiso del señor.</p>'''),
        ('La vida en el señorío', r'''<p>El <b>señorío</b> se dividía en la <b>reserva</b>, explotada directamente por el señor con el trabajo obligatorio de los campesinos (<b>prestaciones</b>), y los <b>mansos</b>, parcelas cedidas a cambio de <b>rentas</b> en especie o dinero. Los campesinos pagaban además el <b>diezmo</b> a la Iglesia y tasas por usar el molino, el horno o el puente del señor. Vivían en aldeas, con una alimentación basada en pan, legumbres y vino o agua, y muy expuestos a las malas cosechas.</p>
<div class="box trap"><b>Cuidado</b> En la península ibérica el feudalismo fue distinto según los reinos: en Castilla había muchos campesinos libres en la frontera.</div>'''),
    ],
    reel='gh2-t5-feudalismo', sim=('feudal', '¿Quién es quién en el feudo?', 'Lee cada situación y decide a qué estamento o concepto feudal se refiere.'),
    ejemplos=[
        dict(t='Vasallaje', enun='Explica qué obligaciones tenían el señor y el vasallo.',
             sol='<p>Obligaciones mutuas.</p><p class="sol-ok">El vasallo debía fidelidad, ayuda militar y consejo; el señor, protección y un feudo para su sustento.</p>'),
        dict(t='Estamentos', enun='¿Por qué se dice que era una sociedad cerrada?',
             sol='<p>Nacimiento.</p><p class="sol-ok">Porque se pertenecía a un estamento por nacimiento y era muy difícil pasar a otro (salvo entrando en el clero).</p>'),
        dict(t='Cálculo', enun='Un campesino cosecha 100 sacos de trigo; entrega 10 de diezmo, 30 de renta al señor y guarda 20 para sembrar. ¿Cuántos le quedan para comer?',
             sol='<p>100 − 10 − 30 − 20.</p><p class="sol-ok">40 sacos: menos de la mitad de lo que produce.</p>'),
    ],
    test=[
        dict(q='El feudo era…', o=[
            ('la tierra que el señor entregaba al vasallo', True, 'A cambio de fidelidad.'),
            ('un impuesto', False, 'No.'),
            ('un castillo', False, 'Podía incluirlo, pero no es eso.'),
            ('un tipo de campesino', False, 'No.')]),
        dict(q='Eran estamentos privilegiados…', o=[
            ('la nobleza y el clero', True, 'No pagaban impuestos.'),
            ('los campesinos', False, 'No.'),
            ('los siervos', False, 'No.'),
            ('los comerciantes', False, 'Pertenecían al pueblo llano.')]),
        dict(q='El diezmo se pagaba a…', o=[
            ('la Iglesia', True, 'La décima parte de la cosecha.'),
            ('el rey', False, 'No.'),
            ('el vasallo', False, 'No.'),
            ('el gremio', False, 'No.')]),
        dict(q='Un siervo…', o=[
            ('no podía abandonar la tierra sin permiso', True, 'Ligado al señorío.'),
            ('era un noble', False, 'No.'),
            ('era un clérigo', False, 'No.'),
            ('no trabajaba', False, 'Trabajaba mucho.')]),
    ],
    trucos=['Rezar, combatir, trabajar.', 'Vasallo = fidelidad; señor = protección.', 'Reserva para el señor, mansos para el campesino.'],
    errores=['Pensar que todos los campesinos eran siervos.', 'Confundir vasallo con siervo.', 'Creer que el rey tenía mucho poder en el feudalismo pleno.'],
    videos=[('SuyGALPCGdk', 'La Europa feudal (2.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Imagina que eres un campesino de una aldea medieval. Escribe un diario de un día: qué comes, cuánto trabajas, qué pagas y a quién.</p>''',
)
