from svgs import *
from ._fig import tabla


def figs():
    rows = [('Prefijos negativos', 'un-happy, im-possible, ir-regular, dis-agree, il-legal', AC), ('Sustantivos', '-tion, -ment, -ness, -ity, -ance/-ence, -er/-or', C2),
            ('Adjetivos', '-ful, -less, -ous, -able/-ible, -al, -ive, -y', C3), ('Verbos', '-ise/-ize, -en, -ify: modernise, widen, simplify', C4), ('Adverbios', '-ly: careful → carefully', C6)]
    f1 = tabla(rows, w=600, x2=150, size=12.5, label='Formación de palabras')
    rows = [('actually', 'en realidad (no «actualmente» = currently)', AC), ('sensible', 'sensato (sensitive = sensible)', C2), ('embarrassed', 'avergonzado (no embarazada = pregnant)', C3),
            ('library', 'biblioteca (librería = bookshop)', C4), ('carpet', 'alfombra (carpeta = folder)', C5), ('assist', 'ayudar (asistir a = attend)', C6)]
    f2 = tabla(rows, w=600, x2=110, size=12.5, label='Falsos amigos frecuentes')
    return [('Prefijos y sufijos', f1, 'Conocer los sufijos te dice la categoría de la palabra que falta.'),
            ('Falsos amigos', f2, 'Parecen iguales al español, pero significan otra cosa.')]


T = dict(
    n=4, id='vocabulary', titulo='Vocabulary: word formation, collocations and false friends', bloque='Vocabulary', saberes=['A5', 'B1'],
    objetivo='Formar palabras con prefijos y sufijos, usar colocaciones frecuentes (make/do, have/take) y evitar los falsos amigos aprovechando lo que ya sabes de español.',
    flash=[
        'Sufijos: -tion, -ment, -ness (sustantivo); -ful, -less, -able (adjetivo); -ise, -en (verbo); -ly (adverbio).',
        'Prefijos negativos: un-, in-, im-, ir-, il-, dis-, mis-.',
        'make a mistake / a decision; do homework / exercise / your best.',
        'Falsos amigos: actually, sensible, embarrassed, library, carpet, assist.',
        'Los cognados verdaderos (information, possible) te ayudan a leer.',
    ],
    cero=[
        'Muchas palabras inglesas se forman como en español: happy → unhappy (feliz → infeliz).',
        'Algunas palabras se parecen al español y engañan: son los falsos amigos.',
        'Las palabras van en parejas fijas: make a mistake, no do a mistake.',
    ],
    fondo=[
        ('Formación de palabras', r'''<p>En los ejercicios de <i>word formation</i> hay que mirar qué categoría pide el hueco: tras un artículo, un sustantivo (<i>the <b>development</b></i>); tras <i>be</i> o antes de un sustantivo, un adjetivo (<i>a <b>successful</b> plan</i>); modificando a un verbo, un adverbio (<i>she spoke <b>clearly</b></i>). Fíjate en el sentido negativo: <i>It's <b>impossible</b>, he's <b>unemployed</b>.</i></p>'''),
        ('Colocaciones', r'''<p>Combinaciones fijas: <b>make</b> (a mistake, a decision, money, noise, friends, an effort), <b>do</b> (homework, the shopping, a course, someone a favour), <b>have</b> (breakfast, fun, a shower, a look), <b>take</b> (a photo, an exam, a break, part in). También adjetivos con preposición: <i>good at, interested in, afraid of, keen on</i>.</p>'''),
        ('Falsos amigos', r'''<p>El español ayuda mucho a leer en inglés, pero hay trampas: <i>actually</i> = en realidad; <i>eventually</i> = finalmente; <i>sensible</i> = sensato; <i>embarrassed</i> = avergonzado; <i>exit</i> = salida (no éxito = success); <i>constipated</i> = estreñido (resfriado = have a cold); <i>large</i> = grande.</p>'''),
        ('Aprender vocabulario', r'''<p>Aprende palabras en familias (<i>success, succeed, successful, successfully</i>), con su contexto y su pronunciación. Usa diccionarios monolingües en línea (Cambridge, Oxford Learner's) para ver ejemplos y colocaciones.</p>
<div class="box trap"><b>Cuidado</b> «Realize» es darse cuenta; «realizar» es <i>carry out</i>.</div>'''),
    ],
    reel='i1-t4-vocabulary', sim=('wordbuilder', 'Word builder', 'Elige una raíz y un afijo: verás la palabra resultante, su categoría y un ejemplo.'),
    ejemplos=[
        dict(t='Word formation', enun='Complete with the correct form of the word in capitals: «The ___ of the new tram line was a big success.» (OPEN) / «She answered ___.» (CORRECT)',
             sol=r'''<p class="sol-ok">opening (sustantivo) · correctly (adverbio).</p>'''),
        dict(t='Make o do', enun='Complete: «I ___ a lot of mistakes in the test, but I ___ my best.»',
             sol=r'''<p class="sol-ok">made · did.</p>'''),
        dict(t='Falsos amigos', enun='Translate: «En realidad, mi hermana es muy sensata.»',
             sol=r'''<p class="sol-ok">Actually, my sister is very sensible.</p>'''),
    ],
    test=[
        dict(q='The opposite of «responsible» is…', o=[('irresponsible', True, 'ir- ante r.'), ('unresponsible', False, 'No existe.'), ('disresponsible', False, 'No.'), ('inresponsible', False, 'No.')]),
        dict(q='«Librería» in English is…', o=[('bookshop', True, 'Library es biblioteca.'), ('library', False, 'Falso amigo.'), ('bookcase', False, 'Estantería.'), ('librery', False, 'No.')]),
        dict(q='«___ a photo»', o=[('take', True, 'Colocación.'), ('make', False, 'No.'), ('do', False, 'No.'), ('have', False, 'No.')]),
        dict(q='Noun from «happy»:', o=[('happiness', True, '-ness.'), ('happyness', False, 'y → i.'), ('happily', False, 'Adverbio.'), ('happiment', False, 'No.')]),
    ],
    trucos=['Mira la palabra anterior y la posterior al hueco para saber la categoría.', 'Apunta los falsos amigos en una lista aparte.', 'Aprende colocaciones, no palabras sueltas.'],
    errores=['«Do a mistake».', 'Traducir «actualmente» por «actually».', 'Olvidar cambiar la y por i (happiness).'],
    videos=[],
    mas=r'''<p>Elige un artículo corto en inglés y subraya diez palabras con prefijo o sufijo. Escribe la familia de cada una.</p>''',
)
