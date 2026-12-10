from svgs import *
from ._fig import tabla


def figs():
    rows = [('Omnisciente', 'lo sabe todo, entra en la mente de todos', AC), ('Testigo', 'un personaje secundario que cuenta lo que ve', C2),
            ('Protagonista', 'narra su propia historia en primera persona', C3), ('Objetivo', 'como una cámara: solo lo que se ve y se oye', C4),
            ('Estilo indirecto libre', 'la voz del narrador se funde con el pensamiento del personaje', C5), ('Varios narradores', 'perspectivas que se contradicen', C6)]
    f1 = tabla(rows, x2=150, size=12, label='Tipos de narrador')
    rows2 = [('Balzac', 'La comedia humana: la sociedad francesa entera', AC), ('Flaubert', 'Madame Bovary (1857): sueños y aburrimiento', C2),
             ('Dickens', 'Oliver Twist, Grandes esperanzas: pobreza en Londres', C3), ('Tolstói', 'Guerra y paz, Anna Karénina', C4),
             ('Dostoievski', 'Crimen y castigo: culpa y redención', C5), ('Zola', 'naturalismo: herencia y ambiente', C6)]
    f2 = tabla(rows2, x2=110, size=12, label='Grandes realistas')
    return [('El narrador', f1, 'La novela realista prefiere el narrador omnisciente, pero Flaubert generalizó el estilo indirecto libre.'),
            ('Autores realistas', f2, 'La novela realista quiso ser un espejo de la sociedad de su tiempo.')]


