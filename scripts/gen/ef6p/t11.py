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
    objetivo='Prevenir accidentes en la actividad física, aplicar la conducta PAS, saber llamar al 112 y actuar ante pequeñas lesiones mientras llega un adulto.',
    flash=[
        'PAS: Proteger, Avisar, Socorrer.',
        '112: emergencias, gratis y desde cualquier teléfono.',
        'Torcedura: reposo y frío envuelto en un paño.',
        'Sangre de nariz: cabeza hacia delante.',
        'Prevenir: calentar, material en buen estado, normas.',
    ],
    cero=[
        'Si un compañero se cae, lo primero es que no te pase nada a ti.',
        'El 112 funciona aunque el móvil no tenga saldo.',
        'Atarse bien las zapatillas evita muchas caídas.',
    ],
    fondo=[
        ('Prevenir', r'''<p>Muchos accidentes se evitan: calentar, revisar el material, atarse las zapatillas, seguir las normas del juego, no empujar y respetar las zonas de lanzamiento. Quítate pulseras, relojes y collares en clase de EF.</p>'''),
        ('La conducta PAS', r'''<p>Ante un accidente: <b>Proteger</b> (que no haya más peligro, ni para ti ni para la persona herida), <b>Avisar</b> (a un adulto y, si es grave, al <b>112</b>) y <b>Socorrer</b> (ayudar solo en lo que sepas). Al llamar al 112 di <b>qué ha pasado</b>, <b>dónde</b> estás y <b>cuántas personas</b> hay.</p>'''),
        ('Pequeñas lesiones', r'''<p>En una <b>torcedura</b>: reposo y frío envuelto en un paño, nunca hielo directo. En una <b>herida pequeña</b>: lavar con agua y jabón y tapar. Si <b>sangra la nariz</b>: cabeza hacia delante y apretar la nariz unos minutos. Con <b>mucho calor</b>: sombra, agua y avisar.</p>
<div class="box tip"><b>Idea</b> En ESO aprenderás la reanimación cardiopulmonar (RCP) y el uso del desfibrilador.</div>'''),
    ],
    reel='e6p-t11-seguridad', sim=('pas', '¿Qué harías?', 'Lee cada situación y elige cómo actuar.'),
    ejemplos=[
        dict(t='PAS', enun='En el parque, un niño se cae del columpio y no se levanta. ¿Qué haces?',
             sol='<p>Proteger, avisar, socorrer.</p><p class="sol-ok">Paro los columpios cercanos, aviso a un adulto (y al 112 si hace falta) y me quedo con él sin moverlo.</p>'),
        dict(t='112', enun='¿Qué dices al llamar al 112?',
             sol='<p>Información clara.</p><p class="sol-ok">Qué ha pasado, dónde estamos exactamente y cuántas personas están heridas.</p>'),
        dict(t='Torcedura', enun='Te tuerces el tobillo jugando. ¿Qué haces?',
             sol='<p>No forzar.</p><p class="sol-ok">Parar, avisar al profesor, reposo y frío envuelto en un paño.</p>'),
    ],
    test=[
        dict(q='PAS significa…', o=[
            ('Proteger, Avisar, Socorrer', True, 'En ese orden.'),
            ('Pasar, Atrapar, Saltar', False, 'No.'),
            ('Parar, Andar, Subir', False, 'No.'),
            ('Pedir, Abrir, Sentar', False, 'No.')]),
        dict(q='El teléfono de emergencias es el…', o=[
            ('112', True, 'En toda Europa.'),
            ('123', False, 'No.'),
            ('911', False, 'Es de otros países.'),
            ('000', False, 'No.')]),
        dict(q='Si sangra la nariz…', o=[
            ('cabeza hacia delante y apretar', True, 'Para no tragar sangre.'),
            ('cabeza hacia atrás', False, 'Se traga sangre.'),
            ('correr', False, 'No.'),
            ('sonarse fuerte', False, 'No.')]),
        dict(q='Para una torcedura usamos…', o=[
            ('frío envuelto en un paño', True, 'Nunca directo.'),
            ('calor fuerte', False, 'No.'),
            ('masaje fuerte', False, 'No.'),
            ('seguir jugando', False, 'No.')]),
    ],
    trucos=['PAS: «Primero Asegura, luego Socorre».', '112: qué, dónde y cuántos.'],
    errores=['Mover a alguien que se ha dado un golpe fuerte.', 'Echar la cabeza atrás si sangra la nariz.', 'Poner hielo directamente en la piel.'],
    videos=[('EtdYprHNfWA', 'Jóvenes seguros: la conducta PAS', 'Fundación Mapfre')],
    mas=r'''<p>Aprende de memoria tu dirección completa: es lo primero que te pedirán en el 112. Repasa con tu familia dónde está el botiquín de casa.</p>''',
)
