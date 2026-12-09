from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Infierno', ['9 círculos:', 'castigo'], AC), ('Purgatorio', ['montaña:', 'purificación'], C3), ('Paraíso', ['9 cielos:', 'visión de Dios'], C6)],
               label='La Divina Comedia', bw=124, gap=30, h=66, size=11.5)
    rows = [('Las mil y una noches', 'Sherezade cuenta historias para salvar su vida', AC), ('Decamerón', 'Boccaccio: 10 jóvenes huyen de la peste y cuentan 100 relatos', C2),
            ('Cuentos de Canterbury', 'Chaucer: peregrinos que compiten contando historias', C3), ('El conde Lucanor', 'don Juan Manuel: un consejero responde con ejemplos', C4),
            ('Función del marco', 'une relatos distintos y da sentido al conjunto', C5), ('Pervivencia', 'series de episodios y películas de historias cruzadas', C6)]
    f2 = tabla(rows, x2=168, size=12, label='Relatos enmarcados')
    return [('Estructura de la Divina Comedia', f1, 'Dante viaja guiado por Virgilio por el Infierno y el Purgatorio, y por Beatriz en el Paraíso.'),
            ('Relatos enmarcados', f2, 'Una historia principal (el marco) sirve para encadenar muchas historias contadas por personajes.')]


