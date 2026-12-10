from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Cooperar', 'ayudarnos para ganar', C6), ('Equipos', 'unos contra otros', AC), ('Turnos', 'esperar a que me toque', C3)], w=360, x2=106, size=16, label='Jugar juntos')
    f2 = tabla([('Respeto', 'las normas', AC), ('Felicito', 'al que gana', C3), ('Ayudo', 'al que se cae', C6), ('Incluyo', 'a todos', C4)], w=360, x2=106, size=16, label='Juego limpio')
    return [('Jugar juntos', f1, 'En un equipo todos importan.'),
            ('Juego limpio', f2, 'Lo importante es jugar y divertirse.')]


T = dict(
    n=7, id='juego-limpio', titulo='Jugamos con normas y en equipo', bloque='Juegos', saberes=['C2', 'D1'],
    objetivo='Jugar en equipo respetando las normas, cooperar con los compañeros, aceptar ganar y perder y dejar que todos jueguen.',
    flash=[
        'Normas: las cumplimos todos.',
        'Cooperar: nos ayudamos.',
        'Ganar y perder es parte del juego.',
        'Todos juegan.',
        'Felicita y da la mano.',
    ],
    cero=[
        'En el pilla-pilla, si te tocan, la ligas tú.',
        'En un relevo, todo el equipo corre.',
        'Al final del partido, nos damos la mano.',
    ],
    fondo=[
        ('Las normas', '<p>Todos los juegos tienen <b>normas</b>. Las cumplimos aunque estemos perdiendo. Si no estamos de acuerdo, lo hablamos con calma.</p>'),
        ('En equipo', '<p>En los juegos de <b>equipo</b> nos pasamos la pelota y nos ayudamos. En los juegos de <b>cooperación</b>, todos juntos conseguimos un reto: ¡nadie pierde!</p>'),
        ('Ganar y perder', '<p>A veces ganamos y a veces perdemos. Si ganamos, no nos burlamos; si perdemos, <b>felicitamos</b> al otro equipo. Y siempre dejamos <b>jugar a todos</b>, chicos y chicas.</p>\n<div class="box tip"><b>Reto</b> En casa, haced un puzle o una torre de cojines entre todos: un juego de cooperación.</div>'),
    ],
    reel='e2p-t7-equipo', sim=('normas', 'Juego limpio', 'Elige qué harías en cada situación del juego.'),
    ejemplos=[
        dict(t='Perder', enun='Tu equipo pierde 3 a 1. ¿Qué haces?',
             sol='<p>Juego limpio.</p><p class="sol-ok">Felicito al otro equipo y sigo con ganas.</p>'),
        dict(t='Incluir', enun='Una niña está sola mirando. ¿Qué haces?',
             sol='<p>Todos juegan.</p><p class="sol-ok">La invito a jugar.</p>'),
        dict(t='Normas', enun='Te han tocado en el pilla-pilla. ¿Qué haces?',
             sol='<p>Cumplir.</p><p class="sol-ok">Me toca pillar a mí.</p>'),
    ],
    test=[
        dict(q='Cooperar es…', o=[
            ('ayudarnos para conseguir algo', True, 'Juntos.'),
            ('pelearse', False, 'No.'),
            ('jugar solo', False, 'No.'),
            ('hacer trampas', False, 'No.')]),
        dict(q='Si pierdo…', o=[
            ('felicito al ganador', True, 'Deportividad.'),
            ('me enfado', False, 'No.'),
            ('culpo a otros', False, 'No.'),
            ('lloro siempre', False, 'No.')]),
        dict(q='En el juego…', o=[
            ('jugamos todos', True, 'Inclusión.'),
            ('solo los rápidos', False, 'No.'),
            ('solo los chicos', False, 'No.'),
            ('solo mis amigos', False, 'No.')]),
        dict(q='Las normas se cumplen…', o=[
            ('siempre', True, 'Aunque pierda.'),
            ('solo si gano', False, 'No.'),
            ('nunca', False, 'No.'),
            ('a veces', False, 'No.')]),
    ],
    trucos=['Normas, equipo y respeto.', 'Ganar y perder, con alegría.'],
    errores=['Hacer trampas.', 'Burlarse del que pierde.', 'Dejar a alguien sin jugar.'],
    videos=[('5vQuvVQhnHc', 'Deportes para niños: fútbol, voleibol, tenis y béisbol (reglas básicas)', 'Smile and Learn - Español')],
    mas='<p>Inventad en familia un juego nuevo con sus normas y jugadlo.</p>',
)
