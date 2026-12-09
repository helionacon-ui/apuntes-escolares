from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('Nominativo', 'sujeto y atributo', AC), ('Vocativo', 'llamada: «¡oh, niña!»', MU), ('Acusativo', 'complemento directo; dirección con ad, in', C4),
            ('Genitivo', 'complemento del nombre: «de»', C3), ('Dativo', 'complemento indirecto: «a, para»', C2), ('Ablativo', 'circunstancial: «con, en, por, desde»', C6)]
    f1 = tabla(rows, x2=120, size=12, label='Los casos y sus funciones')
    f2 = rejilla(['Singular', 'Plural'], [('N', ['ros-a', 'ros-ae']), ('V', ['ros-a', 'ros-ae']), ('Ac', ['ros-am', 'ros-as']), ('G', ['ros-ae', 'ros-arum']),
                                          ('D', ['ros-ae', 'ros-is']), ('Ab', ['ros-ā', 'ros-is'])], w0=44, cw=110, rh=26, size=13, label='Primera declinación')
    return [('Casos y funciones', f1, 'Cada caso tiene funciones típicas. El ablativo suele ir con preposición (cum, in, ex, a/ab, de).'),
            ('Primera declinación: rosa, rosae', f2, 'Tema en -a. Casi todos sus sustantivos son femeninos; hay algunos masculinos de persona: agricola, nauta, poeta.')]


