from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Bebé', 'toma leche', AC), ('Niño o niña', 'va al cole', C3), ('Adulto', 'trabaja', C4), ('Persona mayor', 'cuenta historias', C6)], w=360, x2=154, size=16, label='Las etapas de la vida')
    f2 = tabla([('Antes', 'carta en papel', C4), ('Ahora', 'mensaje en el móvil', AC), ('Antes', 'lavar a mano', C4), ('Ahora', 'lavadora', AC)], w=360, x2=100, size=16, label='Antes y ahora')
    return [('Las etapas de la vida', f1, 'Todos pasamos por estas etapas.'),
            ('Antes y ahora', f2, 'Las cosas cambian con el tiempo.')]


T = dict(
    n=12, id='tiempo', titulo='El paso del tiempo', bloque='Sociedades y territorios', saberes=['C2', 'C3'],
    objetivo='Ordenar hechos en el tiempo (ayer, hoy, mañana), conocer las etapas de la vida, la historia de la familia y cómo han cambiado las cosas de antes a ahora.',
    flash=[
        'Ayer, hoy, mañana.',
        'Bebé, niño, adulto, persona mayor.',
        'Mi familia tiene una historia.',
        'Antes y ahora: las cosas cambian.',
        'Las fotos y los abuelos nos lo cuentan.',
    ],
    cero=[
        'Tus fotos de bebé muestran cómo has crecido.',
        'Tus abuelos jugaban a otros juegos.',
        'Los barrios de tu localidad han cambiado.',
    ],
    fondo=[
        ('Ayer, hoy y mañana', '<p>El tiempo pasa: lo que hicimos <b>ayer</b> es pasado; lo de <b>hoy</b>, presente; y lo de <b>mañana</b>, futuro. Usamos el <b>calendario</b> para contar los días.</p>'),
        ('Mi historia', '<p>Las personas pasamos por <b>etapas</b>: bebé, niño o niña, joven, adulto y persona mayor. Tu familia tiene una <b>historia</b>: dónde nacisteis, cómo se conocieron tus padres o abuelos…</p>'),
        ('Antes y ahora', '<p>Antes no había móviles ni lavadoras, y los niños jugaban a la comba, a las canicas o al escondite en la calle. Los <b>abuelos</b>, las <b>fotos antiguas</b> y los <b>museos</b> nos cuentan cómo era la vida antes.</p>\n<div class="box tip"><b>Entrevista</b> Pregunta a tus abuelos a qué jugaban cuando eran pequeños.</div>'),
    ],
    reel='c2p-t12-tiempo', sim=('tiempo', 'Etapas de la vida', 'Ordena las etapas de la vida y responde sobre antes y ahora.'),
    ejemplos=[
        dict(t='Ordenar', enun='Ordena: adulto, bebé, niño.',
             sol='<p>Del principio al final.</p><p class="sol-ok">Bebé, niño, adulto.</p>'),
        dict(t='Pasado', enun='«Ayer fui al parque.» ¿Es pasado, presente o futuro?',
             sol='<p>Ayer.</p><p class="sol-ok">Pasado.</p>'),
        dict(t='Antes', enun='¿Cómo se escribían antes las cartas?',
             sol='<p>Sin móvil.</p><p class="sol-ok">En papel, y se enviaban por correo.</p>'),
    ],
    test=[
        dict(q='Lo que pasó ayer es…', o=[
            ('pasado', True, 'Ya pasó.'),
            ('futuro', False, 'No.'),
            ('presente', False, 'No.'),
            ('nunca', False, 'No.')]),
        dict(q='La primera etapa de la vida es…', o=[
            ('bebé', True, 'Al nacer.'),
            ('adulto', False, 'No.'),
            ('persona mayor', False, 'No.'),
            ('joven', False, 'No.')]),
        dict(q='¿Quién puede contarnos cómo era antes nuestro pueblo?', o=[
            ('los abuelos', True, 'Lo vivieron.'),
            ('un bebé', False, 'No.'),
            ('nadie', False, 'No.'),
            ('un robot', False, 'No.')]),
        dict(q='Antes la ropa se lavaba…', o=[
            ('a mano', True, 'Sin lavadora.'),
            ('con robots', False, 'No.'),
            ('con el móvil', False, 'No.'),
            ('nunca', False, 'No.')]),
    ],
    trucos=['Ayer, hoy, mañana.', 'Fotos y abuelos: el pasado.'],
    errores=['Pensar que antes todo era igual que ahora.', 'Desordenar las etapas de la vida.', 'Confundir ayer y mañana.'],
    videos=[('xUcSp7mUCFs', 'El tiempo para niños: presente, pasado y futuro', 'Clases Particulares en Ávila')],
    mas='<p>Haz la línea del tiempo de tu vida con una foto o un dibujo de cada año.</p>',
)
