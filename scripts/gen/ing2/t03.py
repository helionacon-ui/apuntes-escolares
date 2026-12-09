from svgs import *
from ._fig import tabla


def figs():
    rows = [('Sustantivo', '-tion, -ment, -ness, -ity, -ance, -er/-or, -ee', AC), ('Adjetivo', '-ful, -less, -ous, -able, -ive, -al, -ic', C6),
            ('Verbo', '-ise/-ize, -en, -ify · en-, re-', C3), ('Adverbio', '-ly (careful → carefully)', C5),
            ('Negación', 'un-, in-, im-, il-, ir-, dis-, mis-', C4), ('Otros prefijos', 'over- (demasiado), under-, pre-, post-', MU)]
    f1 = tabla(rows, x2=135, label='Sufijos y prefijos frecuentes por categoría')
    pistas = [('«to + verbo…»', 'definición de un VERBO', C3), ('«a person / thing that…»', 'SUSTANTIVO', AC), ('«(having / being) very…»', 'ADJETIVO', C6),
              ('«in a … way»', 'ADVERBIO', C5), ('«(n.) paragraph 2»', 'te dan la categoría: úsala', C4)]
    b = ''
    for k, (a, t, c) in enumerate(pistas):
        y = 8 + k * 34
        b += f'<rect x="8" y="{y}" width="404" height="28" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(16, y + 19, a, c, 12.5, 'start', True) + txt(404, y + 19, t, FG, 12, 'end')
    f2 = svg(420, 182, b, 'Pistas en la definición que indican la categoría de la palabra')
    return [('Formación de palabras', f1, 'El sufijo te dice la categoría: si la definición pide un adjetivo, busca -ful, -ous, -able…'),
            ('Leer la definición', f2, 'La forma de la definición indica qué clase de palabra buscas en el párrafo.')]


