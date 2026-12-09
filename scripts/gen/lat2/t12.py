from svgs import *
from ._fig import tabla


def figs():
    rows = [('Júpiter (Zeus)', 'rey de los dioses: rayo, águila', AC), ('Juno (Hera)', 'esposa de Júpiter, matrimonio: pavo real', C5), ('Minerva (Atenea)', 'sabiduría, artes, guerra: lechuza', C2),
            ('Apolo', 'luz, música, poesía: lira, laurel', C4), ('Diana (Ártemis)', 'caza, luna: arco', C6), ('Venus (Afrodita)', 'amor y belleza: madre de Eneas', C5),
            ('Marte (Ares)', 'guerra: padre de Rómulo y Remo', C4), ('Mercurio (Hermes)', 'mensajero: sandalias aladas', C3), ('Neptuno (Poseidón)', 'mar: tridente', AC),
            ('Vulcano (Hefesto)', 'fuego, fragua', MU), ('Ceres (Deméter)', 'agricultura', C6), ('Baco (Dioniso)', 'vino, teatro', C3)]
    f1 = tabla(rows, x2=160, size=12, label='Los dioses olímpicos (nombre latino y griego)')
    rows = [('Aracne', 'tejedora que desafía a Minerva → araña', AC), ('Apolo y Dafne', 'la ninfa huye y se convierte en laurel', C6), ('Faetón', 'conduce el carro del Sol y cae fulminado', C4),
            ('Dédalo e Ícaro', 'alas de cera; Ícaro vuela cerca del Sol', C2), ('Orfeo y Eurídice', 'baja al Hades; mira atrás y la pierde', C3), ('Píramo y Tisbe', 'amantes de Babilonia; la morera roja', C5),
            ('Narciso y Eco', 'se enamora de su reflejo → flor', C6), ('La Vía Láctea', 'leche de Juno derramada al amamantar a Hércules', AC), ('Eneas', 'huye de Troya con Anquises y Ascanio', C4)]
    f2 = tabla(rows, x2=150, size=12, label='Mitos frecuentes en la PAU')
    return [('El panteón', f1, 'Los romanos identificaron sus dioses con los griegos y adoptaron sus mitos.'),
            ('Mitos para identificar', f2, 'La PAU de Murcia pide identificar y explicar un mito, a menudo a partir de un texto o una imagen.')]


