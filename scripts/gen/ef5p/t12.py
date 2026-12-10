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
    objetivo='Practicar el juego limpio, gestionar las emociones en la actividad física, rechazar los estereotipos y la violencia y valorar el deporte como fenómeno social y cultural.',
    flash=[
        'Juego limpio: respetar reglas, árbitro, rivales y compañeros.',
        'Saber ganar y saber perder.',
        'Las emociones se gestionan: respirar, parar, pensar.',
        'Igualdad: chicas y chicos juegan a todo.',
        'El deporte es cultura: fiestas, clubes, grandes eventos.',
    ],
    cero=[
        'Echar el balón fuera cuando un rival se lesiona es juego limpio.',
        'Si tu equipo pierde, felicitar al rival es de buen deportista.',
        'No hay «deportes de chicos» ni «deportes de chicas».',
    ],
    fondo=[
        ('Juego limpio', r'''<p>El <b>juego limpio</b> es respetar las reglas, al árbitro, a los rivales y a los compañeros. Se saluda antes y después, no se hacen trampas, se reconocen los errores y se ayuda al que lo necesita. <b>Saber ganar</b> es celebrar sin burlarse; <b>saber perder</b> es felicitar al otro y pensar en mejorar.</p>'''),
        ('Emociones', r'''<p>En el deporte sentimos <b>nervios</b>, <b>alegría</b>, <b>enfado</b> o <b>frustración</b>. Son normales. Para gestionarlas: <b>respirar despacio</b>, <b>parar</b> antes de reaccionar y <b>pensar</b> qué podemos hacer mejor. Nunca se insulta ni se responde con violencia.</p>'''),
        ('Igualdad e inclusión', r'''<p>Todas las personas pueden practicar cualquier deporte, sean chicas o chicos, tengan o no una discapacidad. Los equipos mixtos y las reglas adaptadas hacen que todos participen. En la Región hay deportistas de élite en atletismo, ciclismo, natación o deporte adaptado que son ejemplo de esfuerzo.</p>
<div class="box tip"><b>Idea</b> Antes de un partido, proponed una «regla de equipo»: todos tocan el balón antes de tirar.</div>'''),
    ],
    reel='e5p-t12-juegolimpio', sim=('juegolimpio', '¿Qué harías?', 'Lee cada situación y elige la respuesta de juego limpio.'),
    ejemplos=[
        dict(t='Perder', enun='Tu equipo ha perdido la final del torneo del colegio. ¿Qué haces?',
             sol='<p>Saber perder.</p><p class="sol-ok">Felicitar al otro equipo, animar a tus compañeros y pensar qué mejorar.</p>'),
        dict(t='Enfado', enun='Un rival te empuja sin querer y te enfadas mucho. ¿Cómo lo gestionas?',
             sol='<p>Parar antes de reaccionar.</p><p class="sol-ok">Respirar, contar hasta diez y, si hace falta, decírselo al árbitro.</p>'),
        dict(t='Igualdad', enun='Alguien dice que a una compañera no hay que pasarle el balón porque «es chica». ¿Qué dices?',
             sol='<p>Rechazar el estereotipo.</p><p class="sol-ok">Que todos juegan igual y que el balón se reparte entre todo el equipo.</p>'),
    ],
    test=[
        dict(q='Un rival se lesiona y tu equipo tiene el balón. ¿Qué haces?', o=[
            ('echar el balón fuera', True, 'Deportividad.'),
            ('aprovechar para marcar', False, 'No es juego limpio.'),
            ('reírte', False, 'Nunca.'),
            ('seguir sin mirar', False, 'No.')]),
        dict(q='Saber ganar es…', o=[
            ('celebrar sin burlarse del rival', True, 'Respeto.'),
            ('humillar al rival', False, 'No.'),
            ('irse sin saludar', False, 'No.'),
            ('presumir en redes', False, 'No.')]),
        dict(q='Para controlar los nervios antes de una prueba…', o=[
            ('respiro despacio', True, 'Calma el cuerpo.'),
            ('grito a los demás', False, 'No.'),
            ('no voy', False, 'No.'),
            ('tomo una bebida energética', False, 'No.')]),
        dict(q='¿Quién puede jugar al fútbol?', o=[
            ('todas las personas', True, 'Igualdad.'),
            ('solo los chicos', False, 'Estereotipo.'),
            ('solo los mayores', False, 'No.'),
            ('solo los que ganan', False, 'No.')]),
    ],
    trucos=['Antes de reaccionar: para, respira, piensa.', 'Saluda siempre, ganes o pierdas.'],
    errores=['Insultar al árbitro.', 'Culpar a un compañero de la derrota.', 'Dejar fuera a alguien por ser chica, chico o por su nivel.'],
    videos=[('Ld55JZHuGCY', 'Juego limpio', 'Ministerio del Deporte')],
    mas=r'''<p>Fíjate en un partido de la tele: ¿qué gestos de juego limpio ves? En ESO estudiarás el deporte como fenómeno social y los valores olímpicos.</p>''',
)
