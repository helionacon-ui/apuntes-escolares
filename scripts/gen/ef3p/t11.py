from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Proteger', ['que no haya', 'más peligro'], C3), ('Avisar', ['al adulto', 'y al 112'], C4), ('Socorrer', ['ayudar si', 'sabes hacerlo'], C6)],
               label='Conducta PAS', bw=130, gap=26, h=78, size=14.5)
    rows = [('Torcedura', 'reposo, frío con un paño', C3), ('Herida pequeña', 'lavar con agua y jabón', AC), ('Sangre de nariz', 'cabeza hacia delante, apretar', C4), ('Golpe de calor', 'sombra, agua, avisar', C5)]
    f2 = tabla(rows, x2=160, size=15, label='Pequeños accidentes')
    return [('Si pasa algo', f1, 'Al llamar al 112: qué pasa, dónde, cuántas personas. No cuelgues hasta que te lo digan.'),
            ('Qué hacer', f2, 'Ante cualquier duda, avisa a un adulto.')]


T = dict(
    n=11, id='seguridad', titulo='Seguridad y primeros auxilios', bloque='Organización y gestión de la actividad física', saberes=['B2', 'B1'],
    objetivo='Prevenir accidentes al jugar y hacer deporte, usar el material con seguridad y saber qué hacer ante un pequeño accidente: avisar a un adulto y llamar al 112.',
    flash=[
        'Usar el material como se debe.',
        'Casco en la bici y el patinete.',
        'Ante un accidente: Proteger, Avisar, Socorrer.',
        'Teléfono de emergencias: 112.',
        'Avisar siempre a un adulto.',
    ],
    cero=[
        'Un banco mal colocado puede hacer tropezar a alguien.',
        'Si un compañero se cae, avisa al profesor.',
        'El 112 funciona en toda Europa.',
    ],
    fondo=[
        ('Prevenir', '<p>Para evitar accidentes: calentar, usar ropa y zapatillas adecuadas, colocar y recoger bien el material, no empujar y respetar las normas. En bici o patinete, <b>casco</b> siempre.</p>'),
        ('Qué hacer: PAS', '<p>Si alguien se hace daño: <b>Proteger</b> (que no haya más peligro), <b>Avisar</b> (a un adulto o al <b>112</b>) y <b>Socorrer</b> (solo lo que sepas: tranquilizar, no mover si se ha dado un golpe fuerte).</p>'),
        ('Pequeñas heridas', '<p>Una rozadura se lava con <b>agua y jabón</b>. Un golpe se calma con <b>frío</b> (hielo envuelto en un paño). Siempre con un adulto.</p>\n<div class="box tip"><b>Aprende</b> Tu dirección y el 112: pueden ser muy útiles en una emergencia.</div>'),
    ],
    reel='e3p-t11-seguridad', sim=('pas', '¿Qué harías?', 'Lee cada situación y elige cómo actuar.'),
    ejemplos=[
        dict(t='PAS', enun='Un compañero se cae en el patio y no se levanta. ¿Qué haces primero?',
             sol='<p>Proteger y avisar.</p><p class="sol-ok">Pido a los demás que no lo pisen y aviso enseguida a un profesor.</p>'),
        dict(t='Herida', enun='¿Cómo se limpia una rozadura en la rodilla?',
             sol='<p>Limpiar.</p><p class="sol-ok">Con agua y jabón, con ayuda de un adulto.</p>'),
        dict(t='112', enun='¿Qué dices al llamar al 112?',
             sol='<p>Datos claros.</p><p class="sol-ok">Qué ha pasado, dónde estamos y cómo está la persona.</p>'),
    ],
    test=[
        dict(q='El teléfono de emergencias es…', o=[
            ('112', True, 'En toda Europa.'),
            ('911', False, 'Es en otros países.'),
            ('010', False, 'No.'),
            ('123', False, 'No.')]),
        dict(q='PAS significa…', o=[
            ('Proteger, Avisar, Socorrer', True, 'En ese orden.'),
            ('Parar, Andar, Saltar', False, 'No.'),
            ('Pedir, Ayudar, Salir', False, 'No.'),
            ('Pensar, Atar, Subir', False, 'No.')]),
        dict(q='En bici hay que llevar…', o=[
            ('casco', True, 'Protege la cabeza.'),
            ('chanclas', False, 'No.'),
            ('auriculares', False, 'No.'),
            ('nada', False, 'No.')]),
        dict(q='Para un golpe usamos…', o=[
            ('frío', True, 'Hielo envuelto en un paño.'),
            ('calor', False, 'No.'),
            ('tierra', False, 'No.'),
            ('nada', False, 'Mejor frío.')]),
    ],
    trucos=['PAS: Proteger, Avisar, Socorrer.', '112 + dónde + qué pasa.'],
    errores=['Mover a alguien que se ha dado un golpe fuerte.', 'Jugar con el material de forma peligrosa.', 'No avisar a un adulto.'],
    videos=[('EtdYprHNfWA', 'Jóvenes seguros: la conducta PAS', 'Fundación Mapfre')],
    mas='<p>Aprende con tu familia tu dirección completa y practica cómo sería una llamada al 112 (sin llamar).</p>',
)
