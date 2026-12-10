from svgs import *
from ._fig import tabla


def figs():
    rows = [('Ibsen', 'Casa de muñecas (1879): Nora abandona su hogar', AC), ('Chéjov', 'El jardín de los cerezos: un mundo que se acaba', C2),
            ('Pirandello', 'Seis personajes en busca de autor: teatro dentro del teatro', C3), ('Brecht', 'teatro épico: distanciamiento, el público piensa', C4),
            ('Beckett', 'Esperando a Godot: teatro del absurdo', C5), ('Arthur Miller', 'La muerte de un viajante: el fracaso del sueño americano', C6)]
    f1 = tabla(rows, x2=120, size=12, label='Teatro moderno')
    rows2 = [('Un mundo feliz', 'Huxley, 1932: felicidad química y control', AC), ('1984', 'Orwell, 1949: vigilancia total y manipulación del lenguaje', C2),
             ('Fahrenheit 451', 'Bradbury, 1953: bomberos que queman libros', C3), ('El extranjero', 'Camus, 1942: el absurdo y la indiferencia', C4),
             ('Rasgo común', 'una sociedad que anula al individuo', C5), ('Hoy', 'distopías juveniles, series y videojuegos', C6)]
    f2 = tabla(rows2, x2=130, size=12, label='Distopía y existencialismo')
    return [('El teatro del siglo XX', f1, 'Del drama realista de Ibsen al absurdo de Beckett: el teatro cuestionó sus propias convenciones.'),
            ('Distopías', f2, 'La distopía imagina una sociedad futura terrible para advertir de los peligros del presente.')]


