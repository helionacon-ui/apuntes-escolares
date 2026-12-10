from svgs import *
from ._fig import tabla


def figs():
    rows = [('Estereotipo', '«los niños no lloran»', C4), ('Realidad', 'todos sentimos y lloramos', C6), ('Estereotipo', '«el rosa es de niñas»', C4), ('Realidad', 'los colores son de todos', C6)]
    f1 = tabla(rows, x2=140, size=15, label='Estereotipo o realidad')
    rows2 = [('En casa', 'tareas repartidas por igual', AC), ('En el juego', 'todos juegan a todo', C3), ('En los estudios', 'cualquier profesión', C2), ('En el trato', 'respeto, nunca violencia', C5)]
    f2 = tabla(rows2, x2=140, size=15, label='Igualdad en la vida diaria')
    return [('Quitar etiquetas', f1, 'Un estereotipo es una idea fija que encasilla a las personas.'),
            ('Igualdad real', f2, 'Igualdad no es que seamos iguales, sino que tengamos las mismas oportunidades.')]


T = dict(
    n=7, id='igualdad', titulo='Igualdad entre niñas y niños', bloque='Sociedad, justicia y democracia', saberes=['B3'],
    objetivo='Reconocer y rechazar los estereotipos de género, valorar la igualdad de oportunidades entre mujeres y hombres y practicar la corresponsabilidad en casa y el respeto en las relaciones.',
    flash=[
        'Mujeres y hombres tienen los mismos derechos.',
        'Estereotipo: idea fija sobre cómo «deben» ser chicas o chicos.',
        'Corresponsabilidad: las tareas de casa son de todos.',
        'Todas las profesiones y juegos son para todos.',
        'El 8 de marzo es el Día Internacional de la Mujer.',
    ],
    cero=[
        '«Las niñas no juegan al fútbol» es un estereotipo.',
        'Poner la lavadora o cocinar no tiene sexo.',
        'Hay pilotos, científicas, enfermeros y bailarines.',
    ],
    fondo=[
        ('Iguales en derechos', r'''<p>La Constitución dice que todas las personas son <b>iguales ante la ley</b>, sin discriminación por sexo. Durante mucho tiempo las mujeres no pudieron votar ni estudiar en la universidad; en España votaron por primera vez en unas elecciones generales en <b>1933</b>.</p>'''),
        ('Estereotipos', r'''<p>Un <b>estereotipo de género</b> es una idea fija sobre cómo «deben» ser o qué «deben» hacer chicas y chicos. Los estereotipos limitan: hacen que alguien deje un deporte o un sueño por miedo a lo que digan. Cada persona puede elegir sus juegos, sus colores y su futuro.</p>'''),
        ('Corresponsabilidad y respeto', r'''<p>La <b>corresponsabilidad</b> es repartir las tareas de casa y el cuidado de la familia entre todos. Y en las relaciones, el respeto es lo primero: nadie tiene derecho a controlar, insultar o hacer daño a otra persona.</p>
<div class="box tip"><b>Idea</b> Haced en casa un cuadro de tareas por turnos para toda la familia.</div>'''),
    ],
    reel='v5p-t7-igualdad', sim=('estereotipos', '¿Estereotipo o igualdad?', 'Lee cada frase o situación y decide si es un estereotipo o un ejemplo de igualdad.'),
    ejemplos=[
        dict(t='Detectar', enun='«Tú no puedes ser mecánica, eso es de chicos.» ¿Qué responderías?',
             sol='<p>Es un estereotipo.</p><p class="sol-ok">«Cualquier persona puede ser mecánica si le gusta y se prepara.»</p>'),
        dict(t='Casa', enun='En una familia, la madre hace todas las tareas. ¿Qué propondrías?',
             sol='<p>Corresponsabilidad.</p><p class="sol-ok">Repartir las tareas por turnos entre todos, también los hijos e hijas.</p>'),
        dict(t='Juego', enun='En el recreo, los chicos no dejan jugar a las chicas al baloncesto. ¿Qué hacéis?',
             sol='<p>Igualdad de oportunidades.</p><p class="sol-ok">Proponer equipos mixtos y turnos de pista, y si no se respeta, avisar al profesorado.</p>'),
    ],
    test=[
        dict(q='Un estereotipo de género es…', o=[
            ('una idea fija sobre cómo deben ser chicas o chicos', True, 'Encasilla.'),
            ('una ley', False, 'No.'),
            ('un deporte', False, 'No.'),
            ('una emoción', False, 'No.')]),
        dict(q='La corresponsabilidad es…', o=[
            ('repartir las tareas de casa entre todos', True, 'Toda la familia.'),
            ('que lo haga todo una persona', False, 'No.'),
            ('no hacer nada', False, 'No.'),
            ('pagar a otros', False, 'No.')]),
        dict(q='¿Qué frase defiende la igualdad?', o=[
            ('«Todos podemos jugar a todo»', True, 'Sin etiquetas.'),
            ('«Los niños no lloran»', False, 'Estereotipo.'),
            ('«El fútbol es de chicos»', False, 'Estereotipo.'),
            ('«Las chicas, a la cocina»', False, 'Estereotipo.')]),
        dict(q='El Día Internacional de la Mujer es el…', o=[
            ('8 de marzo', True, 'Se celebra cada año.'),
            ('25 de diciembre', False, 'No.'),
            ('1 de enero', False, 'No.'),
            ('12 de octubre', False, 'No.')]),
    ],
    trucos=['Cambia «de chicos» o «de chicas» por «de quien le guste».', 'Tareas por turnos: justo para todos.'],
    errores=['Reírse de alguien por sus gustos.', 'Pensar que los estereotipos «son verdad».', 'Dejar las tareas de casa siempre a la misma persona.'],
    videos=[('jjkjaoeYx58', 'Igualdad de género (ODS 5)', 'Smile and Learn - Español')],
    mas=r'''<p>Busca con tu familia la historia de una mujer científica, deportista o artista de la Región de Murcia y cuéntala en clase.</p>''',
)