T = dict(
    n=3, id='medieval', titulo='La Edad Media: épica, amor cortés, Dante y los relatos enmarcados', bloque='Edad Media', saberes=['B1', 'B4', 'B5'],
    objetivo='Situar la literatura medieval en su contexto, reconocer la épica medieval y el amor cortés, conocer la estructura y el sentido de la Divina Comedia y analizar el relato enmarcado en Las mil y una noches, el Decamerón y los Cuentos de Canterbury.',
    flash=[
        'Épica medieval: Cantar de Roldán, Cantar de los nibelungos, Beowulf.',
        'Amor cortés: el caballero sirve a una dama idealizada; trovadores provenzales.',
        'Novela artúrica: Chrétien de Troyes, el Grial, Lancelot.',
        'Dante, Divina Comedia: Infierno, Purgatorio y Paraíso.',
        'Relatos enmarcados: Las mil y una noches, Decamerón, Cuentos de Canterbury.',
    ],
    cero=[
        'La Edad Media duró unos mil años y produjo historias de caballeros, viajes y fantasmas.',
        'Las lenguas que hablamos hoy empezaron a escribirse entonces.',
        'Muchas sagas de fantasía actuales se inspiran en ella.',
    ],
    fondo=[
        ('Épica y caballería', r'''<p>Junto a la literatura en latín, en la Edad Media nacen las literaturas en <b>lenguas vernáculas</b>. Los <b>cantares de gesta</b> celebran héroes guerreros: el <b>Cantar de Roldán</b> (Francia) narra la muerte de Roldán en Roncesvalles; el <b>Cantar de los nibelungos</b> (Alemania), una historia de traición y venganza; <b>Beowulf</b> (Inglaterra), la lucha contra el monstruo Grendel. Más tarde, la <b>novela de caballerías</b> en verso y prosa desarrolla la <b>materia de Bretaña</b>: el rey Arturo, la Mesa Redonda, Lancelot, Perceval y la búsqueda del <b>Grial</b>, con autores como <b>Chrétien de Troyes</b>.</p>'''),
        ('El amor cortés', r'''<p>Los <b>trovadores</b> provenzales de los siglos XII y XIII crearon una lírica refinada basada en el <b>amor cortés</b>: el poeta se presenta como vasallo de una dama casada e inaccesible, a la que sirve con fidelidad y sufrimiento; el amor ennoblece a quien lo siente. Este modelo influyó en toda la poesía europea, desde Dante y Petrarca hasta nuestra lírica de cancionero, y en historias como la de Tristán e Isolda.</p>'''),
        ('Dante y la Divina Comedia', r'''<p><b>Dante Alighieri</b> (Florencia, 1265-1321) escribió en italiano la <b>Comedia</b> (más tarde llamada Divina), un viaje alegórico por el más allá. Perdido en una «selva oscura», Dante es guiado por el poeta <b>Virgilio</b> a través del <b>Infierno</b> (nueve círculos donde los pecadores sufren castigos que reflejan su culpa, como Paolo y Francesca, arrastrados por un viento eterno) y del <b>Purgatorio</b>; en el <b>Paraíso</b> lo guía <b>Beatriz</b>, la mujer amada idealizada. Tiene cien cantos en tercetos encadenados. Mezcla teología, política y personajes reales de su tiempo.</p>'''),
        ('Los relatos enmarcados', r'''<p>El <b>relato enmarcado</b> une muchas historias dentro de una historia principal. En <b>Las mil y una noches</b>, de origen persa, indio y árabe, Sherezade cuenta cada noche un cuento al sultán y lo interrumpe para que no la mate al amanecer. En el <b>Decamerón</b> (h. 1350), <b>Boccaccio</b> reúne a diez jóvenes que huyen de la peste de Florencia y cuentan cien relatos de amor, ingenio y engaño, con un realismo nuevo. En los <b>Cuentos de Canterbury</b>, <b>Chaucer</b> hace que un grupo de peregrinos de todas las clases sociales compita contando historias: un retrato vivo de la Inglaterra del siglo XIV.</p>
<div class="box trap"><b>Cuidado</b> El Decamerón no es una obra religiosa ni moralizante: celebra la inteligencia y el placer de vivir frente a la muerte.</div>'''),
    ],
    reel='lit1-t3-medieval', sim=('marco', 'El arte del marco', 'Explora cuatro grandes colecciones de relatos: quién narra, por qué y qué tipo de historias se cuentan. Luego responde al test.'),
    ejemplos=[
        dict(t='Función del marco', enun=r'''<p>¿Qué función tiene el marco en Las mil y una noches?</p>''',
             sol=r'''<p>Es una cuestión de <b>vida o muerte</b>: Sherezade sobrevive mientras el sultán quiera saber cómo sigue la historia. El marco demuestra el poder de la narración (contar salva) y justifica que las historias se interrumpan y se encadenen.</p>'''),
        dict(t='Alegoría', enun=r'''<p>¿Qué representa el viaje de Dante?</p>''',
             sol=r'''<p>El camino del alma desde el pecado (selva oscura) hasta la salvación. <b>Virgilio</b> representa la razón humana, que puede guiar hasta cierto punto; <b>Beatriz</b>, la fe o la gracia divina, necesaria para llegar a Dios. Es una <b>alegoría</b>: cada elemento tiene un sentido moral.</p>'''),
        dict(t='Comparar', enun=r'''<p>Compara el marco del Decamerón y el de los Cuentos de Canterbury.</p>''',
             sol=r'''<p>En el <b>Decamerón</b>, los narradores son jóvenes de la misma clase social, en un jardín, huyendo de la <b>peste</b>; el tono es elegante. En <b>Canterbury</b>, los narradores son peregrinos de todas las clases (un caballero, un molinero, una viuda…) y cada uno cuenta según su carácter; el resultado es un mosaico social.</p>'''),
    ],
    test=[
        dict(q='En la Divina Comedia, Dante es guiado por el Infierno por…', o=[
            ('Virgilio', True, 'Símbolo de la razón.'),
            ('Beatriz', False, 'Lo guía en el Paraíso.'),
            ('Homero', False, 'No.'),
            ('Petrarca', False, 'No.')]),
        dict(q='El Decamerón se sitúa durante…', o=[
            ('La peste de Florencia', True, 'Hacia 1348.'),
            ('Una peregrinación', False, 'Eso es Canterbury.'),
            ('La guerra de Troya', False, 'No.'),
            ('Las Cruzadas', False, 'No.')]),
        dict(q='El amor cortés presenta a la dama como…', o=[
            ('Una señora idealizada a la que se sirve', True, 'Como un vasallo.'),
            ('Una compañera en igualdad', False, 'No.'),
            ('Una heroína guerrera', False, 'No.'),
            ('Una figura cómica', False, 'No.')]),
        dict(q='Sherezade cuenta historias para…', o=[
            ('Salvar su vida', True, 'Cada noche aplaza su muerte.'),
            ('Ganar un concurso', False, 'Eso es Canterbury.'),
            ('Huir de la peste', False, 'Eso es el Decamerón.'),
            ('Enseñar a un príncipe', False, 'Eso es más bien El conde Lucanor.')]),
    ],
    trucos=['Dante: 3 partes, 100 cantos, 2 guías.', 'Marco: pregunta siempre quién narra, a quién y por qué.', 'Une cada obra a un país: Roldán (Francia), Nibelungos (Alemania), Beowulf (Inglaterra).'],
    errores=['Llamar «divina» a la Comedia por ser religiosa: el adjetivo lo añadió la posteridad como elogio.', 'Confundir Boccaccio con Petrarca.', 'Pensar que la Edad Media no tuvo humor.'],
    videos=[('JNjEyNnbnHU', 'La Divina Comedia: resumen y análisis', 'Rincón de los Libros Literatura')],
    mas=r'''<p>Lee un cuento del Decamerón y uno de El conde Lucanor y compara: ¿cuál enseña una moraleja y cuál solo quiere entretener? Escribe un marco propio para tres historias de tu clase.</p>''',
)
