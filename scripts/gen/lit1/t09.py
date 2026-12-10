from svgs import *
from ._fig import tabla


def figs():
    rows = [('Metáfora', 'identifica dos realidades: «la ciudad es un mar de luces»', AC), ('Símil', 'compara con «como»: «brilla como un faro»', C2),
            ('Sinestesia', 'mezcla sentidos: «un color chillón», «un sonido dulce»', C3), ('Personificación', 'da rasgos humanos: «la noche respira»', C4),
            ('Anáfora', 'repite al principio de verso: «Ven… / Ven…»', C5), ('Antítesis', 'opone ideas: «hielo y fuego»', C6),
            ('Símbolo', 'una imagen con sentido amplio: el albatros = el poeta', AC), ('Verso libre', 'sin rima ni medida fija, con ritmo propio', C2)]
    f1 = tabla(rows, x2=120, size=12, label='Recursos de la poesía')
    rows2 = [('Baudelaire', 'Las flores del mal (1857): belleza y mal, ciudad moderna', AC), ('Verlaine', 'musicalidad, matices', C2),
             ('Rimbaud', 'visiones, el poeta vidente', C3), ('Mallarmé', 'poesía difícil, la página en blanco', C4),
             ('Walt Whitman', 'Hojas de hierba: verso libre, democracia, cuerpo', C5), ('Emily Dickinson', 'poemas breves sobre la muerte y la naturaleza', C6)]
    f2 = tabla(rows2, x2=130, size=12, label='Poesía moderna')
    return [('Recursos', f1, 'Los ejemplos son de la propia guía: sirven para reconocer cada recurso.'),
            ('Los fundadores de la poesía moderna', f2, 'La poesía moderna busca sugerir más que explicar, y abre camino al verso libre.')]


