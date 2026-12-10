from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Idea', ['lluvia de', 'ideas'], AC), ('Investigar', ['buscar', 'ejemplos'], C2), ('Planificar', ['boceto,', 'tareas'], C3), ('Crear', ['y ensayar'], C4), ('Presentar', ['y valorar'], C6)],
               label='El proceso creativo', bw=100, gap=18, h=78, size=14)
    rows = [('Guion', 'la historia y los diálogos', AC), ('Personajes', 'quién es quién', C4), ('Escenografía', 'decorado del lugar', C3), ('Vestuario', 'ropa y maquillaje', C5),
            ('Luz y sonido', 'ambiente y efectos', C2), ('Público', 'sin público no hay teatro', C6)]
    f2 = tabla(rows, x2=150, size=15, label='Elementos del teatro')
    return [('Del plan al estreno', f1, 'Valorar al final no es poner nota: es pensar qué mejorar la próxima vez.'),
            ('Subir al escenario', f2, 'El teatro une casi todas las artes: palabra, música, danza, pintura y luz.')]


T = dict(
    n=12, id='proyecto', titulo='Teatro, danza y proyecto artístico', bloque='Creación e interpretación', saberes=['B1', 'B7', 'A3'],
    objetivo='Expresarse con el cuerpo y la voz en la danza y el teatro, y diseñar en grupo un proyecto artístico siguiendo las fases del proceso creativo, repartiendo tareas y valorando el resultado.',
    flash=[
        'El cuerpo, la voz y el gesto comunican emociones.',
        'Teatro: guion, personajes, escenografía, vestuario y público.',
        'Danza: movimiento, espacio, tiempo y energía.',
        'Proceso creativo: idea, investigar, planificar, crear, presentar, valorar.',
        'En grupo: escuchar, repartir tareas y respetar las ideas de todos.',
    ],
    cero=[
        'Sin decir nada, puedes mostrar que estás triste con la cara y los hombros caídos.',
        'Una obra de teatro de clase puede tener decorados de cartón y música grabada por vosotros.',
        'Bailar es moverse en el espacio siguiendo un ritmo.',
    ],
    fondo=[
        ('Expresión corporal y teatro', r'''<p>Con el <b>gesto</b>, la <b>postura</b> y la <b>voz</b> comunicamos emociones. En el <b>teatro</b> los actores representan una historia escrita en un <b>guion</b>, con <b>escenografía</b>, <b>vestuario</b>, luz y sonido, ante un <b>público</b>. Una forma sin palabras es la <b>mímica</b>.</p>
<p>En la Región hay teatros históricos como el <b>Teatro Romea</b> de Murcia, y Cartagena conserva su teatro de época romana.</p>'''),
        ('La danza', r'''<p>Al bailar combinamos <b>movimiento</b> (saltar, girar, deslizarse), <b>espacio</b> (cerca, lejos, en círculo, en fila), <b>tiempo</b> (rápido, lento, siguiendo el pulso) y <b>energía</b> (fuerte, suave). Hay danzas tradicionales, como la parranda, y danzas creativas que inventas tú.</p>'''),
        ('Un proyecto en grupo', r'''<p>Un proyecto artístico sigue unas <b>fases</b>: buscar una <b>idea</b>, <b>investigar</b> (mirar obras, escuchar músicas), <b>planificar</b> (boceto, guion o partitura y reparto de tareas), <b>crear y ensayar</b>, <b>presentar</b> al público y <b>valorar</b> lo que salió bien y lo que mejorar.</p>
<div class="box tip"><b>Idea</b> Un buen grupo escucha todas las ideas antes de decidir y reparte tareas según lo que a cada uno se le da mejor.</div>'''),
    ],
    reel='a6p-t12-proyecto', sim=('proceso', 'Ordena el proyecto', 'Pulsa las fases del proceso creativo en el orden correcto.'),
    ejemplos=[
        dict(t='Planificar', enun='Vuestra clase va a representar una leyenda de Cartagena. Reparte cuatro tareas.',
             sol='<p>Piensa en los elementos del teatro.</p><p class="sol-ok">Guion, actores, decorado y vestuario, música y efectos de sonido.</p>'),
        dict(t='Expresión', enun='¿Cómo muestras miedo sin hablar?',
             sol='<p>Con el cuerpo y la cara.</p><p class="sol-ok">Ojos muy abiertos, cuerpo encogido, pasos hacia atrás y manos delante.</p>'),
        dict(t='Valorar', enun='Tras la función, un compañero dice «ha salido fatal». ¿Cómo lo dirías mejor?',
             sol='<p>Valorar es concretar qué mejorar.</p><p class="sol-ok">«Nos ha salido bien la música; la próxima vez hablaremos más alto para que se nos oiga.»</p>'),
    ],
    test=[
        dict(q='El texto con la historia y los diálogos de una obra es el…', o=[
            ('guion', True, 'Lo aprenden los actores.'),
            ('vestuario', False, 'Es la ropa.'),
            ('decorado', False, 'Es el lugar.'),
            ('público', False, 'Son los espectadores.')]),
        dict(q='La primera fase de un proyecto es…', o=[
            ('buscar una idea', True, 'Lluvia de ideas.'),
            ('presentar', False, 'Va casi al final.'),
            ('valorar', False, 'Es la última.'),
            ('ensayar', False, 'Va después de planificar.')]),
        dict(q='La mímica es…', o=[
            ('expresarse sin palabras, con gestos', True, 'Solo cuerpo y cara.'),
            ('cantar muy fuerte', False, 'No.'),
            ('pintar un decorado', False, 'No.'),
            ('leer en voz alta', False, 'No.')]),
        dict(q='En un trabajo en grupo es importante…', o=[
            ('escuchar todas las ideas', True, 'Y repartir tareas.'),
            ('que decida siempre el mismo', False, 'No.'),
            ('no hablar', False, 'No.'),
            ('hacerlo todo solo', False, 'No.')]),
    ],
    trucos=['Fases: «Idea, Investigo, Planifico, Creo, Presento, Valoro».', 'En escena, habla más despacio y más alto de lo normal y mira al público.'],
    errores=['Ponerse de espaldas al público.', 'Empezar a crear sin planificar.', 'Criticar sin proponer mejoras.'],
    videos=[('Pf2u-yWv4rU', 'Obras de teatro para niños: características y elementos', 'Smile and Learn - Español')],
    mas=r'''<p>Con tu familia, consulta la programación infantil del teatro de tu municipio: fíjate en qué elementos del teatro reconoces. Inventa una coreografía de un minuto para una canción que te guste.</p>''',
)
