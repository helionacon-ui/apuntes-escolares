from svgs import *
from ._fig import tabla


def figs():
    rows = [('Adecuación', 'ajuste a la situación, el receptor y el canal', AC), ('Coherencia', 'un tema, ideas relacionadas y ordenadas', C2),
            ('Cohesión', 'mecanismos que enlazan frases y párrafos', C3)]
    f1 = tabla(rows, x2=120, size=13, label='Propiedades del texto')
    rows2 = [('Repetición', 'el Mar Menor… el Mar Menor', AC), ('Sinónimos', 'la laguna, el mar interior', C2), ('Pronombres', 'lo, ella, este', C3),
             ('Elipsis', 'Ana llegó y [Ana] saludó', C4), ('Hiperónimos', 'pino, encina → árboles', C5), ('Conectores', 'además, pero, por tanto', C6)]
    f2 = tabla(rows2, x2=120, size=12.5, label='Mecanismos de cohesión')
    return [('Tres propiedades', f1, 'Un texto funciona cuando es adecuado, coherente y está bien cohesionado.'),
            ('Cohesión', f2, 'Los mecanismos de cohesión evitan repeticiones y guían al lector.')]


T = dict(
    n=4, id='cohesion', titulo='Coherencia y cohesión', bloque='Comunicación', saberes=['B3', 'B5'],
    objetivo='Reconocer y usar las propiedades del texto (adecuación, coherencia, cohesión), identificar los mecanismos de referencia y los conectores, y revisar los propios escritos.',
    flash=[
        'Coherencia: un tema y una progresión lógica de las ideas.',
        'Cohesión léxica: repetición, sinónimos, hiperónimos, campo semántico.',
        'Cohesión gramatical: pronombres, elipsis, deícticos.',
        'Conectores: aditivos, adversativos, causales, consecutivos, de orden.',
        'Anáfora (refiere a algo anterior) y catáfora (a algo posterior).',
    ],
    cero=[
        'Un texto no es una lista de frases: todas tienen que «ir juntas».',
        'La coherencia es el sentido global; la cohesión, los hilos que unen las frases.',
        'Pronombres, sinónimos y conectores son esos hilos.',
    ],
    fondo=[
        ('Coherencia', r'''<p>Un texto es coherente si tiene un tema, la información progresa (se añade algo nuevo a lo ya dicho) y no hay contradicciones. Se rompe si saltamos de tema sin aviso o si una frase contradice a otra.</p>'''),
        ('Mecanismos de referencia', r'''<p>Para no repetir, sustituimos: con <b>sinónimos</b> («Calblanque… el parque regional»), <b>hiperónimos</b> («los flamencos… las aves»), <b>pronombres</b> («Leí el libro y lo recomendé»), <b>elipsis</b> (se omite lo que se sobreentiende) o <b>deícticos</b> (aquí, entonces, esto). Cuando el elemento remite a algo anterior es <b>anáfora</b>; si anticipa algo, <b>catáfora</b> («Te digo una cosa: estudia»).</p>'''),
        ('Conectores', r'''<p>Señalan la relación entre ideas: <b>adición</b> (además, asimismo), <b>oposición</b> (pero, sin embargo, en cambio), <b>causa</b> (porque, ya que), <b>consecuencia</b> (por tanto, así que), <b>orden</b> (en primer lugar, por último), <b>ejemplificación</b> (por ejemplo), <b>reformulación</b> (es decir). Elegir mal un conector cambia el sentido.</p>
<div class="box trap"><b>Cuidado</b> «Sin embargo» exige que lo siguiente contraste con lo anterior.</div>'''),
    ],
    reel='l4-t4-cohesion', sim=('cohesion', 'Sigue los hilos del texto', 'Pulsa una palabra marcada y verás a qué se refiere y qué mecanismo de cohesión es.'),
    ejemplos=[
        dict(t='Mecanismos', enun='«La catedral de Murcia mezcla estilos. Su fachada principal es barroca; la torre, de varios estilos.» Señala los mecanismos de cohesión.',
             sol='<p>«Su» remite a la catedral (anáfora pronominal); en «la torre, renacentista» hay elipsis del verbo «es».</p><p class="sol-ok">Pronombre posesivo y elipsis.</p>'),
        dict(t='Conectores', enun='Elige el conector: «Estudió mucho; ___, suspendió». (por tanto / sin embargo)',
             sol='<p>La segunda idea contrasta con lo esperado.</p><p class="sol-ok">Sin embargo.</p>'),
        dict(t='Revisión', enun='Mejora: «Fui al Teatro Romano. El Teatro Romano es precioso. En el Teatro Romano vi una obra».',
             sol='<p>Se sustituyen repeticiones y se añaden conectores.</p><p class="sol-ok">«Fui al Teatro Romano de Cartagena, que es precioso; además, allí vi una obra».</p>'),
    ],
    test=[
        dict(q='«Perros, gatos y canarios: todos los animales necesitan cuidados». «Animales» es…', o=[
            ('un hiperónimo', True, 'Engloba a los otros.'),
            ('un sinónimo', False, 'No significa lo mismo.'),
            ('un pronombre', False, 'Es un sustantivo.'),
            ('una elipsis', False, 'No se omite nada.')]),
        dict(q='«Te lo advierto: no llegues tarde». «Lo» es…', o=[
            ('una catáfora', True, 'Anticipa lo que viene.'),
            ('una anáfora', False, 'No remite a algo anterior.'),
            ('un conector', False, 'Es un pronombre.'),
            ('un hiperónimo', False, 'No.')]),
        dict(q='«Por tanto» expresa…', o=[
            ('consecuencia', True, 'Saca una conclusión.'),
            ('causa', False, 'Sería «porque».'),
            ('oposición', False, 'Sería «pero».'),
            ('adición', False, 'Sería «además».')]),
        dict(q='Un texto que cambia de tema sin relación falla en…', o=[
            ('coherencia', True, 'Pierde el sentido global.'),
            ('adecuación', False, 'Eso es ajustarse a la situación.'),
            ('ortografía', False, 'No.'),
            ('registro', False, 'No.')]),
    ],
    trucos=['Al revisar, busca palabras repetidas en la misma frase o en frases seguidas.', 'Ten a mano una lista de conectores por tipo.', 'Comprueba que cada pronombre tiene un referente claro.'],
    errores=['Pronombres ambiguos («Juan vio a Pedro y le dijo que su madre…»).', 'Conectores que no corresponden a la relación.', 'Párrafos de una sola frase sin relación.'],
    videos=[('OCNVQt4W1i4', 'Mecanismos de cohesión textual', 'LenGuay')],
    mas=r'''<p>Coge un texto tuyo antiguo y marca con colores los mecanismos de cohesión. ¿Cuál usas más? ¿Cuál te falta?</p>''',
)
