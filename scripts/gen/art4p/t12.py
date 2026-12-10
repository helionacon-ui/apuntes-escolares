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
    objetivo='Expresarse con el cuerpo, la voz y el gesto en juegos dramáticos y danzas sencillas, y preparar en equipo un pequeño proyecto artístico siguiendo las fases del proceso creativo.',
    flash=[
        'El cuerpo y la cara también hablan.',
        'Teatro: personajes, diálogo, decorado y público.',
        'Danza: moverse al ritmo de la música.',
        'Proceso: idea, plan, crear, ensayar y presentar.',
        'Trabajar en equipo y escuchar ideas.',
    ],
    cero=[
        'Sin hablar puedes mostrar que estás triste o contento.',
        'Una obra de títeres también es teatro.',
        'Ensayar varias veces ayuda a perder los nervios.',
    ],
    fondo=[
        ('Expresión corporal y teatro', r'''<p>Con el <b>cuerpo</b>, la <b>cara</b> y la <b>voz</b> podemos expresar emociones. En el <b>teatro</b> hay <b>personajes</b>, <b>diálogos</b>, un <b>decorado</b>, <b>vestuario</b> y <b>público</b>. Los <b>títeres</b> y el <b>mimo</b> (sin palabras) también son teatro.</p>'''),
        ('La danza', r'''<p>Bailar es mover el cuerpo al ritmo de la música, solos, en parejas o en grupo. Hay danzas tradicionales (como la parranda), danzas de otros países y danzas inventadas.</p>'''),
        ('Nuestro proyecto', r'''<p>Para crear algo en equipo: 1. <b>Idea</b> (lluvia de ideas). 2. <b>Plan</b> (boceto y reparto de tareas). 3. <b>Crear</b>. 4. <b>Ensayar</b>. 5. <b>Presentar</b> y <b>valorar</b>: ¿qué ha salido bien?, ¿qué mejoraríamos?</p>
<div class="box tip"><b>Idea</b> Prepara un teatro de sombras con una sábana, una linterna y figuras de cartulina.</div>'''),
    ],
    reel='a4p-t12-proyecto', sim=('proceso', 'Ordena el proyecto', 'Pulsa las fases del proceso creativo en el orden correcto.'),
    ejemplos=[
        dict(t='Gesto', enun='¿Cómo mostrarías sin palabras que tienes frío?',
             sol='<p>Cuerpo y cara.</p><p class="sol-ok">Encogiendo los hombros, frotando los brazos y temblando.</p>'),
        dict(t='Teatro', enun='Nombra cuatro elementos del teatro.',
             sol='<p>Piensa en una obra.</p><p class="sol-ok">Personajes, diálogo, decorado y público.</p>'),
        dict(t='Proceso', enun='¿Qué fase va antes de presentar?',
             sol='<p>Practicar.</p><p class="sol-ok">Ensayar.</p>'),
    ],
    test=[
        dict(q='El mimo es teatro…', o=[
            ('sin palabras', True, 'Solo gestos.'),
            ('con canciones', False, 'No.'),
            ('con marionetas', False, 'Eso son títeres.'),
            ('de sombras', False, 'No.')]),
        dict(q='La primera fase de un proyecto es…', o=[
            ('tener una idea', True, 'Lluvia de ideas.'),
            ('presentar', False, 'Es la última.'),
            ('ensayar', False, 'Va después.'),
            ('aplaudir', False, 'No.')]),
        dict(q='El decorado sirve para…', o=[
            ('mostrar dónde ocurre la obra', True, 'El lugar.'),
            ('hablar', False, 'No.'),
            ('bailar', False, 'No.'),
            ('aplaudir', False, 'No.')]),
        dict(q='En el trabajo en equipo…', o=[
            ('escuchamos las ideas de todos', True, 'Y nos repartimos tareas.'),
            ('manda siempre el mismo', False, 'No.'),
            ('cada uno va a lo suyo', False, 'No.'),
            ('no se habla', False, 'No.')]),
    ],
    trucos=['Idea, plan, crear, ensayar, presentar.', 'Exagera los gestos en el escenario.'],
    errores=['Dar la espalda al público.', 'No ensayar.', 'Reírse de los errores de los compañeros.'],
    videos=[('Pf2u-yWv4rU', 'Obras de teatro para niños: características y elementos', 'Smile and Learn - Español')],
    mas=r'''<p>Representa con tu familia un cuento corto con títeres hechos con calcetines viejos.</p>''',
)
