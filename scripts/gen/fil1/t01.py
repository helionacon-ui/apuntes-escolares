from svgs import *
from ._fig import tabla


def figs():
    rows = [('Mito', 'relato tradicional; dioses y fuerzas personificadas; se cree sin pruebas', C4), ('Logos', 'razón y argumento; causas naturales; se discute y se revisa', AC),
            ('Tales (s. VI a. C.)', 'el agua como principio (arjé) de todo', C2), ('Sócrates', '«solo sé que no sé nada»: preguntar para pensar', C3), ('Asombro', 'según Aristóteles, origen de la filosofía', C6)]
    f1 = tabla(rows, x2=120, size=12.5, label='Del mito al logos')
    rows = [('Metafísica', '¿qué es la realidad?', AC), ('Epistemología', '¿qué podemos conocer?', C2), ('Lógica', '¿cómo razonar bien?', C3), ('Antropología', '¿qué es el ser humano?', C4),
            ('Ética', '¿qué debo hacer?', C5), ('Política', '¿cómo organizar la sociedad?', C6), ('Estética', '¿qué es la belleza, qué es el arte?', AC)]
    f2 = tabla(rows, x2=120, size=12.5, label='Las ramas de la filosofía y sus preguntas')
    return [('Del mito al logos', f1, 'La filosofía nace cuando las explicaciones se someten a la crítica racional.'),
            ('Ramas', f2, 'Kant resumió la filosofía en cuatro preguntas: qué puedo saber, qué debo hacer, qué me cabe esperar y qué es el ser humano.')]


T = dict(
    n=1, id='filosofia', titulo='¿Qué es la filosofía?', bloque='La filosofía y el ser humano', saberes=['A1'],
    objetivo='Explicar el origen de la filosofía en Grecia, diferenciar mito y logos, conocer las ramas de la filosofía y su relación con la ciencia, la religión y el arte.',
    flash=[
        'Filosofía = «amor a la sabiduría» (philo + sophía).',
        'Nace en Grecia (s. VI a. C.) con el paso del mito al logos.',
        'Los presocráticos buscan el arjé, el principio de todas las cosas.',
        'Ramas: metafísica, epistemología, lógica, antropología, ética, política y estética.',
        'La filosofía pregunta por los fundamentos; la ciencia, por los hechos medibles.',
    ],
    cero=[
        'Filosofar es hacerse preguntas profundas y buscar respuestas con argumentos.',
        'Los mitos explicaban el mundo con dioses; la filosofía, con razones.',
        'Todos filosofamos cuando nos preguntamos si algo es justo o si existe la libertad.',
    ],
    fondo=[
        ('Del mito al logos', r'''<p>Los <b>mitos</b> explicaban el mundo con relatos sobre dioses y héroes (el rayo lo lanza Zeus). En las colonias griegas de Jonia, en el siglo VI a. C., surgió otra forma de pensar: buscar causas naturales y discutirlas con razones. <b>Tales de Mileto</b> afirmó que todo procede del agua; Anaxímenes, del aire; Heráclito vio en el cambio constante la ley del cosmos; Parménides defendió que el ser es inmutable. Lo importante no son sus respuestas, sino que pudieran criticarse.</p>'''),
        ('Sócrates y el diálogo', r'''<p>En Atenas, <b>Sócrates</b> (s. V a. C.) llevó la filosofía a la plaza pública: interrogaba a sus conciudadanos para mostrarles que no sabían lo que creían saber (ironía) y ayudarles a encontrar la verdad por sí mismos (mayéutica). Su lema «solo sé que no sé nada» resume la actitud filosófica: reconocer la propia ignorancia para seguir buscando.</p>'''),
        ('Ramas y métodos', r'''<p>La filosofía se organiza en ramas según sus preguntas: realidad (metafísica), conocimiento (epistemología), razonamiento (lógica), ser humano (antropología), acción (ética y política) y belleza (estética). Sus métodos son el análisis de conceptos, la argumentación, el diálogo, la duda metódica o la fenomenología (describir la experiencia).</p>'''),
        ('Filosofía y otros saberes', r'''<p>La filosofía fue la madre de las ciencias: la física, la psicología o la economía se independizaron de ella. Hoy dialoga con la ciencia (¿qué es una ley natural?), con la religión (¿se puede demostrar Dios?) y con el arte. Su utilidad: pensar críticamente, no aceptar ideas sin examinarlas y dar sentido a nuestra vida.</p>
<div class="box trap"><b>Cuidado</b> El mito no es «mentira»: es otra forma de explicación, simbólica y no sometida a crítica racional.</div>'''),
    ],
    reel='fi1-t1-filosofia', sim=('mitologos', '¿Mito o logos?', 'Lee cada explicación y decide si es mítica o racional; después explora a los primeros filósofos.'),
    ejemplos=[
        dict(t='Mito o logos', enun='Clasifica: a) «Las estaciones existen porque Perséfone pasa medio año en el inframundo». b) «Las estaciones se deben a la inclinación del eje de la Tierra».',
             sol=r'''<p>a) Recurre a dioses y se transmite sin discusión: mito. b) Causa natural, comprobable y discutible: logos.</p><p class="sol-ok">a) mito; b) logos.</p>'''),
        dict(t='Rama de la filosofía', enun='¿A qué rama pertenece cada pregunta? a) ¿Es lícito mentir para salvar una vida? b) ¿Puedo estar seguro de que no estoy soñando? c) ¿Es arte un urinario en un museo?',
             sol=r'''<p class="sol-ok">a) ética; b) epistemología; c) estética.</p>'''),
        dict(t='Actitud socrática', enun='Explica el sentido de «solo sé que no sé nada».',
             sol=r'''<p>No es una renuncia a saber: es reconocer la ignorancia como punto de partida. Quien cree saberlo todo deja de buscar.</p><p class="sol-ok">Humildad intelectual como origen de la búsqueda de la verdad.</p>'''),
    ],
    test=[
        dict(q='«Filosofía» significa…', o=[('amor a la sabiduría', True, 'Philo + sophía.'), ('ciencia de la naturaleza', False, 'No.'), ('estudio de los dioses', False, 'Teología.'), ('arte de hablar', False, 'Retórica.')]),
        dict(q='El primer filósofo según la tradición es…', o=[('Tales de Mileto', True, 'S. VI a. C.'), ('Sócrates', False, 'Posterior.'), ('Platón', False, 'Posterior.'), ('Homero', False, 'Poeta.')]),
        dict(q='La rama que estudia el conocimiento es…', o=[('la epistemología', True, 'Teoría del conocimiento.'), ('la estética', False, 'Belleza.'), ('la ética', False, 'Acción.'), ('la metafísica', False, 'Realidad.')]),
        dict(q='El arjé es…', o=[('el principio del que procede todo', True, 'Presocráticos.'), ('un dios griego', False, 'No.'), ('una virtud', False, 'Areté.'), ('un tipo de mito', False, 'No.')]),
    ],
    trucos=['Asocia cada rama a una pregunta.', 'Mito = autoridad y tradición; logos = razones y crítica.', 'Cita a un autor con su idea clave.'],
    errores=['Decir que el mito es falso y el logos verdadero sin matices.', 'Confundir ética y moral sin explicar.', 'Pensar que la filosofía no sirve para nada práctico.'],
    videos=[('pxbD9PQlrnc','El paso del mito al logos','GusFai')],
    mas=r'''<p>Lee la «Apología de Sócrates» de Platón: es breve y cuenta el juicio que llevó a Sócrates a la muerte por su forma de filosofar.</p>''',
)
