from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i, (t, ec, ep, c) in enumerate([('arriba', 0, 100, C4), ('mitad', 50, 50, C5), ('abajo', 100, 0, C2)]):
        x = 40 + i * 130
        b += f'<rect x="{x}" y="{130 - ep}" width="35" height="{ep}" fill="{C4}" opacity=".55"/><rect x="{x + 40}" y="{130 - ec}" width="35" height="{ec}" fill="{C2}" opacity=".55"/>'
        b += txt(x + 37, 150, t, FG, 12, 'middle', True)
    b += txt(40, 20, 'Ep', C4, 12, 'start', True) + txt(70, 20, 'Ec', C2, 12, 'start', True) + txt(200, 20, 'Em = Ec + Ep constante (sin rozamiento)', FG, 12, 'start')
    f1 = svg(440, 160, b, 'Conservación de la energía mecánica')
    rows = [('Trabajo', 'W = F·d·cos α (J)', AC), ('Potencia', 'P = W / t (W)', C3), ('Cinética', 'Ec = ½·m·v²', C2), ('Potencial', 'Ep = m·g·h', C4),
            ('Calor', 'Q = m·c·ΔT', C5), ('Rendimiento', 'energía útil / energía consumida', C6)]
    f2 = tabla(rows, x2=110, size=12.5, label='Energía, trabajo y calor')
    return [('Energía mecánica', f1, 'La energía se transforma: potencial en cinética y viceversa.'),
            ('Fórmulas', f2, 'Todas las energías se miden en julios.')]


T = dict(
    n=12, id='energia', titulo='Energía, trabajo y calor', bloque='La energía', saberes=['C1', 'C2'],
    objetivo='Calcular trabajo, potencia, energía cinética y potencial, aplicar la conservación de la energía mecánica, distinguir calor y temperatura, calcular intercambios de calor y valorar las fuentes de energía y su sostenibilidad.',
    flash=[
        'Trabajo W = F·d (si F va en la dirección del movimiento); en julios.',
        'Potencia P = W/t, en vatios; 1 kWh = 3,6 · 10⁶ J.',
        'Ec = ½·m·v²; Ep = m·g·h; sin rozamiento, Ec + Ep = constante.',
        'Calor: energía que pasa de un cuerpo caliente a uno frío; Q = m·c·ΔT.',
        'Conducción, convección y radiación; renovables frente a no renovables.',
    ],
    cero=[
        'La energía es la capacidad de producir cambios.',
        'No se crea ni se destruye: se transforma.',
        'El calor es energía que pasa de lo caliente a lo frío.',
    ],
    fondo=[
        ('Trabajo y potencia', r'''<p>Una fuerza realiza <b>trabajo</b> cuando desplaza su punto de aplicación: W = F·d·cos α. Si la fuerza es perpendicular al movimiento, no hace trabajo. La <b>potencia</b> mide la rapidez con que se hace: P = W/t. Una bombilla LED de 10 W consume 10 julios cada segundo; la factura de la luz se mide en kWh.</p>'''),
        ('Energía mecánica', r'''<p>La <b>cinética</b> depende de la velocidad (Ec = ½·m·v²) y la <b>potencial gravitatoria</b> de la altura (Ep = m·g·h). Sin rozamiento, la energía mecánica se conserva: en una montaña rusa la potencial se convierte en cinética al bajar. Con rozamiento, parte se transforma en calor. En los embalses de la cuenca del Segura, la energía potencial del agua se convierte en eléctrica.</p>'''),
        ('Calor y fuentes de energía', r'''<p>La <b>temperatura</b> mide la agitación de las partículas; el <b>calor</b> es la energía que se transfiere por diferencia de temperatura. Q = m·c·ΔT, donde c es el calor específico (agua: 4 180 J/kg·°C). El calor se propaga por <b>conducción</b>, <b>convección</b> y <b>radiación</b>. Las fuentes <b>renovables</b> (solar, eólica, hidráulica) no se agotan y emiten poco CO₂; la Región de Murcia tiene grandes plantas fotovoltaicas. Ahorrar energía es la medida más limpia.</p>
<div class="box trap"><b>Cuidado</b> Calor y temperatura no son lo mismo: una bañera tibia tiene más energía térmica que una taza de café hirviendo.</div>'''),
    ],
    reel='fq3-t12-energia', sim=('montana', 'Montaña rusa', 'Suelta la vagoneta desde una altura y añade rozamiento: verás las barras de energía cinética, potencial y disipada en cada punto.'),
    ejemplos=[
        dict(t='Conservación', enun='Soltamos una bola desde 5 m. ¿Con qué velocidad llega al suelo? (g = 9,8, sin rozamiento)',
             sol='<p>m·g·h = ½·m·v² → v = √(2 · 9,8 · 5) ≈ 9,9 m/s.</p><p class="sol-ok">≈ 9,9 m/s.</p>'),
        dict(t='Potencia', enun='Un motor sube 200 kg a 15 m en 30 s. ¿Qué potencia desarrolla?',
             sol='<p>W = 200 · 9,8 · 15 = 29 400 J; P = 29 400 / 30 = 980 W.</p><p class="sol-ok">980 W.</p>'),
        dict(t='Calor', enun='¿Cuánto calor hace falta para calentar 2 kg de agua de 20 °C a 70 °C?',
             sol='<p>Q = 2 · 4 180 · 50 = 418 000 J.</p><p class="sol-ok">418 kJ.</p>'),
    ],
    test=[
        dict(q='La unidad de potencia es el…', o=[
            ('vatio', True, 'J/s.'),
            ('julio', False, 'Energía.'),
            ('newton', False, 'Fuerza.'),
            ('kWh', False, 'Es energía.')]),
        dict(q='Si se duplica la velocidad, la energía cinética…', o=[
            ('se multiplica por 4', True, 'Depende de v².'),
            ('se duplica', False, 'No.'),
            ('no cambia', False, 'No.'),
            ('se divide entre 2', False, 'No.')]),
        dict(q='El calor se transmite en el vacío por…', o=[
            ('radiación', True, 'Así nos llega el calor del Sol.'),
            ('conducción', False, 'Necesita materia.'),
            ('convección', False, 'Necesita un fluido.'),
            ('no se transmite', False, 'Sí, por radiación.')]),
        dict(q='Una fuente de energía renovable es…', o=[
            ('la solar', True, 'No se agota.'),
            ('el carbón', False, 'Fósil.'),
            ('el gas natural', False, 'Fósil.'),
            ('el petróleo', False, 'Fósil.')]),
    ],
    trucos=['Ec con v², Ep con h.', 'Si no hay rozamiento, iguala energías arriba y abajo.', '1 kWh = 3,6 millones de julios.'],
    errores=['Confundir calor y temperatura.', 'Olvidar elevar v al cuadrado.', 'Pensar que el kWh es una potencia.'],
    videos=[('X1cyOu1iwds', 'Conservación de la energía mecánica', 'AntonioProfe')],
    mas=r'''<p>Mira la etiqueta de consumo de un electrodoméstico de tu casa y calcula cuánto cuesta usarlo un mes con el precio del kWh de tu factura.</p>''',
)