T = dict(
    n=12, id='mitos', titulo='Mitología clásica y legado de Roma', bloque='Antigüedad y legado', saberes=['D1', 'E1', 'C1'],
    objetivo='Identificar y explicar los principales mitos grecolatinos, especialmente los de las Metamorfosis de Ovidio y la Eneida, reconocer su pervivencia en el arte y la literatura, y valorar el legado romano en Hispania y en Carthago Nova.',
    flash=[
        'Dioses olímpicos con nombre latino y griego: Júpiter-Zeus, Juno-Hera, Minerva-Atenea, Venus-Afrodita, Marte-Ares…',
        'Mitos de Ovidio: Aracne, Apolo y Dafne, Faetón, Dédalo e Ícaro, Orfeo y Eurídice, Píramo y Tisbe, Narciso.',
        'Mitos de Roma: Eneas, Rómulo y Remo (753 a. C.), el rapto de las sabinas.',
        'Pervivencia: Velázquez (Las hilanderas, la fábula de Aracne), Bernini (Apolo y Dafne), Tiziano, Rubens, Garcilaso.',
        'Para explicar un mito: identificar personajes, contar la historia, explicar su sentido y citar una obra que lo recree.',
    ],
    cero=[
        'Los mitos son relatos que explicaban el origen del mundo, de la naturaleza y de las costumbres.',
        'Muchas palabras vienen de mitos: «narcisista», «eco», «pánico», «mentor», «odisea».',
        'Los grandes pintores del Prado pintaron mitos: ir al museo es como leer a Ovidio.',
    ],
    fondo=[
        ('Dioses y héroes', r'''<p>Los romanos tenían divinidades propias (Jano, los Lares y Penates) pero identificaron a sus grandes dioses con los <b>olímpicos</b> griegos: <b>Júpiter</b> (Zeus), <b>Juno</b> (Hera), <b>Minerva</b> (Atenea), <b>Apolo</b>, <b>Diana</b> (Ártemis), <b>Venus</b> (Afrodita), <b>Marte</b> (Ares), <b>Mercurio</b> (Hermes), <b>Neptuno</b> (Poseidón), <b>Vulcano</b> (Hefesto), <b>Ceres</b> (Deméter), <b>Baco</b> (Dioniso), <b>Plutón</b> (Hades). Cada uno tiene <b>atributos</b> que permiten reconocerlo en el arte. Los <b>héroes</b> son hijos de un dios y un mortal: <b>Hércules</b> (doce trabajos), Perseo, Teseo, Aquiles, Ulises y <b>Eneas</b>, hijo de Venus y del troyano Anquises.</p>'''),
        ('Mitos de las Metamorfosis', r'''<p><b>Aracne</b>: hábil tejedora lidia que presume de superar a Minerva; la diosa, disfrazada de anciana, la reta; Aracne teje los engaños amorosos de los dioses con un tapiz perfecto; Minerva, furiosa, rompe la tela, y Aracne, desesperada, intenta ahorcarse: la diosa la convierte en <b>araña</b> para que teja eternamente. <b>Apolo y Dafne</b>: herido por la flecha de Cupido, Apolo persigue a la ninfa, que pide ayuda a su padre y se transforma en <b>laurel</b>. <b>Faetón</b>, hijo del Sol, conduce su carro, pierde el control y Júpiter lo fulmina. <b>Dédalo e Ícaro</b> escapan de Creta con alas de plumas y cera; Ícaro se acerca demasiado al Sol y cae al mar. <b>Píramo y Tisbe</b>: amantes que se suicidan por un malentendido; sus sangres tiñen las moras. <b>Orfeo</b> baja a los infiernos por Eurídice y la pierde por mirar atrás. <b>Narciso</b> se enamora de su reflejo y la ninfa <b>Eco</b> se consume de amor por él.</p>'''),
        ('Mitos de Roma y otros relatos', r'''<p><b>Eneas</b> huye de Troya en llamas con su padre Anquises a hombros, su hijo Ascanio y los Penates; tras muchos viajes llega al Lacio. Sus descendientes <b>Rómulo y Remo</b>, hijos de Marte y de Rea Silvia, son abandonados en el Tíber, amamantados por una loba y criados por el pastor Fáustulo; Rómulo funda Roma en el 753 a. C. y mata a su hermano. Para poblar la ciudad, los romanos raptan a las <b>sabinas</b>. La <b>Vía Láctea</b>: según una versión del mito, Júpiter acercó al niño Hércules, hijo suyo y de una mortal, al pecho de Juno dormida para que se hiciera inmortal; al despertar, la diosa lo apartó y la leche derramada formó la Vía Láctea (Rubens y Tintoretto la pintaron).</p>'''),
        ('Pervivencia y legado', r'''<p>Los mitos inspiran el arte: Velázquez pintó <i>Las hilanderas</i> (<i>La fábula de Aracne</i>) y <i>La fragua de Vulcano</i>; Bernini esculpió <i>Apolo y Dafne</i>; Botticelli, <i>El nacimiento de Venus</i>; Tiziano, las «poesías» mitológicas para Felipe II; Rubens, <i>El nacimiento de la Vía Láctea</i>. En literatura, Garcilaso (soneto XIII, Apolo y Dafne), Shakespeare, Góngora (<i>Fábula de Polifemo y Galatea</i>). <b>Legado de Roma en Hispania</b>: la lengua, el derecho, las ciudades y vías, los acueductos y teatros. En <b>Carthago Nova</b>: el Teatro Romano, el Foro, el barrio del Molinete, la Casa de la Fortuna, la muralla púnica y las minas de plata. Explicar un mito en la PAU: 1) identificación (personajes y fuente: Ovidio, Virgilio); 2) relato; 3) sentido (castigo de la soberbia o <i>hybris</i>, origen de algo, amor); 4) pervivencia.</p>
<div class="box trap"><b>Cuidado</b> En la PAU no basta con contar la historia: identifica a los personajes, su fuente y una obra posterior que lo recree.</div>'''),
    ],
    reel='l-t12-mitos', sim=('mitos', 'Explorador de mitos', 'Elige un mito: verás sus personajes, la historia resumida, su sentido, la fuente latina y una obra de arte o literaria que lo recrea.'),
    ejemplos=[
        dict(t='Aracne', enun=r'''<p>Identifica y explica el mito: «Una joven tejedora, orgullosa de su arte, se atrevió a desafiar a una diosa y acabó colgando de un hilo».</p>''',
             sol=r'''<p><b>Mito de Aracne</b> (Ovidio, <i>Metamorfosis</i>, libro VI). Aracne, joven de Lidia, presume de tejer mejor que <b>Minerva</b>. La diosa, disfrazada de anciana, la aconseja; ante su insolencia, se descubre y acepta el reto. Minerva teje su victoria sobre Neptuno y los castigos a los mortales soberbios; Aracne, los engaños amorosos de los dioses, con un tapiz perfecto. Minerva rompe la tela y la golpea; Aracne intenta ahorcarse y la diosa la convierte en <b>araña</b>. <b>Sentido</b>: castigo de la soberbia (<i>hybris</i>) frente a los dioses; explicación del origen de la araña. <b>Pervivencia</b>: <i>Las hilanderas</i> de Velázquez (Museo del Prado), que representa el mito al fondo del cuadro.</p>'''),
        dict(t='Eneas', enun=r'''<p>Explica la huida de Eneas de Troya y su significado para Roma.</p>''',
             sol=r'''<p>Según el libro II de la <i>Eneida</i> de Virgilio, en la noche de la caída de Troya, Eneas, hijo de Venus y Anquises, recibe la orden de huir. Carga a su anciano padre <b>Anquises</b> a hombros, que lleva los <b>Penates</b> (dioses del hogar), y lleva de la mano a su hijo <b>Ascanio (Iulo)</b>; su esposa Creúsa se pierde en la huida. Tras siete años de viajes llega al Lacio. <b>Significado</b>: modelo de la <i>pietas</i> romana (deber hacia los dioses, la familia y la patria); origen divino del pueblo romano y de la familia Julia de César y Augusto. <b>Pervivencia</b>: Bernini, <i>Eneas, Anquises y Ascanio</i> (Galería Borghese).</p>'''),
        dict(t='Vía Láctea', enun=r'''<p>Explica el mito del origen de la Vía Láctea.</p>''',
             sol=r'''<p>Hércules (Heracles) era hijo de Júpiter y de la mortal Alcmena. Según una versión del mito, Júpiter quiso que fuera inmortal y lo acercó al pecho de <b>Juno</b> mientras dormía; al despertar, la diosa, que odiaba al niño, lo apartó bruscamente y la <b>leche</b> que se derramó por el cielo formó la <b>Vía Láctea</b> (de <i>lac, lactis</i>, «leche»; en griego <i>galaxias</i>, de <i>gala</i>, leche). Explica el origen de un fenómeno natural y del nombre «galaxia». Pervivencia: <i>El nacimiento de la Vía Láctea</i> de Rubens (Museo del Prado) y el cuadro de Tintoretto en Londres.</p>'''),
    ],
    test=[
        dict(q='Aracne fue convertida en araña por…', o=[
            ('Minerva', True, 'Atenea en Grecia.'),
            ('Juno', False, 'No.'),
            ('Venus', False, 'No.'),
            ('Diana', False, 'No.')]),
        dict(q='Las hilanderas de Velázquez representa el mito de…', o=[
            ('Aracne', True, 'Al fondo, el tapiz.'),
            ('Dafne', False, 'No.'),
            ('Ícaro', False, 'No.'),
            ('Eneas', False, 'No.')]),
        dict(q='Dafne se convierte en…', o=[
            ('Laurel', True, 'Árbol de Apolo.'),
            ('Ciprés', False, 'Es Cipariso.'),
            ('Flor', False, 'Es Narciso.'),
            ('Araña', False, 'Es Aracne.')]),
        dict(q='Eneas lleva a hombros a…', o=[
            ('Su padre Anquises', True, 'Pietas.'),
            ('Su hijo Ascanio', False, 'Lo lleva de la mano.'),
            ('Príamo', False, 'No.'),
            ('Rómulo', False, 'No.')]),
    ],
    trucos=['Esquema fijo para el mito: identificación, relato, sentido, pervivencia.', 'Aprende 2 atributos de cada dios para reconocerlo en las imágenes.', 'Une el mito con un cuadro del Prado: lo recordarás mejor.'],
    errores=['Mezclar los nombres griegos y latinos en la misma respuesta sin aclararlo.', 'Contar el mito sin explicar su sentido.', 'Confundir a Dédalo (el padre) con Ícaro (el hijo).'],
    videos=[('MVjmuJZeRAk', 'Las Metamorfosis de Ovidio: resumen del libro 2 (Faetón, Júpiter y Europa)', 'Rashid Abdala'), ('dhxhVB-6emg', 'El mito de Apolo y Dafne (Metamorfosis de Ovidio)', 'Nicolás Díaz')],
    mas=r'''<p>Busca en la <a href="https://www.museodelprado.es/coleccion/obras-de-arte" rel="noopener" target="_blank">colección del Museo del Prado</a> <i>Las hilanderas</i> y <i>El nacimiento de la Vía Láctea</i>. Explica qué momento de cada mito representan.</p>''',
)