T = dict(
    n=2, id='casos', titulo='Los casos y la primera declinación', bloque='Morfología nominal', saberes=['A2', 'A5', 'A1'],
    objetivo='Entender qué es un caso y para qué sirve, relacionar cada caso con sus funciones sintácticas, declinar sustantivos de la primera declinación y traducir oraciones sencillas con el verbo sum.',
    flash=[
        'Seis casos: nominativo, vocativo, acusativo, genitivo, dativo y ablativo.',
        'Enunciado del sustantivo: nominativo + genitivo + género: rosa, rosae (f.). El genitivo dice la declinación.',
        '1.ª declinación: genitivo singular en -ae; casi todos femeninos.',
        'Terminaciones que se repiten: -ae (G y D sg, N y V pl), -is (D y Ab pl).',
        'Sum: sum, es, est, sumus, estis, sunt. Con sum, el atributo va en nominativo.',
    ],
    cero=[
        'En latín la terminación de una palabra dice qué papel cumple en la oración.',
        'Cada una de esas formas se llama caso, y la lista de todas, declinación.',
        'Empezamos por la primera declinación, la de las palabras como rosa y puella.',
    ],
    fondo=[
        ('Qué es un caso', r'''<p>Un <b>caso</b> es cada forma que toma una palabra según su función en la oración. El latín tiene seis: <b>nominativo</b> (sujeto y atributo), <b>vocativo</b> (para llamar), <b>acusativo</b> (complemento directo y, con preposición, dirección), <b>genitivo</b> (complemento del nombre), <b>dativo</b> (complemento indirecto) y <b>ablativo</b> (complementos circunstanciales, a menudo con preposición). Hay casos en singular y en plural: doce formas por palabra, aunque varias coinciden. El conjunto de terminaciones que siguen las palabras de un mismo tipo es una <b>declinación</b>; hay cinco.</p>'''),
        ('El enunciado y el tema', r'''<p>En el diccionario cada sustantivo aparece con su <b>enunciado</b>: nominativo singular, genitivo singular (abreviado) y género. <i>Rosa, -ae (f.)</i>. El <b>genitivo singular</b> dice la declinación (-ae, 1.ª; -i, 2.ª; -is, 3.ª; -us, 4.ª; -ei, 5.ª) y, quitándole la terminación, se obtiene la <b>raíz</b> (ros-) a la que se añaden las desinencias. Las palabras de la <b>primera declinación</b> son casi todas femeninas (puella «niña», insula «isla», terra «tierra», via «camino»), con algunos masculinos que indican oficios de hombres en Roma: agricola «agricultor», nauta «marinero», poeta.</p>'''),
        ('Las desinencias de la primera', r'''<p>Singular: N -a, V -a, Ac -am, G -ae, D -ae, Ab -ā. Plural: N -ae, V -ae, Ac -as, G -arum, D -is, Ab -is. Fíjate en las <b>formas ambiguas</b>: <i>rosae</i> puede ser genitivo o dativo singular, o nominativo o vocativo plural; <i>rosis</i>, dativo o ablativo plural. El contexto (el verbo, otras palabras que concuerdan) decide. El ablativo singular tiene la -a larga, lo que en los textos sin marcas solo se nota por el sentido o la preposición.</p>
<div class="box trap"><b>Cuidado</b> Ante una forma en -ae, apunta todas las posibilidades y descarta: si el verbo está en plural y no hay otro sujeto, seguramente es nominativo plural.</div>'''),
        ('El verbo sum y la oración atributiva', r'''<p>El verbo <b>sum</b> «ser, estar, haber» es irregular: presente sum, es, est, sumus, estis, sunt; imperfecto eram, eras, erat…; futuro ero, eris, erit… En la <b>oración atributiva</b>, el sujeto y el atributo van en <b>nominativo</b> y concuerdan: <i>Puella laeta est</i> «La niña está contenta». El verbo sum también expresa existencia: <i>In insula villa est</i> «En la isla hay una casa de campo». Método para traducir: busca el verbo, busca el sujeto en nominativo (que concuerde en número), y luego el resto de casos.</p>'''),
    ],
    reel='lat1-t2-casos', sim=('casos1', 'Caso y función', 'Identifica el caso de la palabra destacada en oraciones con palabras de la primera declinación y la función que cumple.'),
    ejemplos=[
        dict(t='Analizar formas', enun=r'''<p>Di todos los casos posibles de: <i>insulam, nautae, viis, Romae</i>.</p>''',
             sol=r'''<p><i>insulam</i>: Ac sg. <i>nautae</i>: G sg, D sg, N pl, V pl. <i>viis</i>: D pl, Ab pl. <i>Romae</i>: G sg, D sg, N pl, V pl; y además, con nombres de ciudad, <b>locativo</b> «en Roma».</p>'''),
        dict(t='Traducir', enun=r'''<p>Traduce: <i>Agricolae filia rosas puellis dat.</i></p>''',
             sol=r'''<p>Verbo: <i>dat</i> (3.ª sg) «da». Sujeto: <i>filia</i> (N sg). <i>agricolae</i>: G sg «del agricultor». <i>rosas</i>: Ac pl, CD. <i>puellis</i>: D pl, CI. → «<b>La hija del agricultor da rosas a las niñas</b>».</p>'''),
        dict(t='Con sum', enun=r'''<p>Traduce: <i>Hispania magna insula non est; paeninsula est.</i></p>''',
             sol=r'''<p>«<b>Hispania no es una gran isla; es una península</b>». <i>Hispania</i> es sujeto en nominativo; <i>magna insula</i> y <i>paeninsula</i>, atributos en nominativo. Paeninsula viene de paene «casi» + insula: «casi isla».</p>'''),
    ],
    test=[
        dict(q='El caso del complemento directo es…', o=[
            ('El acusativo', True, 'puellam, rosas.'),
            ('El dativo', False, 'Es el del CI.'),
            ('El genitivo', False, 'Es el del CN.'),
            ('El nominativo', False, 'Es el del sujeto.')]),
        dict(q='En el enunciado «nauta, -ae (m.)», el genitivo indica que es de la…', o=[
            ('Primera declinación', True, 'Genitivo en -ae.'),
            ('Segunda declinación', False, 'Genitivo en -i.'),
            ('Tercera declinación', False, 'Genitivo en -is.'),
            ('Ninguna: es masculino', False, 'Hay masculinos en la primera.')]),
        dict(q='«Rosis» puede ser…', o=[
            ('Dativo o ablativo plural', True, 'Comparten -is.'),
            ('Genitivo singular', False, 'Sería rosae.'),
            ('Acusativo plural', False, 'Sería rosas.'),
            ('Nominativo plural', False, 'Sería rosae.')]),
        dict(q='En «Puella laeta est», laeta es…', o=[
            ('Atributo, en nominativo', True, 'Con sum.'),
            ('Complemento directo', False, 'Sum no lleva CD.'),
            ('Sujeto', False, 'El sujeto es puella.'),
            ('Ablativo', False, 'No.')]),
    ],
    trucos=['Aprende las declinaciones cantando o en columnas: N, V, Ac, G, D, Ab.', 'Anota todas las posibilidades de cada forma y descarta con el verbo.', 'Busca siempre primero el verbo y luego el sujeto.'],
    errores=['Traducir en el orden latino sin reorganizar.', 'Tomar nautae siempre por plural.', 'Olvidar que el atributo va en nominativo.'],
    videos=[('Hc4wDmhH62c', 'La 1.ª declinación en latín', 'unComo'), ('9j6gS8vy3DQ', 'Casos del latín: sintaxis fundamental', 'Paco Álvarez philologus')],
    mas=r'''<p>Escribe en latín frases sobre tu entorno con lo que ya sabes: <i>Carthago Nova in Hispania est. Puellae et nautae in via sunt.</i> Léelas en voz alta con la pronunciación clásica.</p>''',
)