T = dict(
    n=8, id='realismo', titulo='Realismo y naturalismo: la gran novela del siglo XIX', bloque='Siglo XIX', saberes=['B4', 'C1', 'B5'],
    objetivo='Explicar los rasgos del Realismo y del Naturalismo, conocer las grandes novelas de Balzac, Flaubert, Dickens, Tolstói y Dostoievski, distinguir los tipos de narrador y analizar la técnica del estilo indirecto libre.',
    flash=[
        'Realismo (mediados del XIX): reflejar la sociedad con objetividad y detalle.',
        'Francia: Balzac, Stendhal, Flaubert (Madame Bovary).',
        'Inglaterra: Dickens, las hermanas Brontë, George Eliot.',
        'Rusia: Tolstói (Anna Karénina), Dostoievski (Crimen y castigo), Chéjov.',
        'Naturalismo (Zola): el ser humano determinado por la herencia y el ambiente.',
    ],
    cero=[
        'Las novelas realistas parecen fotografías de su época.',
        'Cuentan vidas corrientes: matrimonios, dinero, trabajo, ambición.',
        'Son novelas largas que permiten conocer a fondo a sus personajes.',
    ],
    fondo=[
        ('El Realismo', r'''<p>A mediados del siglo XIX, con la burguesía en el poder, la industrialización y el auge de la ciencia, la novela se propuso <b>reflejar la realidad</b> con <b>objetividad</b>: observación minuciosa, descripciones detalladas, personajes de la clase media y baja, temas contemporáneos (el dinero, el matrimonio, la ambición, la pobreza) y un <b>narrador omnisciente</b> que lo sabe todo. Stendhal la definió como un espejo que se pasea a lo largo de un camino.</p>'''),
        ('Francia e Inglaterra', r'''<p><b>Balzac</b> quiso retratar toda la sociedad francesa en las novelas de <b>La comedia humana</b>, con personajes que reaparecen de una a otra. <b>Flaubert</b>, en <b>Madame Bovary</b> (1857), cuenta la historia de Emma, una mujer de provincias que, alimentada por novelas románticas, se ahoga en el aburrimiento de su matrimonio y en las deudas; Flaubert cuidaba cada frase y perfeccionó el <b>estilo indirecto libre</b>. En Inglaterra, <b>Dickens</b> denunció la pobreza y la explotación infantil en Londres (<i>Oliver Twist</i>) con humor y sentimentalismo; <b>Charlotte</b> y <b>Emily Brontë</b> escribieron <i>Jane Eyre</i> y <i>Cumbres borrascosas</i>, entre el realismo y la pasión romántica.</p>'''),
        ('La novela rusa', r'''<p>La novela rusa del XIX es una de las cumbres de la literatura universal. <b>Tolstói</b> escribió <b>Guerra y paz</b>, un fresco de la sociedad rusa durante las guerras napoleónicas, y <b>Anna Karénina</b>, sobre una mujer que abandona a su marido por amor y es rechazada por la sociedad. <b>Dostoievski</b> exploró la mente humana: en <b>Crimen y castigo</b>, el estudiante Raskólnikov mata a una usurera convencido de que algunos hombres extraordinarios están por encima de la ley, y después lo devora la culpa. <b>Chéjov</b> renovó el cuento y el teatro con historias de vidas aparentemente sin acontecimientos.</p>
<div class="box trap"><b>Cuidado</b> El Naturalismo no es solo «más realismo»: añade una tesis científica, el determinismo, según la cual la herencia y el ambiente explican la conducta.</div>'''),
        ('Naturalismo y estilo indirecto libre', r'''<p><b>Émile Zola</b> fundó el <b>Naturalismo</b>: aplicó a la novela el método experimental de la ciencia y mostró cómo la herencia y el medio (la mina, la taberna, la miseria) determinan a los personajes, como en <i>Germinal</i>. Una técnica clave de esta época es el <b>estilo indirecto libre</b>: el narrador cuenta en tercera persona, pero con las palabras y la manera de pensar del personaje, sin verbos como «dijo» o «pensó»: «Emma miró por la ventana. ¡Otra vez la lluvia, otra vez aquel pueblo!». Así el lector entra en la mente del personaje sin perder la voz del narrador.</p>'''),
    ],
    reel='lit1-t8-realismo', sim=('narrador', '¿Quién narra?', 'Lee cada fragmento escrito para el ejercicio y decide qué tipo de narrador o técnica se usa.'),
    ejemplos=[
        dict(t='Estilo indirecto libre', enun=r'''<p>Transforma en estilo indirecto libre: <i>Ana pensó: «No aguanto más esta ciudad».</i></p>''',
             sol=r'''<p>«Ana miraba la calle. <b>No aguantaba más aquella ciudad.</b>» Se pasa a tercera persona y al pasado, se cambia «esta» por «aquella», y se quita el verbo introductor y las comillas: la frase es a la vez del narrador y del pensamiento de Ana.</p>'''),
        dict(t='Bovarismo', enun=r'''<p>¿Qué se entiende por «bovarismo»?</p>''',
             sol=r'''<p>La tendencia a vivir insatisfecho porque uno se imagina una vida distinta, más intensa o glamurosa, a partir de lo que lee o ve. Viene de Emma Bovary, que medía su vida real con la vara de las novelas románticas. Hoy puede relacionarse con la comparación constante en las redes sociales.</p>'''),
        dict(t='Comparar', enun=r'''<p>Compara Anna Karénina y Madame Bovary.</p>''',
             sol=r'''<p>Las dos son mujeres casadas que buscan en un amor fuera del matrimonio una vida más plena y acaban trágicamente. <b>Flaubert</b> muestra con ironía la mediocridad de Emma y su entorno; <b>Tolstói</b> sitúa a Anna en un gran panorama social y moral, en contraste con la historia de Levin, que busca el sentido de la vida en el campo y la familia.</p>'''),
    ],
    test=[
        dict(q='El narrador típico de la novela realista es…', o=[
            ('Omnisciente', True, 'Lo sabe todo.'),
            ('Protagonista', False, 'No es el más típico.'),
            ('Objetivo', False, 'Se generaliza en el s. XX.'),
            ('Múltiple', False, 'No.')]),
        dict(q='Crimen y castigo es de…', o=[
            ('Dostoievski', True, 'Raskólnikov.'),
            ('Tolstói', False, 'Escribió Anna Karénina.'),
            ('Chéjov', False, 'No.'),
            ('Pushkin', False, 'No.')]),
        dict(q='El Naturalismo de Zola defiende que…', o=[
            ('La herencia y el ambiente determinan la conducta', True, 'Determinismo.'),
            ('El sentimiento guía al ser humano', False, 'Eso es romántico.'),
            ('Hay que seguir las tres unidades', False, 'No.'),
            ('La literatura debe evitar la realidad', False, 'No.')]),
        dict(q='En el estilo indirecto libre…', o=[
            ('El narrador adopta la voz del personaje sin verbo introductor', True, 'Mezcla de voces.'),
            ('El personaje habla entre comillas', False, 'Eso es estilo directo.'),
            ('Se usa «dijo que»', False, 'Eso es estilo indirecto.'),
            ('No hay narrador', False, 'No.')]),
    ],
    trucos=['Realismo = espejo de la sociedad; Naturalismo = experimento científico.', 'Para el narrador, pregúntate: ¿quién sabe qué?', 'Busca frases en tercera persona que suenan a pensamiento: estilo indirecto libre.'],
    errores=['Confundir estilo indirecto con indirecto libre.', 'Atribuir Anna Karénina a Dostoievski.', 'Pensar que el Realismo carece de crítica social.'],
    videos=[('m7VuflYzUFo', 'Realismo y naturalismo en la literatura', 'Fernando Galindo')],
    mas=r'''<p>Elige una novela realista y escribe una página contando un día de tu barrio de Cartagena o Murcia al estilo de Balzac: describe calles, tiendas y personajes con detalle.</p>''',
)
