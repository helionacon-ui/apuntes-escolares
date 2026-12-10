from svgs import *
from ._fig import tabla


def figs():
    rows = [('Respetar', 'reglas, árbitro, rivales', C6), ('Saludar', 'antes y después del partido', AC), ('Incluir', 'que todos jueguen', C3), ('Animar', 'al compañero que falla', C2), ('Aceptar', 'ganar y perder', C5)]
    f1 = tabla(rows, x2=120, size=15, label='Juego limpio')
    rows2 = [('Nervios', 'respirar despacio', C3), ('Enfado', 'parar, contar hasta 10', C4), ('Frustración', 'pensar en lo que mejorar', AC), ('Alegría', 'celebrar sin burlarse', C6)]
    f2 = tabla(rows2, x2=130, size=15, label='Emociones en el deporte')
    return [('Cinco actitudes', f1, 'El deporte enseña a convivir: compañeros y rivales merecen respeto.'),
            ('Gestionar lo que sientes', f2, 'Todas las emociones son normales; lo importante es qué hacemos con ellas.')]


T = dict(
    n=12, id='juegolimpio', titulo='Juego limpio, emociones e igualdad', bloque='Autorregulación emocional e interacción social', saberes=['D1', 'E1'],
    objetivo='Jugar respetando las normas, a los compañeros y a los rivales, controlar las emociones al ganar o perder e incluir a todas las personas en el juego.',
    flash=[
        'Juego limpio: respetar normas y personas.',
        'Saber ganar y saber perder.',
        'Controlar el enfado: respirar.',
        'Todos juegan: chicos y chicas.',
        'Ayudar a quien le cuesta.',
    ],
    cero=[
        'Al acabar el partido, se da la mano al rival.',
        'Si te enfadas, cuenta hasta diez.',
        'Los equipos mixtos son más divertidos.',
    ],
    fondo=[
        ('Juego limpio', '<p>Jugar limpio es <b>respetar las normas</b>, al <b>árbitro</b>, a los <b>compañeros</b> y a los <b>rivales</b>. Sin trampas, sin insultos y reconociendo cuando te equivocas.</p>'),
        ('Las emociones', '<p>Al jugar sentimos <b>alegría</b>, <b>nervios</b>, <b>enfado</b> o <b>tristeza</b>. Es normal. Para controlarlas: <b>respira</b> hondo, cuenta hasta diez y habla en vez de gritar. Saber perder también es ganar.</p>'),
        ('Todos juegan', '<p>Todas las personas pueden jugar a todo: chicos y chicas, quien corre más y quien corre menos. Adaptar el juego para que participe alguien con dificultades es <b>inclusión</b>.</p>\n<div class="box tip"><b>Reto</b> En el próximo juego, anima a alguien que no suele tener el balón.</div>'),
    ],
    reel='e4p-t12-juegolimpio', sim=('juegolimpio', '¿Qué harías?', 'Lee cada situación y elige la respuesta de juego limpio.'),
    ejemplos=[
        dict(t='Ganar', enun='Tu equipo gana 5-0. ¿Cómo celebras?',
             sol='<p>Sin humillar.</p><p class="sol-ok">Me alegro con mi equipo y saludo al rival.</p>'),
        dict(t='Enfado', enun='El árbitro pita una falta que crees injusta. ¿Qué haces?',
             sol='<p>Controla la emoción.</p><p class="sol-ok">Respiro, acepto la decisión y sigo jugando.</p>'),
        dict(t='Inclusión', enun='Un compañero en silla de ruedas quiere jugar al pañuelo. ¿Qué proponéis?',
             sol='<p>Adaptar.</p><p class="sol-ok">Cambiar el juego, por ejemplo que el pañuelo esté a su altura y todos vayan andando.</p>'),
    ],
    test=[
        dict(q='Juego limpio es…', o=[
            ('respetar normas y personas', True, 'Sin trampas.'),
            ('ganar como sea', False, 'No.'),
            ('hacer trampas si nadie mira', False, 'No.'),
            ('insultar al rival', False, 'Nunca.')]),
        dict(q='Si pierdes un partido…', o=[
            ('felicitas al otro equipo', True, 'Saber perder.'),
            ('te enfadas y te vas', False, 'No.'),
            ('culpas a un compañero', False, 'No.'),
            ('rompes el material', False, 'No.')]),
        dict(q='Para calmar el enfado…', o=[
            ('respiro hondo y cuento hasta diez', True, 'Funciona.'),
            ('grito', False, 'No.'),
            ('empujo', False, 'No.'),
            ('insulto', False, 'No.')]),
        dict(q='En los juegos…', o=[
            ('pueden jugar todas las personas', True, 'Igualdad e inclusión.'),
            ('solo juegan los chicos', False, 'No.'),
            ('solo juegan los rápidos', False, 'No.'),
            ('se elige siempre a los mismos', False, 'No.')]),
    ],
    trucos=['Ganar sin humillar, perder sin enfadarse.', 'Respira y cuenta hasta diez.'],
    errores=['Hacer trampas.', 'Reírse de quien falla.', 'Dejar fuera a alguien del juego.'],
    videos=[('Ld55JZHuGCY', 'Juego limpio', 'Ministerio del Deporte')],
    mas='<p>Inventa con tu familia un juego nuevo en el que todos puedan participar y ponedle nombre.</p>',
)
