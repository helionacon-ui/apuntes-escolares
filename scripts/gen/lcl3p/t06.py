from svgs import *
from ._fig import tabla


def figs():
    rows = [('Determinante', 'el, la, un, este, mi', AC), ('Sustantivo', 'perro, Cartagena, mesa', C2), ('Adjetivo', 'grande, azul, alegre', C3), ('Pronombre', 'yo, tú, él, nosotros', C6)]
    f1 = tabla(rows, x2=130, size=15, label='Clases de palabras')
    rows2 = [('Común', 'niño, río, ciudad', AC), ('Propio', 'Ana, Segura, Lorca', C2), ('Masculino / femenino', 'gato / gata', C3), ('Singular / plural', 'flor / flores', C4)]
    f2 = tabla(rows2, x2=205, size=15, label='El sustantivo')
    return [('Las palabras del grupo nominal', f1, '«Mi perro pequeño»: determinante, sustantivo y adjetivo.'),
            ('Cómo es el sustantivo', f2, 'Los nombres propios van con mayúscula.')]


T = dict(
    n=6, id='sustantivo', titulo='Sustantivo, adjetivo, determinante y pronombre', bloque='Reflexión sobre la lengua', saberes=['D1'],
    objetivo='Reconocer sustantivos comunes y propios, su género y número; usar adjetivos que concuerdan; identificar artículos, demostrativos y posesivos, y pronombres personales.',
    flash=[
        'Sustantivo: nombra personas, animales, cosas o lugares.',
        'Común (mesa) y propio (Murcia, con mayúscula).',
        'Adjetivo: dice cómo es el sustantivo.',
        'Determinante: va delante (el, un, este, mi).',
        'Pronombre: sustituye al sustantivo (yo, tú, él…).',
    ],
    cero=[
        '«Cartagena» es un nombre propio; «ciudad», uno común.',
        'En «la casa blanca», «blanca» es un adjetivo.',
        'En vez de repetir «Ana», puedes decir «ella».',
    ],
    fondo=[
        ('El sustantivo', r'''<p>El <b>sustantivo</b> o nombre sirve para nombrar. Puede ser <b>común</b> (perro, río) o <b>propio</b> (Toby, Segura), que va con mayúscula. Tiene <b>género</b> (masculino o femenino) y <b>número</b> (singular o plural).</p>'''),
        ('El adjetivo y los determinantes', r'''<p>El <b>adjetivo</b> dice cómo es el sustantivo y <b>concuerda</b> con él: «gata negra», «gatos negros». Los <b>determinantes</b> van delante: <b>artículos</b> (el, la, los, las, un, una), <b>demostrativos</b> (este, ese, aquel) y <b>posesivos</b> (mi, tu, su, nuestro).</p>'''),
        ('Los pronombres personales', r'''<p>Los <b>pronombres personales</b> sustituyen a los nombres para no repetirlos: <b>yo, tú, él, ella, nosotros, nosotras, vosotros, vosotras, ellos, ellas</b>.</p>
<div class="box tip"><b>Truco</b> Si puedes poner «el» o «la» delante, es un sustantivo.</div>'''),
    ],
    reel='l3p-t6-sustantivo', sim=('clases', '¿Qué clase de palabra es?', 'Toca cada palabra de la frase y di si es sustantivo, adjetivo, verbo…'),
    ejemplos=[
        dict(t='Común o propio', enun='Clasifica: Lorca, castillo, Segura, río.',
             sol='<p>Los propios llevan mayúscula.</p><p class="sol-ok">Propios: Lorca, Segura. Comunes: castillo, río.</p>'),
        dict(t='Concordancia', enun='Completa con «rojo»: las flores ___.',
             sol='<p>Femenino y plural.</p><p class="sol-ok">las flores rojas</p>'),
        dict(t='Pronombre', enun='Cambia por un pronombre: «Juan y Pedro juegan al fútbol».',
             sol='<p>Dos chicos: plural masculino.</p><p class="sol-ok">Ellos juegan al fútbol.</p>'),
    ],
    test=[
        dict(q='¿Cuál es un sustantivo propio?', o=[
            ('Mar Menor', True, 'Nombre de un lugar concreto.'),
            ('mar', False, 'Es común.'),
            ('azul', False, 'Es adjetivo.'),
            ('nadar', False, 'Es verbo.')]),
        dict(q='En «un perro simpático», «simpático» es…', o=[
            ('un adjetivo', True, 'Dice cómo es.'),
            ('un sustantivo', False, 'El sustantivo es «perro».'),
            ('un determinante', False, 'Es «un».'),
            ('un verbo', False, 'No.')]),
        dict(q='«Este» es un determinante…', o=[
            ('demostrativo', True, 'Señala.'),
            ('posesivo', False, 'Sería mi, tu, su.'),
            ('artículo', False, 'Sería el, un.'),
            ('personal', False, 'No.')]),
        dict(q='¿Qué palabra es un pronombre personal?', o=[
            ('nosotras', True, 'Sustituye a un nombre.'),
            ('nuestra', False, 'Es posesivo.'),
            ('niñas', False, 'Es sustantivo.'),
            ('nuevas', False, 'Es adjetivo.')]),
    ],
    trucos=['Si admite «el» o «la», es sustantivo.', 'El adjetivo cambia con el sustantivo: rojo, roja, rojos, rojas.'],
    errores=['Escribir nombres propios en minúscula.', 'No concordar: «las casas blanco».', 'Confundir «mi» (posesivo) con «mí» (pronombre).'],
    videos=[('5fYFTE1bKhU', 'El sustantivo para niños', 'Aprendemos con Miss Julissa')],
    mas=r'''<p>Juega en familia a «palabras encadenadas» diciendo solo sustantivos.</p>''',
)
