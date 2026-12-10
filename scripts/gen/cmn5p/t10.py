from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += f'<ellipse cx="210" cy="100" rx="160" ry="62" fill="none" stroke="{MU}" stroke-dasharray="5 5"/>'
    b += f'<circle cx="210" cy="100" r="26" fill="{C4}" opacity=".6"/>' + txt(210, 105, 'Sol', FG, 14, 'middle', True)
    for x, y, e, dy in ((50, 100, '21 dic', -18), (210, 162, '21 mar', 30), (370, 100, '21 jun', -18), (210, 38, '23 sep', -16)):
        b += f'<circle cx="{x}" cy="{y}" r="10" fill="{AC}" opacity=".75"/>' + txt(x, y + dy, e, AC, 12)
    b += txt(210, 200, 'traslación: 365 días · rotación: 24 horas', FG, 13, 'middle', True)
    f1 = svg(420, 210, b, 'Movimientos de la Tierra')
    rows = [('Reducir', 'comprar solo lo necesario', C6), ('Reutilizar', 'dar otra vida a las cosas', AC), ('Reciclar', 'amarillo, azul, verde, marrón', C2), ('Ahorrar agua', 'ducha corta, grifo cerrado', C3), ('Moverse', 'a pie, en bici o en transporte público', C4)]
    f2 = tabla(rows, x2=120, size=14.5, label='Vivir de forma sostenible')
    return [('Día, noche y estaciones', f1, 'Las estaciones se deben a la inclinación del eje de la Tierra, no a la distancia al Sol (esquema simplificado, para el hemisferio norte).'),
            ('Las 3 R y algo más', f2, 'Contenedores: amarillo (envases), azul (papel), verde (vidrio) y marrón (orgánico).')]


T = dict(
    n=10, id='planeta', titulo='La Tierra, el clima y la sostenibilidad', bloque='Sociedades y territorios', saberes=['C1', 'C4'],
    objetivo='Explicar los movimientos de la Tierra y sus consecuencias, distinguir tiempo y clima, conocer las causas y efectos del cambio climático y proponer acciones sostenibles relacionadas con los Objetivos de Desarrollo Sostenible.',
    flash=[
        'Rotación (24 h): día y noche. Traslación (365 días): año y estaciones.',
        'Tiempo: hoy. Clima: el tiempo habitual de muchos años.',
        'Cambio climático: el planeta se calienta por los gases de efecto invernadero.',
        '17 Objetivos de Desarrollo Sostenible (Agenda 2030).',
        'Reducir, reutilizar, reciclar.',
    ],
    cero=[
        'Cuando en España es de día, en Australia es de noche.',
        'El clima de Murcia es mediterráneo y seco.',
        'Cada pequeño gesto cuenta para cuidar el planeta.',
    ],
    fondo=[
        ('La Tierra en el universo', r'''<p>La Tierra es un planeta del <b>Sistema Solar</b>. Gira sobre sí misma (<b>rotación</b>, un día) y alrededor del Sol (<b>traslación</b>, un año). Como su eje está inclinado, los rayos del Sol llegan más o menos directos según la época: así se forman las <b>estaciones</b>.</p>
<p>La Tierra tiene capas: <b>atmósfera</b> (aire), <b>hidrosfera</b> (agua), <b>geosfera</b> (rocas) y <b>biosfera</b> (seres vivos).</p>'''),
        ('Tiempo, clima y cambio climático', r'''<p>El <b>tiempo atmosférico</b> es lo que pasa hoy: llueve, hace sol. El <b>clima</b> es el tiempo habitual de un lugar durante muchos años. La Región de Murcia tiene clima <b>mediterráneo</b>, con veranos muy calurosos y pocas lluvias, a veces torrenciales (gota fría o DANA).</p>
<p>El <b>cambio climático</b> es el calentamiento del planeta por los gases que emitimos al quemar petróleo, carbón y gas. Provoca más olas de calor, sequías y subida del nivel del mar.</p>'''),
        ('Desarrollo sostenible', r'''<p>Desarrollo sostenible es cubrir nuestras necesidades sin estropear el planeta para las generaciones futuras. La ONU aprobó en 2015 los <b>17 Objetivos de Desarrollo Sostenible</b>: acabar con la pobreza, educación de calidad, igualdad, agua limpia, energía limpia, acción por el clima…</p>
<div class="box key"><b>Idea clave</b> Consumir de forma responsable es preguntarse: ¿lo necesito?, ¿de dónde viene?, ¿qué pasará cuando lo tire?</div>'''),
    ],
    reel='c5p-t10-planeta', sim=('huella', 'Calcula tu huella', 'Mueve los deslizadores según los hábitos de tu familia y mira cuánto CO₂ se emite y cómo reducirlo.'),
    ejemplos=[
        dict(t='Movimientos', enun='¿Por qué hay día y noche?',
             sol='<p>La Tierra gira sobre sí misma.</p><p class="sol-ok">Por la rotación: la mitad que mira al Sol tiene día y la otra, noche.</p>'),
        dict(t='Tiempo o clima', enun='«En Murcia los veranos son muy calurosos». ¿Tiempo o clima?',
             sol='<p>Habla de lo habitual, no de un día.</p><p class="sol-ok">Clima.</p>'),
        dict(t='ODS', enun='Propón una acción del colegio para el ODS 13, «Acción por el clima».',
             sol='<p>Algo que reduzca emisiones.</p><p class="sol-ok">Organizar un día de «al cole andando o en bici».</p>'),
    ],
    test=[
        dict(q='La traslación de la Tierra dura…', o=[
            ('un año', True, 'Unos 365 días.'),
            ('un día', False, 'Eso es la rotación.'),
            ('un mes', False, 'No.'),
            ('una semana', False, 'No.')]),
        dict(q='¿Qué gas aumenta el efecto invernadero al quemar combustibles?', o=[
            ('el dióxido de carbono', True, 'CO₂.'),
            ('el oxígeno', False, 'No.'),
            ('el nitrógeno', False, 'No.'),
            ('el helio', False, 'No.')]),
        dict(q='En el contenedor amarillo van…', o=[
            ('envases de plástico, latas y briks', True, 'Envases ligeros.'),
            ('botellas de vidrio', False, 'Van al verde.'),
            ('periódicos', False, 'Van al azul.'),
            ('restos de fruta', False, 'Van al marrón.')]),
        dict(q='¿Cuántos Objetivos de Desarrollo Sostenible hay?', o=[
            ('17', True, 'Agenda 2030.'),
            ('5', False, 'No.'),
            ('10', False, 'No.'),
            ('30', False, 'Es 2030 el año, no el número.')]),
    ],
    trucos=['Rotación = ruleta que gira sobre sí misma.', 'Tiempo = hoy; clima = siempre.'],
    errores=['Pensar que en verano la Tierra está más cerca del Sol.', 'Confundir tiempo y clima.', 'Tirar el vidrio al amarillo.'],
    videos=[('FLVCLv3LdUs', 'Objetivos de Desarrollo Sostenible: ¿qué son los ODS?', 'Smile and Learn - Español')],
    mas=r'''<p>Haz durante un mes un diario del tiempo con temperatura y lluvia. En ESO estudiarás los climas del mundo y los climogramas.</p>''',
)
