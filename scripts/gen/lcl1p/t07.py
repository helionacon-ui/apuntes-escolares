from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Nombre', 'el balón', AC), ('Cómo es', 'redondo, azul, grande', C4), ('Acción', 'bota, rueda, salta', C3)]
    f1 = tabla(rows, w=360, x2=110, size=16, label='Tres tipos de palabras')
    rows2 = [('Ayer', 'jugué', C2), ('Hoy', 'juego', C3), ('Mañana', 'jugaré', C6)]
    f2 = tabla(rows2, w=260, x2=110, size=17, label='Las acciones y el tiempo')
    return [('Palabras que se ayudan', f1, 'Con las tres hacemos frases: «El balón azul rueda».'),
            ('Ayer, hoy y mañana', f2, 'La acción cambia según cuándo pasa.')]


T = dict(
    n=7, id='adjetivo-verbo', titulo='Cómo son las cosas y qué hacemos', bloque='Reflexión sobre la lengua', saberes=['D1', 'D2'],
    objetivo='Reconocer las palabras que dicen cómo son las cosas (adjetivos) y las que dicen acciones (verbos), y usar las acciones en pasado, presente y futuro.',
    flash=[
        'Cómo es: grande, rojo, alegre.',
        'Acción: correr, comer, leer.',
        'Ayer: pasado. Hoy: presente. Mañana: futuro.',
        'La palabra de «cómo es» acompaña al nombre.',
        'La acción dice qué hace alguien.',
    ],
    cero=[
        '«El mar azul» dice cómo es el mar.',
        '«Nado» es una acción.',
        'Ayer nadé, hoy nado, mañana nadaré.',
    ],
    fondo=[
        ('Cómo son las cosas', '<p>Algunas palabras dicen <b>cómo es</b> algo: <b>grande</b>, <b>pequeño</b>, <b>rojo</b>, <b>simpático</b>, <b>dulce</b>. Se llaman <b>adjetivos</b> y acompañan al nombre: «un helado <b>dulce</b>».</p>'),
        ('Las acciones', '<p>Otras palabras dicen <b>qué hacemos</b>: <b>correr</b>, <b>comer</b>, <b>dibujar</b>, <b>dormir</b>. Se llaman <b>verbos</b>. En una frase nos dicen qué hace alguien: «Lola <b>canta</b>».</p>'),
        ('Ayer, hoy y mañana', '<p>Las acciones cambian según <b>cuándo</b> pasan: <b>ayer</b> canté (pasado), <b>hoy</b> canto (presente), <b>mañana</b> cantaré (futuro).</p>\n<div class="box tip"><b>Juego</b> Describe un objeto de casa con tres palabras de «cómo es» y que tu familia lo adivine.</div>'),
    ],
    reel='l1p-t7-palabras', sim=('clases', '¿Qué tipo de palabra es?', 'Mira la palabra en negrita y di si es un nombre, dice cómo es o es una acción.'),
    ejemplos=[
        dict(t='Cómo es', enun='Busca la palabra que dice cómo es: «La sandía fresquita».',
             sol='<p>¿Cómo es la sandía?</p><p class="sol-ok">fresquita</p>'),
        dict(t='Acción', enun='Busca la acción: «El niño salta a la comba».',
             sol='<p>¿Qué hace el niño?</p><p class="sol-ok">salta</p>'),
        dict(t='Tiempo', enun='Escribe en pasado: «Hoy como paella».',
             sol='<p>Ayer…</p><p class="sol-ok">Ayer comí paella.</p>'),
    ],
    test=[
        dict(q='¿Qué palabra dice cómo es?', o=[
            ('suave', True, 'Describe.'),
            ('gato', False, 'Es un nombre.'),
            ('correr', False, 'Es una acción.'),
            ('casa', False, 'Es un nombre.')]),
        dict(q='¿Qué palabra es una acción?', o=[
            ('nadar', True, 'Se hace.'),
            ('azul', False, 'Dice cómo es.'),
            ('mesa', False, 'Es un nombre.'),
            ('alto', False, 'Dice cómo es.')]),
        dict(q='«Mañana iré al cine» está en…', o=[
            ('futuro', True, 'Todavía no ha pasado.'),
            ('pasado', False, 'No.'),
            ('presente', False, 'No.'),
            ('ninguno', False, 'No.')]),
        dict(q='En «la flor amarilla», la palabra que dice cómo es…', o=[
            ('amarilla', True, 'Describe la flor.'),
            ('flor', False, 'Es el nombre.'),
            ('la', False, 'No.'),
            ('ninguna', False, 'No.')]),
    ],
    trucos=['¿Cómo es? → adjetivo. ¿Qué hace? → verbo.', 'Ayer, hoy, mañana.'],
    errores=['Pensar que «correr» es un nombre.', 'Mezclar ayer con «mañana iré».', 'Decir «la flor amarillo».'],
    videos=[('7tt3EIQ3KRQ', 'Los verbos para niños', 'Smile and Learn - Español')],
    mas='<p>En la comida, di cómo es cada plato con una palabra: caliente, rico, salado…</p>',
)
