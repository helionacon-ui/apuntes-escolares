from svgs import *
from ._fig import tabla


def figs():
    rows = [('Pedro Salinas', 'poesía amorosa: La voz a ti debida', AC), ('Jorge Guillén', 'Cántico: celebración del mundo', C2), ('Gerardo Diego', 'creacionismo y tradición', C3),
            ('Federico García Lorca', 'Romancero gitano, Poeta en Nueva York, teatro', C4), ('Rafael Alberti', 'Marinero en tierra, Sobre los ángeles', C5),
            ('Vicente Aleixandre', 'surrealismo; Nobel 1977', C6), ('Luis Cernuda', 'deseo frente a realidad', MU), ('Dámaso Alonso', 'crítico y poeta', FG)]
    f1 = tabla(rows, x2=170, size=12, label='Poetas de la Generación del 27')
    rows2 = [('Hasta 1927', 'poesía pura, vanguardia y tradición popular', AC), ('1927-1936', 'surrealismo y rehumanización', C2),
             ('Tras la guerra', 'exilio (Alberti, Cernuda, Salinas…), muerte (Lorca) o España', C4), ('Las Sinsombrero', 'Concha Méndez, Maruja Mallo, Ernestina de Champourcín…', C5)]
    f2 = tabla(rows2, x2=130, size=12, label='Etapas y voces olvidadas')
    return [('Los poetas', f1, 'Un grupo de amigos que unió tradición y vanguardia.'),
            ('Etapas', f2, 'La Guerra Civil rompió el grupo; las autoras fueron olvidadas durante décadas.')]