T = dict(
    n=11, id='siglo20', titulo='Teatro del siglo XX, existencialismo y distopías', bloque='Siglo XX', saberes=['B2', 'B4', 'D1'],
    objetivo='Conocer la renovación del teatro desde Ibsen y Chéjov hasta Brecht y Beckett, explicar el existencialismo y el absurdo, analizar las grandes distopías del siglo XX y relacionarlas con problemas y obras actuales.',
    flash=[
        'Ibsen (Casa de muñecas) y Chéjov abren el teatro moderno.',
        'Brecht: teatro épico, distanciamiento, el espectador como juez.',
        'Beckett: teatro del absurdo (Esperando a Godot).',
        'Existencialismo: Sartre, Camus (El extranjero); la libertad y el absurdo.',
        'Distopías: Un mundo feliz, 1984, Fahrenheit 451.',
    ],
    cero=[
        'En el siglo XX el teatro rompió muchas reglas: a veces no pasa casi nada en escena.',
        'Tras las guerras, muchos escritores se preguntaron qué sentido tiene la vida.',
        'Las distopías imaginan futuros terribles para hacernos pensar en el presente.',
    ],
    fondo=[
        ('Del drama realista a la vanguardia', r'''<p>El noruego <b>Henrik Ibsen</b> llevó al teatro los conflictos de la sociedad burguesa: en <b>Casa de muñecas</b> (1879), Nora descubre que su marido la trata como a una muñeca y decide marcharse para encontrarse a sí misma, un final que escandalizó a la época. El ruso <b>Chéjov</b> creó un teatro de atmósferas, de personajes que hablan sin comunicarse mientras su mundo se acaba (<i>El jardín de los cerezos</i>). El italiano <b>Pirandello</b> jugó con el <b>teatro dentro del teatro</b>: en <i>Seis personajes en busca de autor</i>, unos personajes interrumpen un ensayo exigiendo que se represente su drama.</p>'''),
        ('Brecht y Beckett', r'''<p><b>Bertolt Brecht</b> propuso el <b>teatro épico</b>: en lugar de que el público se identifique con los personajes y se emocione, busca el <b>distanciamiento</b> (carteles, canciones, actores que hablan al público) para que el espectador piense críticamente sobre la sociedad (<i>Madre Coraje y sus hijos</i>). El irlandés <b>Samuel Beckett</b> es la gran figura del <b>teatro del absurdo</b>: en <b>Esperando a Godot</b> (1953), dos vagabundos esperan junto a un árbol a alguien que nunca llega; hablan, discuten, juegan, y nada cambia. Es una imagen de la condición humana sin respuestas.</p>'''),
        ('Existencialismo y absurdo', r'''<p>Tras la Segunda Guerra Mundial, el <b>existencialismo</b> de <b>Sartre</b> y <b>Simone de Beauvoir</b> afirmó que el ser humano está «condenado a ser libre»: no hay una esencia previa y cada uno se define por sus actos. <b>Albert Camus</b> habló del <b>absurdo</b>, el choque entre nuestro deseo de sentido y un mundo que no lo ofrece. En <b>El extranjero</b> (1942), Meursault, un hombre indiferente a las convenciones, mata a un árabe en una playa de Argel y es juzgado más por no haber llorado en el entierro de su madre que por el crimen.</p>'''),
        ('Las distopías', r'''<p>La <b>distopía</b> imagina una sociedad futura que parece perfecta o está completamente controlada, para advertir de peligros del presente. En <b>Un mundo feliz</b> (1932), <b>Aldous Huxley</b> describe una sociedad donde las personas se fabrican en laboratorios y se mantienen felices con una droga y con entretenimiento. En <b>1984</b> (1949), <b>George Orwell</b> imagina un Estado que vigila todo, reescribe el pasado y reduce el idioma para impedir pensar. En <b>Fahrenheit 451</b> (1953), <b>Ray Bradbury</b> crea bomberos que queman libros. Estas obras inspiran hoy debates sobre la vigilancia digital, la desinformación y la atención.</p>
<div class="box trap"><b>Cuidado</b> Distopía no es lo mismo que ciencia ficción: puede no tener tecnología avanzada. Lo esencial es la sociedad opresiva y la advertencia.</div>'''),
    ],
    reel='lit1-t11-siglo20', sim=('distopias', 'Comparador de distopías', 'Elige una obra y descubre cómo controla a la gente su sociedad, quién se rebela y qué advierte. Después, responde al test.'),
    ejemplos=[
        dict(t='Distanciamiento', enun=r'''<p>Imagina un recurso de distanciamiento brechtiano para una obra sobre el cambio climático.</p>''',
             sol=r'''<p>Respuesta abierta. Por ejemplo: en mitad de una escena emotiva, un actor sale del personaje, muestra al público un gráfico de temperaturas y pregunta qué harían ellos. Rompe la ilusión y obliga a <b>pensar</b> en lugar de solo emocionarse.</p>'''),
        dict(t='Comparar distopías', enun=r'''<p>Compara el control social en 1984 y en Un mundo feliz.</p>''',
             sol=r'''<p>En <b>1984</b> el control se basa en el <b>miedo</b>: vigilancia, castigo, propaganda y manipulación del lenguaje. En <b>Un mundo feliz</b>, en el <b>placer</b>: la gente no se rebela porque está satisfecha y distraída. Se suele decir que Orwell temía que nos prohibieran los libros y Huxley que nadie quisiera leerlos.</p>'''),
        dict(t='Absurdo', enun=r'''<p>¿Por qué Esperando a Godot se considera teatro del absurdo?</p>''',
             sol=r'''<p>Porque no hay una trama que avance ni un desenlace: los personajes esperan a alguien que no llega, repiten acciones y conversaciones sin sentido aparente. La <b>forma</b> (circular, repetitiva) expresa la idea de una existencia sin un sentido claro, pero con humor y ternura.</p>'''),
    ],
    test=[
        dict(q='Casa de muñecas es de…', o=[
            ('Ibsen', True, '1879.'),
            ('Chéjov', False, 'No.'),
            ('Brecht', False, 'No.'),
            ('Beckett', False, 'No.')]),
        dict(q='El teatro épico de Brecht busca…', o=[
            ('Que el espectador piense críticamente', True, 'Distanciamiento.'),
            ('Que el espectador llore', False, 'Lo evita.'),
            ('Respetar las tres unidades', False, 'No.'),
            ('Narrar hazañas heroicas', False, 'No.')]),
        dict(q='En 1984 el control social se basa en…', o=[
            ('La vigilancia y el miedo', True, 'Orwell.'),
            ('El placer y las drogas', False, 'Eso es Un mundo feliz.'),
            ('Quemar libros', False, 'Eso es Fahrenheit 451.'),
            ('La magia', False, 'No.')]),
        dict(q='El extranjero es una novela de…', o=[
            ('Camus', True, '1942.'),
            ('Sartre', False, 'No.'),
            ('Kafka', False, 'No.'),
            ('Orwell', False, 'No.')]),
    ],
    trucos=['Ibsen y Chéjov = teatro moderno; Brecht = pensar; Beckett = absurdo.', 'Distopías: ¿cómo controla la sociedad?, ¿quién se rebela?, ¿qué advierte?', 'Relaciona cada distopía con un problema actual.'],
    errores=['Confundir distopía con utopía.', 'Pensar que el absurdo significa «sin sentido» como defecto: es una propuesta.', 'Atribuir Un mundo feliz a Orwell.'],
    videos=[('oWxBhOHon84', '¿Qué es el existencialismo?', 'Profesor Paolo Astorga')],
    mas=r'''<p>Lee una de las tres distopías y escribe un capítulo nuevo ambientado en tu ciudad en el año 2084. ¿Qué tecnología actual usarías para controlar a la población?</p>''',
)
