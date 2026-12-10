from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i in range(8):
        x = 30 + i * 48
        fuerte = i in (0, 4)
        b += f'<circle cx="{x}" cy="50" r="{18 if fuerte else 12}" fill="{AC if fuerte else C3}" opacity=".7"/>' + txt(x, 55, str(i + 1), FG, 14, 'middle', True)
    b += txt(200, 100, 'un «ocho»: 8 pulsos para un paso de baile', MU, 13)
    f1 = svg(400, 115, b, 'Contar en ochos')
    rows = [('Gesto', 'cara y manos', C4), ('Postura', 'cómo colocas el cuerpo', C3), ('Espacio', 'cerca, lejos, arriba, abajo', AC), ('Tiempo', 'rápido, lento, al ritmo', C2), ('Energía', 'fuerte o suave', C5)]
    f2 = tabla(rows, x2=120, size=15, label='Herramientas de la expresión')
    return [('El ritmo del baile', f1, 'Las coreografías se cuentan de 8 en 8: «5, 6, 7, 8… ¡y empieza!».'),
            ('Comunicar con el cuerpo', f2, 'Con el cuerpo se puede contar una historia sin palabras.')]


T = dict(
    n=9, id='expresion', titulo='Expresión corporal y danza', bloque='Manifestaciones de la cultura motriz', saberes=['E2', 'E1'],
    objetivo='Expresar emociones y personajes con el cuerpo y el gesto, moverse siguiendo el ritmo de la música y aprender danzas sencillas, también tradicionales.',
    flash=[
        'El cuerpo comunica sin palabras.',
        'Gestos y caras para expresar emociones.',
        'Seguir el ritmo de la música.',
        'La música de baile se cuenta de 8 en 8.',
        'Danzas tradicionales y de otros países.',
    ],
    cero=[
        'Puedes imitar a un animal sin decir nada.',
        'En la parranda murciana se baila en parejas.',
        'Al bailar, contamos «uno, dos, tres… ocho».',
    ],
    fondo=[
        ('Expresar con el cuerpo', '<p>Con el <b>cuerpo</b>, la <b>cara</b> y los <b>gestos</b> podemos mostrar emociones (alegría, miedo, enfado) e imitar personajes y animales. Es la <b>expresión corporal</b>.</p>'),
        ('El ritmo', '<p>Para bailar seguimos el <b>pulso</b> de la música. Muchas canciones se cuentan en grupos de <b>ocho</b> tiempos: así es más fácil aprender los pasos y empezar todos a la vez.</p>'),
        ('Danzas', '<p>Hay danzas <b>tradicionales</b> de la Región (parranda, jota), danzas de otros países y coreografías inventadas. Bailar en grupo enseña a coordinarse y a respetar el espacio de los demás.</p>\n<div class="box tip"><b>Juego del espejo</b> Por parejas, uno hace movimientos lentos y el otro los imita como un espejo.</div>'),
    ],
    reel='e4p-t9-expresion', sim=('ritmo', 'Cuenta en ochos', 'Elige el tempo y pulsa iniciar. Sigue los ochos con palmas o con pasos.'),
    ejemplos=[
        dict(t='Emoción', enun='¿Cómo expresarías alegría sin hablar?',
             sol='<p>Cara y cuerpo.</p><p class="sol-ok">Sonriendo, con saltos y los brazos arriba.</p>'),
        dict(t='Ritmo', enun='¿Por qué contamos de 8 en 8 al bailar?',
             sol='<p>Frases de la música.</p><p class="sol-ok">Porque la música de baile se agrupa así y nos ayuda a ir todos juntos.</p>'),
        dict(t='Danza', enun='Nombra una danza tradicional de la Región.',
             sol='<p>Bando de la Huerta.</p><p class="sol-ok">La parranda.</p>'),
    ],
    test=[
        dict(q='La expresión corporal usa…', o=[
            ('el cuerpo y el gesto', True, 'Sin palabras.'),
            ('solo la voz', False, 'No.'),
            ('un balón', False, 'No.'),
            ('una pizarra', False, 'No.')]),
        dict(q='Para bailar seguimos…', o=[
            ('el ritmo de la música', True, 'El pulso.'),
            ('el reloj', False, 'No.'),
            ('el viento', False, 'No.'),
            ('nada', False, 'No.')]),
        dict(q='La parranda es…', o=[
            ('una danza tradicional murciana', True, 'Se baila en parejas.'),
            ('un deporte de balón', False, 'No.'),
            ('un instrumento', False, 'No.'),
            ('una comida', False, 'No.')]),
        dict(q='En el juego del espejo…', o=[
            ('uno imita los movimientos del otro', True, 'Como un reflejo.'),
            ('se corre', False, 'No.'),
            ('se lanza un balón', False, 'No.'),
            ('se canta', False, 'No.')]),
    ],
    trucos=['Cuenta de 8 en 8.', 'Exagera los gestos para que se entiendan.'],
    errores=['Reírse de cómo baila otro.', 'Ir a destiempo sin escuchar la música.', 'Chocar por no mirar el espacio.'],
    videos=[('_jy5Hij6e98', 'Expresión corporal en Educación Física', 'COLEGIO SAN JUAN BOSCO')],
    mas='<p>Inventa con tu familia una coreografía de 4 ochos para vuestra canción favorita.</p>',
)