T = dict(
    n=3, id='vocabulary', titulo='Vocabulary: word formation and definitions', bloque='Vocabulary', saberes=['A5', 'B1'],
    objetivo='Encontrar en un texto la palabra que corresponde a una definición, reconocer su categoría y formar palabras con prefijos y sufijos.',
    flash=[
        'La pregunta 3 da definiciones y el párrafo: hay que encontrar la palabra exacta del texto.',
        'Copia la palabra tal como aparece (con su -s, -ed o -ing si la tiene y la definición lo pide).',
        'La categoría de la definición coincide con la de la palabra: «to…» → verbo; «a person who…» → sustantivo.',
        'Sufijos de sustantivo: -tion, -ment, -ness, -ity. De adjetivo: -ful, -less, -ous, -able.',
        'Falsos amigos: actually (en realidad), sensible (sensato), assist (ayudar), career (carrera profesional).',
    ],
    cero=[
        'Las palabras se fabrican: con <i>employ</i> (dar empleo) haces <i>employer</i> (quien emplea), <i>employee</i> (empleado), <i>employment</i> (empleo) y <i>unemployed</i> (parado).',
        'Si conoces las piezas, entiendes palabras que nunca has visto. Y si te piden un adjetivo, sabes qué terminación buscar.',
        'En la PAU no hace falta definir: hay que encontrar la palabra del texto que encaja con la definición dada.',
    ],
    fondo=[
        ('Cómo resolver la pregunta de definiciones', r'''<ol><li>Mira la categoría que indica la definición o el paréntesis (n., v., adj., adv.).</li><li>Ve al párrafo indicado y subraya solo las palabras de esa categoría.</li><li>Sustituye: la palabra debe poder ocupar el lugar de la definición en la frase del texto.</li><li>Cópiala con la misma forma que en el texto.</li></ol>'''),
        ('Familias de palabras', r'''<table class="tabla"><tr><th>Verbo</th><th>Sustantivo</th><th>Adjetivo</th><th>Contrario</th></tr>
<tr><td>succeed</td><td>success</td><td>successful</td><td>unsuccessful</td></tr>
<tr><td>believe</td><td>belief</td><td>believable</td><td>unbelievable</td></tr>
<tr><td>depend</td><td>dependence</td><td>dependent</td><td>independent</td></tr>
<tr><td>pollute</td><td>pollution</td><td>polluted</td><td>unpolluted</td></tr>
<tr><td>responsibility (n.)</td><td>—</td><td>responsible</td><td>irresponsible</td></tr></table>'''),
        ('Colocaciones y falsos amigos', r'''<p>En inglés unas palabras «van» con otras: <i>make a decision, do homework, take a photo, heavy traffic, strong coffee</i>. Y cuidado con los falsos amigos: <i>library</i> = biblioteca, <i>embarrassed</i> = avergonzado, <i>exit</i> = salida, <i>success</i> = éxito, <i>constipated</i> = estreñido.</p>
<div class="box trap"><b>Cuidado</b> <i>Economic</i> es «de la economía» (<i>economic crisis</i>); <i>economical</i> es «que ahorra» (<i>an economical car</i>).</div>'''),
    ],
    reel='i-t3-vocabulary', sim=('wordbuilder', 'Word builder', 'Elige una raíz y un prefijo o sufijo. El simulador te dice si la palabra existe, su categoría y su significado.'),
    ejemplos=[
        dict(t='Definición → palabra', enun=r'''<p>Paragraph: <i>«The Roman Theatre of Cartagena remained hidden under houses and the old cathedral for centuries until its discovery in 1988.»</i></p><p>Find a word that means: <b>the act of finding something for the first time (n.)</b>.</p>''',
             sol=r'''<p><b>discovery</b>. Es sustantivo (-<i>ery</i>, va detrás de <i>its</i>) y cabe en la frase: «until its <i>act of finding</i> in 1988».</p>'''),
        dict(t='Categoría', enun=r'''<p>Paragraph: <i>«Volunteers worked tirelessly to clean the beaches after the storm.»</i></p><p>Find: <b>without stopping or getting tired (adv.)</b>.</p>''',
             sol=r'''<p><b>tirelessly</b>: <i>tire</i> (cansar) + <i>-less</i> (sin) + <i>-ly</i> (adverbio). Modifica al verbo <i>worked</i>.</p>'''),
        dict(t='Formación', enun=r'''<p>Forma la palabra adecuada a partir de la que va entre paréntesis: <i>«The new law was very (success) ___ in reducing noise in the old town.»</i></p>''',
             sol=r'''<p><b>successful</b>. Tras <i>very</i> y el verbo <i>was</i> hace falta un adjetivo: <i>success</i> + <i>-ful</i>.</p>'''),
    ],
    test=[
        dict(q='Definición: «a person who is paid to work for someone». La palabra es…', o=[
            ('employee', True, '-ee: quien recibe la acción.'),
            ('employer', False, 'Es quien da el trabajo.'),
            ('employment', False, 'Es el empleo, no la persona.'),
            ('employ', False, 'Es el verbo.')]),
        dict(q='¿Qué sufijo forma adjetivos?', o=[
            ('-ous', True, 'dangerous, famous.'),
            ('-ness', False, 'Forma sustantivos.'),
            ('-ment', False, 'Forma sustantivos.'),
            ('-ise', False, 'Forma verbos.')]),
        dict(q='«Actually» significa…', o=[
            ('En realidad', True, 'Falso amigo: no es «actualmente».'),
            ('Actualmente', False, 'Eso es currently o nowadays.'),
            ('Activamente', False, 'Eso es actively.'),
            ('Exactamente', False, 'Eso es exactly.')]),
        dict(q='El contrario de «responsible» es…', o=[
            ('irresponsible', True, 'ir- delante de r.'),
            ('unresponsible', False, 'No existe.'),
            ('disresponsible', False, 'No existe.'),
            ('responsibleless', False, 'No existe.')]),
    ],
    trucos=['Rodea la categoría que pide la definición antes de buscar.', 'Prueba a sustituir la definición por la palabra en la frase del texto.', 'Aprende las palabras por familias, no sueltas.'],
    errores=['Dar una palabra de otra categoría (el verbo cuando piden el sustantivo).', 'Cambiar la forma de la palabra al copiarla.', 'Fiarse del parecido con el español (falsos amigos).'],
    videos=[('f3NqmVum2gs', 'Sufijos en inglés (2.º Bachillerato)', 'Academia Usero Videos Educativos'),
            ('FEoT-1-FB_s', 'Prefijos y sufijos en inglés', 'Francisco Ochoa Inglés Fácil')],
    mas=r'''<p>Un buen diccionario monolingüe en línea, como el <a href="https://dictionary.cambridge.org/" rel="noopener" target="_blank">Cambridge Dictionary</a>, da la categoría, la pronunciación y ejemplos de cada palabra. Busca las definiciones de las palabras nuevas: así practicas también la pregunta 3.</p>''',
)
