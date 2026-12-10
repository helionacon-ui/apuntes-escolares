from svgs import *
from ._fig import tabla


def figs():
    rows = [('Solar', 'del Sol: placas fotovoltaicas', C4), ('Eólica', 'del viento: aerogeneradores', AC), ('Hidráulica', 'del agua de los ríos: presas', C2), ('Biomasa', 'de restos vegetales', C6), ('Petróleo, gas, carbón', 'no renovables: se agotan y contaminan', C5)]
    f1 = tabla(rows, x2=170, size=14, label='Fuentes de energía')
    rows2 = [('Luz', 'viaja en línea recta, muy rápido', C4), ('Reflexión', 'rebota en un espejo', AC), ('Refracción', 'se desvía al cambiar de medio', C2), ('Sonido', 'vibración que necesita un medio', C3), ('Eco', 'sonido que rebota y vuelve', C5)]
    f2 = tabla(rows2, x2=110, size=15, label='Luz y sonido')
    return [('Renovables y no renovables', f1, 'La Región de Murcia tiene muchas horas de sol: ideal para la energía solar.'),
            ('Dos formas de energía que percibimos', f2, 'El sonido no viaja en el vacío: en el espacio no se oiría una explosión.')]


T = dict(
    n=7, id='energia', titulo='La energía, la luz y el sonido', bloque='Cultura científica', saberes=['A4', 'C4'],
    objetivo='Reconocer formas de energía y sus transformaciones, distinguir fuentes renovables y no renovables, proponer formas de ahorrar energía y describir propiedades de la luz y del sonido.',
    flash=[
        'La energía permite producir cambios.',
        'Formas: eléctrica, luminosa, térmica, sonora, química, de movimiento.',
        'Renovables: solar, eólica, hidráulica, biomasa.',
        'No renovables: petróleo, gas natural, carbón.',
        'Luz: reflexión y refracción. Sonido: vibraciones, eco.',
    ],
    cero=[
        'Una bombilla transforma energía eléctrica en luz y calor.',
        'Los alimentos nos dan energía química.',
        'Si pones la oreja en la mesa y alguien da golpes, oyes mejor: el sonido viaja por los sólidos.',
    ],
    fondo=[
        ('Formas y transformaciones', r'''<p>La energía no se crea ni se destruye: se <b>transforma</b>. En una placa solar, la energía luminosa se transforma en eléctrica; en un ventilador, la eléctrica en movimiento; en tu cuerpo, la química de los alimentos en movimiento y calor.</p>'''),
        ('Fuentes de energía', r'''<p>Las <b>renovables</b> no se agotan y contaminan poco: solar, eólica, hidráulica, biomasa. Las <b>no renovables</b> se agotan y al quemarse emiten gases que calientan el planeta: petróleo, carbón, gas natural.</p>
<p>Ahorrar: apaga luces, usa la luz natural, desenchufa aparatos, camina o ve en bici.</p>'''),
        ('Luz y sonido', r'''<p>La <b>luz</b> viaja en línea recta. Los cuerpos <b>opacos</b> no la dejan pasar (forman sombra), los <b>translúcidos</b> la dejan pasar en parte y los <b>transparentes</b>, toda. Se <b>refleja</b> en los espejos y se <b>refracta</b> al pasar del aire al agua (por eso un lápiz en un vaso parece roto). La luz blanca contiene todos los colores: el arcoíris.</p>
<p>El <b>sonido</b> se produce por vibraciones y necesita un medio (aire, agua, sólidos). Tiene <b>intensidad</b> (fuerte o débil), <b>tono</b> (agudo o grave) y <b>timbre</b>.</p>
<div class="box trap"><b>Cuidado</b> El ruido fuerte daña el oído: modera el volumen de los auriculares.</div>'''),
    ],
    reel='c5p-t7-energia', sim=('energias', '¿Renovable o no?', 'Clasifica cada fuente de energía y descubre cómo se aprovecha.'),
    ejemplos=[
        dict(t='Transformación', enun='¿Qué transformación de energía hace una radio a pilas?',
             sol='<p>Las pilas guardan energía química.</p><p class="sol-ok">Química → eléctrica → sonora.</p>'),
        dict(t='Luz', enun='¿Por qué se forma tu sombra en el suelo?',
             sol='<p>Tu cuerpo es opaco.</p><p class="sol-ok">Porque tu cuerpo no deja pasar la luz, que viaja en línea recta.</p>'),
        dict(t='Ahorro', enun='Propón tres formas de ahorrar energía en clase.',
             sol='<p>Piensa en luz, aparatos y ventanas.</p><p class="sol-ok">Apagar luces al salir, aprovechar la luz del sol y cerrar ventanas con la calefacción puesta.</p>'),
    ],
    test=[
        dict(q='¿Cuál es una energía renovable?', o=[
            ('la eólica', True, 'El viento no se agota.'),
            ('el petróleo', False, 'Se agota.'),
            ('el carbón', False, 'Se agota.'),
            ('el gas natural', False, 'Se agota.')]),
        dict(q='Un cuerpo que no deja pasar la luz es…', o=[
            ('opaco', True, 'Forma sombra.'),
            ('transparente', False, 'Deja pasar toda la luz.'),
            ('translúcido', False, 'Deja pasar parte.'),
            ('brillante', False, 'No es la palabra.')]),
        dict(q='El sonido NO puede viajar por…', o=[
            ('el vacío', True, 'Necesita un medio.'),
            ('el aire', False, 'Sí viaja.'),
            ('el agua', False, 'Sí viaja.'),
            ('la madera', False, 'Sí viaja.')]),
        dict(q='En una placa solar la energía luminosa se transforma en…', o=[
            ('eléctrica', True, 'Para encender aparatos.'),
            ('sonora', False, 'No.'),
            ('química', False, 'No directamente.'),
            ('nuclear', False, 'No.')]),
    ],
    trucos=['Renovable = se renueva (sol, viento, agua).', 'Tono agudo: pajarito; grave: tambor.'],
    errores=['Decir que la energía «se gasta» y desaparece.', 'Confundir reflexión y refracción.', 'Pensar que el sonido viaja en el vacío.'],
    videos=[('aINlFT1m-sM', 'Tipos de energías: renovables y no renovables', 'Smile and Learn - Español')],
    mas=r'''<p>Construye un teléfono con dos vasos y un hilo y comprueba cómo viaja el sonido. En ESO estudiarás la energía, la luz y el sonido con fórmulas.</p>''',
)
