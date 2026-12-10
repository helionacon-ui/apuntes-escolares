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
    n=7, id='equipo', titulo='Deportes de equipo: atacar y defender', bloque='Resolución de problemas en situaciones motrices', saberes=['C2', 'C1'],
    objetivo='Aplicar principios tácticos sencillos de ataque y defensa en juegos y deportes colectivos y de adversario, tomando decisiones rápidas y colaborando con el equipo.',
    flash=[
        'Atacar: conservar el balón, avanzar y conseguir el objetivo.',
        'Desmarcarse: ir a un espacio libre para recibir.',
        'Defender: recuperar el balón y proteger la meta.',
        'Pasar al compañero libre es mejor que regatear a todos.',
        'Deportes de adversario: enviar el móvil lejos del rival.',
    ],
    cero=[
        'Si todos corren detrás del balón, nadie está libre para recibir.',
        'En bádminton, si tu rival está en la red, juega al fondo de su pista.',
        'Al perder el balón, todos ayudan a defender.',
    ],
    fondo=[
        ('En ataque', r'''<p>Cuando tu equipo tiene el balón, el objetivo es <b>conservarlo</b>, <b>avanzar</b> y <b>marcar</b>. Si no lo tienes, <b>desmárcate</b>: ve a un espacio libre donde tu compañero pueda pasarte. Ocupar todo el ancho del campo (<b>amplitud</b>) hace que la defensa se abra.</p>'''),
        ('En defensa', r'''<p>Sin balón, el equipo intenta <b>recuperarlo</b> y <b>proteger su meta</b>. Cada uno puede <b>marcar</b> a un rival (defensa individual) o cuidar una zona (defensa en zona). Si un compañero es superado, otro le <b>ayuda</b>.</p>'''),
        ('Deportes de adversario', r'''<p>En el bádminton, la pala o el tenis, el objetivo es enviar la pelota o el volante a donde el rival no llegue: lejos de él, a los lados o al fondo. Después de golpear, vuelve al centro de tu pista.</p>
<div class="box tip"><b>Idea</b> Antes de recibir, mira: ¿dónde están tus compañeros y los rivales?</div>'''),
    ],
    reel='e6p-t7-equipo', sim=('tactica', '¿Qué harías?', 'Lee cada situación de juego y elige la mejor decisión táctica.'),
    ejemplos=[
        dict(t='Ataque', enun='Tienes el balón, dos rivales delante y un compañero libre a tu lado. ¿Qué haces?',
             sol='<p>Aprovecha la superioridad.</p><p class="sol-ok">Pasar al compañero libre.</p>'),
        dict(t='Defensa', enun='Tu equipo pierde el balón en el campo rival. ¿Qué hacéis?',
             sol='<p>Cambiar de ataque a defensa rápido.</p><p class="sol-ok">Presionar al que tiene el balón o volver rápido a defender.</p>'),
        dict(t='Bádminton', enun='Tu rival está en el fondo de su pista. ¿Dónde envías el volante?',
             sol='<p>Lejos de donde está.</p><p class="sol-ok">Corto, cerca de la red.</p>'),
    ],
    test=[
        dict(q='Desmarcarse es…', o=[
            ('ir a un espacio libre para recibir', True, 'Sin balón.'),
            ('quedarse quieto', False, 'No.'),
            ('marcar gol', False, 'No.'),
            ('quitar el balón', False, 'Eso es defender.')]),
        dict(q='Con un compañero libre y dos rivales delante, lo mejor es…', o=[
            ('pasar al compañero', True, 'Superioridad.'),
            ('regatear a los dos', False, 'Arriesgado.'),
            ('tirar desde lejos', False, 'Poco eficaz.'),
            ('parar el juego', False, 'No.')]),
        dict(q='Ayudar en defensa es…', o=[
            ('cubrir a un compañero que ha sido superado', True, 'Trabajo de equipo.'),
            ('dejar pasar al rival', False, 'No.'),
            ('irse al ataque', False, 'No.'),
            ('protestar', False, 'No.')]),
        dict(q='En bádminton conviene enviar el volante…', o=[
            ('lejos del rival', True, 'Donde no llegue.'),
            ('a su raqueta', False, 'Se lo pones fácil.'),
            ('fuera', False, 'Pierdes el punto.'),
            ('siempre al mismo sitio', False, 'Te leerá.')]),
    ],
    trucos=['Sin balón: «pase y me muevo».', 'Mira antes de recibir.'],
    errores=['Ir todos detrás del balón.', 'No volver a defender al perderlo.', 'Quedarse parado tras pasar.'],
    videos=[('5vQuvVQhnHc', 'Deportes para niños: fútbol, voleibol, tenis y béisbol (reglas básicas)', 'Smile and Learn - Español')],
    mas=r'''<p>Mira un partido de balonmano o de baloncesto con tu familia y fíjate en los desmarques. En ESO estudiarás sistemas de juego.</p>''',
)