T = dict(
    n=9, id='poesia', titulo='Baudelaire, el simbolismo y la poesía moderna', bloque='Siglo XIX', saberes=['B3', 'C1'],
    objetivo='Explicar la renovación poética de la segunda mitad del XIX con Baudelaire, los simbolistas, Whitman y Dickinson, reconocer los recursos de la poesía moderna y comentar poemas atendiendo a la imagen, el símbolo y el ritmo.',
    flash=[
        'Baudelaire, Las flores del mal (1857): belleza en lo feo, la ciudad, el spleen.',
        'Simbolismo: sugerir con símbolos y música; Verlaine, Rimbaud, Mallarmé.',
        'Poetas malditos: vida al margen de la sociedad burguesa.',
        'Whitman: verso libre, canto al yo y a la democracia.',
        'Dickinson: poemas breves, guiones, imágenes sorprendentes.',
    ],
    cero=[
        'A mediados del XIX la poesía cambió para siempre.',
        'Los poetas empezaron a escribir sobre la ciudad, el aburrimiento y lo feo.',
        'Apareció el verso libre: poemas sin rima ni medida fija.',
    ],
    fondo=[
        ('Baudelaire', r'''<p><b>Charles Baudelaire</b> publicó en 1857 <b>Las flores del mal</b>, juzgado por inmoral. Su poesía une el rigor formal (sonetos, rima) con temas nuevos: la <b>ciudad moderna</b> (París, sus multitudes, sus marginados), el <b>spleen</b> (un tedio profundo y angustioso), el deseo, la muerte y la búsqueda de la belleza incluso en lo repugnante. En <i>El albatros</i>, el ave majestuosa en el cielo y torpe en la cubierta del barco es un <b>símbolo</b> del poeta, incomprendido entre la gente. En <i>Correspondencias</i> propone que los perfumes, los colores y los sonidos se responden: base de la <b>sinestesia</b> simbolista.</p>'''),
        ('El simbolismo', r'''<p>Los <b>simbolistas</b> quisieron <b>sugerir</b> en lugar de nombrar, mediante símbolos y una gran <b>musicalidad</b>. <b>Verlaine</b> pidió «la música ante todo» y los matices. <b>Rimbaud</b>, que escribió toda su obra antes de los veinte años, quiso ser un poeta «vidente» que alcanza lo desconocido mediante el desorden de los sentidos (<i>Una temporada en el infierno</i>). <b>Mallarmé</b> llevó la poesía a una gran dificultad y experimentó con la disposición de las palabras en la página. A estos autores se les llamó <b>poetas malditos</b>. El simbolismo influyó en el modernismo hispánico (Rubén Darío) y en toda la poesía del siglo XX.</p>'''),
        ('Whitman y Dickinson', r'''<p>En Estados Unidos, <b>Walt Whitman</b> publicó <b>Hojas de hierba</b> (1855), que amplió durante toda su vida: un canto al <b>yo</b> que se identifica con todos, a la democracia, al cuerpo y a la naturaleza, en <b>verso libre</b> de largas líneas y enumeraciones. <b>Emily Dickinson</b>, casi desconocida en vida, escribió cerca de 1800 poemas breves, con rimas imperfectas, guiones y mayúsculas inesperadas, sobre la muerte, la naturaleza, la fe y la intimidad.</p>
<div class="box trap"><b>Cuidado</b> Verso libre no significa prosa cortada en líneas: tiene ritmo, repeticiones y pausas pensadas.</div>'''),
        ('Cómo comentar un poema', r'''<p>1) <b>Tema</b>: de qué trata, en una frase. 2) <b>Estructura</b>: partes y progresión. 3) <b>Forma</b>: tipo de verso, estrofa, rima o verso libre. 4) <b>Recursos</b>: imágenes, metáforas, símbolos, sonidos; explica qué efecto producen. 5) <b>Contexto</b>: relación con el autor y el movimiento. 6) <b>Valoración</b> personal razonada. No hagas una lista de figuras: explica para qué sirve cada una.</p>'''),
    ],
    reel='lit1-t9-poesia', sim=('figuras', 'Cazador de figuras', 'Lee cada verso escrito para el ejercicio y decide qué recurso destaca: metáfora, símil, sinestesia, personificación, anáfora o antítesis.'),
    ejemplos=[
        dict(t='Símbolo', enun=r'''<p>Explica el símbolo del albatros en Baudelaire.</p>''',
             sol=r'''<p>El albatros, «rey del cielo», es torpe y ridículo cuando los marineros lo capturan y lo dejan en cubierta: sus grandes alas le impiden caminar. Representa al <b>poeta</b>: grande en el mundo de la imaginación, incomprendido y objeto de burla en la sociedad práctica. Es un ejemplo de <b>símbolo</b>: una imagen concreta con un sentido amplio.</p>'''),
        dict(t='Sinestesia', enun=r'''<p>Inventa dos sinestesias y explica su efecto.</p>''',
             sol=r'''<p>Respuesta abierta. Por ejemplo: «un silencio azul» (oído + vista) y «una voz áspera» (oído + tacto). Mezclar sentidos produce impresiones más intensas y sugiere relaciones ocultas entre las sensaciones, como proponía Baudelaire en <i>Correspondencias</i>.</p>'''),
        dict(t='Verso libre', enun=r'''<p>¿Qué aporta el verso libre de Whitman?</p>''',
             sol=r'''<p>Libertad para seguir el <b>ritmo del pensamiento</b> y de la respiración, con versos largos, <b>enumeraciones</b> y <b>anáforas</b> que crean un tono de canto. Encaja con su tema: un yo abierto que abraza la multitud y la democracia, sin las restricciones de la métrica europea.</p>'''),
    ],
    test=[
        dict(q='Las flores del mal es de…', o=[
            ('Baudelaire', True, '1857.'),
            ('Rimbaud', False, 'Escribió Una temporada en el infierno.'),
            ('Whitman', False, 'Escribió Hojas de hierba.'),
            ('Verlaine', False, 'No.')]),
        dict(q='El simbolismo pretende…', o=[
            ('Sugerir mediante símbolos y música', True, 'Más que explicar.'),
            ('Describir con objetividad', False, 'Eso es el Realismo.'),
            ('Seguir las tres unidades', False, 'No.'),
            ('Narrar hazañas', False, 'No.')]),
        dict(q='«Un silencio azul» es…', o=[
            ('Una sinestesia', True, 'Mezcla oído y vista.'),
            ('Una anáfora', False, 'No hay repetición.'),
            ('Un símil', False, 'No hay «como».'),
            ('Una antítesis', False, 'No hay oposición.')]),
        dict(q='Whitman es conocido por…', o=[
            ('El verso libre', True, 'Hojas de hierba.'),
            ('El soneto', False, 'No.'),
            ('La tragedia', False, 'No.'),
            ('La novela realista', False, 'No.')]),
    ],
    trucos=['Recurso + efecto: nunca uno sin el otro en un comentario.', 'Baudelaire = ciudad + spleen + belleza del mal.', 'Simbolismo = música + sugerencia.'],
    errores=['Hacer listas de figuras sin explicar su sentido.', 'Confundir símbolo con metáfora aislada.', 'Pensar que el verso libre no tiene ritmo.'],
    videos=[('K0zSdXt7Fig', 'Poesía moderna: Charles Baudelaire', 'TV BUAP')],
    mas=r'''<p>Escribe un poema en verso libre sobre un lugar de tu ciudad (el puerto de Cartagena, el río Segura, una plaza) usando al menos una sinestesia, una anáfora y un símbolo.</p>''',
)