T = dict(
    n=11, id='g27', titulo='La Generación del 27 y Miguel Hernández', bloque='Educación literaria', saberes=['C4', 'C1'],
    objetivo='Conocer la Generación del 27 y sus etapas, reconocer la unión de tradición y vanguardia, leer a Lorca y Miguel Hernández y medir y comentar versos.',
    flash=[
        '1927: homenaje a Góngora en el tercer centenario de su muerte.',
        'Equilibrio entre tradición (romance, canción) y vanguardia (metáfora audaz).',
        'Lorca: Romancero gitano, Poeta en Nueva York; teatro: Bodas de sangre, La casa de Bernarda Alba.',
        'Miguel Hernández (Orihuela, 1910-1942): Perito en lunas, El rayo que no cesa, Viento del pueblo, Cancionero y romancero de ausencias.',
        'Las Sinsombrero: las autoras y artistas del 27 olvidadas.',
    ],
    cero=[
        'En los años 20 un grupo de jóvenes poetas se hizo amigo en Madrid.',
        'Mezclaron la poesía popular de siempre con las imágenes más modernas.',
        'La Guerra Civil los dispersó: unos murieron, otros se exiliaron.',
    ],
    fondo=[
        ('El grupo', r'''<p>Toma su nombre del homenaje a Góngora de 1927. Muchos se conocieron en la Residencia de Estudiantes. Admiran a Juan Ramón Jiménez y a la vez rescatan la lírica tradicional. Su poesía evoluciona de la <b>poesía pura</b> y las vanguardias a una poesía más humana y comprometida, con influencia del surrealismo.</p>'''),
        ('Federico García Lorca', r'''<p>Granadino (1898-1936), une lo popular andaluz con imágenes deslumbrantes. En el <i>Romancero gitano</i> los gitanos encarnan la libertad frente a la Guardia Civil; los símbolos de la luna, el caballo y el agua anuncian la muerte. <i>Poeta en Nueva York</i> grita contra la deshumanización. En teatro, <i>Bodas de sangre</i>, <i>Yerma</i> y <i>La casa de Bernarda Alba</i> muestran el deseo de libertad frente a la represión. Fue asesinado al comienzo de la Guerra Civil.</p>'''),
        ('Miguel Hernández', r'''<p>Nacido en Orihuela, muy cerca de la Región de Murcia, pastor de cabras en su juventud y poeta autodidacta. Su obra recorre el gongorismo de <i>Perito en lunas</i>, los sonetos amorosos de <i>El rayo que no cesa</i>, la poesía de guerra de <i>Viento del pueblo</i> y el dolor íntimo del <i>Cancionero y romancero de ausencias</i>, escrito en la cárcel, donde murió en 1942. Sus tres grandes temas son la <b>vida</b>, el <b>amor</b> y la <b>muerte</b>.</p>
<div class="box trap"><b>Cuidado</b> Al medir versos, recuerda la sinalefa y el ajuste final: aguda +1, esdrújula −1.</div>'''),
    ],
    reel='l4-t11-g27', sim=('metrica', 'Medidor de versos', 'Escribe un verso o elige uno de autores clásicos: verás las sílabas, las sinalefas, el ajuste por la última palabra y el nombre del verso.'),
    ejemplos=[
        dict(t='Tradición y vanguardia', enun='¿Por qué se dice que el Romancero gitano une tradición y vanguardia?',
             sol='<p>Usa la forma del romance tradicional (octosílabos con rima asonante en los pares) pero con metáforas sorprendentes y modernas.</p><p class="sol-ok">Forma popular + imágenes vanguardistas.</p>'),
        dict(t='Etapas', enun='Ordena las obras de Miguel Hernández: Viento del pueblo, Perito en lunas, Cancionero y romancero de ausencias, El rayo que no cesa.',
             sol='<p>Perito en lunas (1933), El rayo que no cesa (1936), Viento del pueblo (1937), Cancionero y romancero de ausencias (1938-1941).</p><p class="sol-ok">De la imitación de Góngora al dolor desnudo de la cárcel.</p>'),
        dict(t='Métrica', enun='¿Cómo es un romance?',
             sol='<p>Serie indefinida de versos octosílabos con rima asonante en los pares y los impares libres.</p><p class="sol-ok">8 sílabas, asonancia en los pares.</p>'),
    ],
    test=[
        dict(q='La Generación del 27 toma su nombre de…', o=[
            ('un homenaje a Góngora', True, 'Tercer centenario de su muerte.'),
            ('la fecha de la Guerra Civil', False, 'Fue en 1936.'),
            ('el nacimiento de Lorca', False, 'Nació en 1898.'),
            ('una revista de Murcia', False, 'Aunque en Murcia se publicó la revista Verso y Prosa, no viene de ahí.')]),
        dict(q='Miguel Hernández nació en…', o=[
            ('Orihuela', True, 'En la Vega Baja del Segura.'),
            ('Granada', False, 'Es la ciudad de Lorca.'),
            ('Sevilla', False, 'Es la de Cernuda y Aleixandre.'),
            ('Cádiz', False, 'Es la provincia de Alberti.')]),
        dict(q='La casa de Bernarda Alba es…', o=[
            ('una obra de teatro de Lorca', True, 'Escrita en 1936.'),
            ('un poemario de Alberti', False, 'No.'),
            ('una novela de Cernuda', False, 'No.'),
            ('un libro de Miguel Hernández', False, 'No.')]),
        dict(q='Las Sinsombrero son…', o=[
            ('autoras y artistas del 27 olvidadas', True, 'Recuperadas en los últimos años.'),
            ('un grupo de músicos', False, 'No.'),
            ('las protagonistas de Bernarda Alba', False, 'No.'),
            ('poetas del Romanticismo', False, 'No.')]),
    ],
    trucos=['Asocia: Lorca-luna y muerte; Hernández-vida, amor y muerte.', 'Mide en voz alta y con los dedos.', 'Busca la combinación de lo popular y lo culto.'],
    errores=['Olvidar la sinalefa al medir.', 'Poner a Miguel Hernández como «poeta del 98».', 'Dejar fuera a las autoras.'],
    videos=[('-DyiE6N8AIw', 'Generación del 27: autores, características, temas y etapas', 'Óscar Cortina, profe de Lengua')],
    mas=r'''<p>La revista <i>Verso y Prosa</i> se publicó en Murcia en 1927-1928, impulsada por Jorge Guillén y Juan Guerrero Ruiz, y en ella colaboraron poetas del 27. Busca información sobre ella en la web de la Biblioteca Regional.</p>''',
)
