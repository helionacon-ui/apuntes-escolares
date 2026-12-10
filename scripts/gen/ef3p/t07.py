from svgs import *
from ._fig import tabla


def figs():
    b = f'<rect x="10" y="10" width="380" height="180" rx="6" fill="{C6}" opacity=".12" stroke="{C6}"/>' + line(200, 10, 200, 190, C6, 1.5)
    for x, y in ((110, 60), (150, 140), (250, 100)):
        b += f'<circle cx="{x}" cy="{y}" r="11" fill="{AC}"/>'
    for x, y in ((230, 60), (300, 140), (330, 80)):
        b += f'<circle cx="{x}" cy="{y}" r="11" fill="{C4}"/>'
    b += f'<circle cx="250" cy="100" r="5" fill="#fff"/>'
    b += f'<path d="M150 140 L230 160" stroke="{AC}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ara)"/>'
    b = arrow_defs() + b
    b += txt(240, 180, 'desmarque', AC, 12, 'middle', True) + txt(105, 35, 'ataque', AC, 12, 'middle', True) + txt(330, 35, 'defensa', C4, 12, 'middle', True)
    f1 = svg(400, 200, b, 'Atacar y defender')
    rows = [('Atacar', 'conservar el balón, avanzar, marcar', AC), ('Desmarcarse', 'buscar espacio libre para recibir', C2), ('Defender', 'recuperar el balón, proteger la meta', C4),
            ('Marcar', 'estar cerca de tu par', C5), ('Ayudar', 'cubrir a un compañero superado', C3)]
    f2 = tabla(rows, x2=140, size=15, label='Principios del juego')
    return [('Un equipo con balón', f1, 'Quien no tiene el balón también juega: se mueve a un espacio libre.'),
            ('Ideas tácticas', f2, 'Sirven para fútbol, baloncesto, balonmano, hockey y muchos juegos.')]


T = dict(
    n=7, id='equipo', titulo='Juegos y deportes de equipo', bloque='Resolución de problemas en situaciones motrices', saberes=['C2', 'C1'],
    objetivo='Jugar en equipo pasando, desmarcándose y defendiendo, entender cuándo atacamos y cuándo defendemos y practicar juegos predeportivos con reglas sencillas.',
    flash=[
        'Atacar: tenemos el balón.',
        'Defender: lo tiene el otro equipo.',
        'Pasar a quien está libre.',
        'Desmarcarse: buscar un sitio libre.',
        'Cooperar con los compañeros.',
    ],
    cero=[
        'En balón tiro hay que pasar rápido para no ser alcanzado.',
        'Si un compañero está libre, pásale el balón.',
        'Al perder el balón, todos defendemos.',
    ],
    fondo=[
        ('Atacar y defender', '<p>Cuando nuestro equipo tiene el balón, <b>atacamos</b>: intentamos avanzar y marcar. Cuando lo tiene el otro equipo, <b>defendemos</b>: intentamos recuperarlo y que no marquen.</p>'),
        ('Pasar y desmarcarse', '<p>El <b>pase</b> es la forma más rápida de avanzar. Para recibirlo, hay que <b>desmarcarse</b>: moverse a un espacio libre, lejos del defensor. Si todos se juntan alrededor del balón, el juego no funciona.</p>'),
        ('Jugar juntos', '<p>Los juegos de equipo enseñan a <b>cooperar</b>: animar, dar oportunidades a todos y no acaparar el balón. Juegos como el balón tiro, el pañuelo o los diez pases son la base de deportes como el baloncesto o el balonmano.</p>\n<div class="box tip"><b>Juego de los diez pases</b> Un equipo intenta dar diez pases seguidos; el otro, interceptarlos.</div>'),
    ],
    reel='e3p-t7-equipo', sim=('tactica', '¿Qué harías?', 'Lee cada situación de juego y elige la mejor decisión.'),
    ejemplos=[
        dict(t='Decisión', enun='Tienes el balón y un defensor delante, y tu compañera está libre. ¿Qué haces?',
             sol='<p>Busca la opción libre.</p><p class="sol-ok">Le paso el balón.</p>'),
        dict(t='Desmarque', enun='¿Qué haces si tu equipo tiene el balón y tú estás tapado?',
             sol='<p>Moverse.</p><p class="sol-ok">Me muevo a un espacio libre para recibir.</p>'),
        dict(t='Defensa', enun='El otro equipo recupera el balón. ¿Qué hace tu equipo?',
             sol='<p>Cambia el papel.</p><p class="sol-ok">Volver y defender para recuperarlo.</p>'),
    ],
    test=[
        dict(q='Atacamos cuando…', o=[
            ('nuestro equipo tiene el balón', True, 'Buscamos marcar.'),
            ('lo tiene el rival', False, 'Entonces defendemos.'),
            ('el árbitro pita', False, 'No.'),
            ('descansamos', False, 'No.')]),
        dict(q='Desmarcarse es…', o=[
            ('moverse a un espacio libre', True, 'Para recibir.'),
            ('quedarse quieto', False, 'No.'),
            ('chutar fuerte', False, 'No.'),
            ('quitar el balón', False, 'Eso es defender.')]),
        dict(q='La forma más rápida de avanzar es…', o=[
            ('pasar el balón', True, 'Va más rápido que tú.'),
            ('botar siempre', False, 'Más lento.'),
            ('quedarse con el balón', False, 'No.'),
            ('tirar el balón fuera', False, 'No.')]),
        dict(q='En un equipo…', o=[
            ('todos participamos', True, 'Cooperación.'),
            ('juega solo el mejor', False, 'No.'),
            ('se grita a quien falla', False, 'No.'),
            ('no se pasa', False, 'No.')]),
    ],
    trucos=['Pasa y muévete.', 'Balón nuestro: ataque. Balón suyo: defensa.'],
    errores=['Ir todos detrás del balón.', 'No pasar nunca.', 'Culpar a un compañero.'],
    videos=[('5vQuvVQhnHc', 'Deportes para niños: fútbol, voleibol, tenis y béisbol (reglas básicas)', 'Smile and Learn - Español')],
    mas='<p>Juega con amigos a los diez pases en el parque y cambiad los equipos cada partida.</p>',
)
