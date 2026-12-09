from svgs import *
from ._fig import tabla


def figs():
    rows = [('Tragedias', 'Romeo y Julieta, Hamlet, Otelo, Macbeth, El rey Lear', AC), ('Comedias', 'El sueño de una noche de verano, Mucho ruido y pocas nueces', C2),
            ('Dramas históricos', 'Ricardo III, Enrique V', C3), ('Romances', 'La tempestad, Cuento de invierno', C4),
            ('Poesía', '154 sonetos', C5), ('Teatro El Globo', 'escenario abierto, público de todas las clases', C6)]
    f1 = tabla(rows, x2=130, size=12, label='La obra de Shakespeare')
    rows2 = [('Hamlet', 'la duda y la venganza', AC), ('Otelo', 'los celos y la manipulación', C2), ('Macbeth', 'la ambición y la culpa', C3),
             ('El rey Lear', 'la ingratitud y la locura', C4), ('Romeo y Julieta', 'el amor frente al odio familiar', C5), ('La tempestad', 'el poder, el perdón y la magia', C6)]
    f2 = tabla(rows2, x2=130, size=12, label='Un tema por obra')
    return [('Géneros', f1, 'Shakespeare mezcló lo trágico y lo cómico, el verso y la prosa, reyes y criados: rompió las reglas clásicas.'),
            ('Grandes temas', f2, 'Sus personajes son tan complejos que parecen cambiar a medida que hablan.')]


T = dict(
    n=5, id='shakespeare', titulo='Shakespeare y el teatro isabelino', bloque='Renacimiento y Barroco', saberes=['B2', 'D1'],
    objetivo='Conocer el teatro isabelino y la trayectoria de Shakespeare, analizar los temas y personajes de sus grandes tragedias y comedias y valorar su influencia en la literatura, el cine y el lenguaje actuales.',
    flash=[
        'William Shakespeare (1564-1616), poeta y dramaturgo inglés.',
        'Teatro isabelino: corrales abiertos como El Globo, público variado, actores solo hombres.',
        'Tragedias: Hamlet, Otelo, Macbeth, El rey Lear, Romeo y Julieta.',
        'Rompe las reglas clásicas: mezcla tragedia y comedia, verso y prosa.',
        'Personajes complejos con monólogos que muestran su conciencia.',
    ],
    cero=[
        'Shakespeare es el autor más representado del mundo.',
        'Sus historias se adaptan sin parar al cine y a las series.',
        'Escribía para un público muy variado, de nobles a artesanos.',
    ],
    fondo=[
        ('El teatro isabelino', r'''<p>En la Inglaterra de Isabel I y Jacobo I (finales del XVI y principios del XVII), Londres vivió un auge del teatro. Los edificios, como <b>El Globo</b>, eran circulares y abiertos, con un escenario que se adentraba entre el público: los espectadores más pobres veían de pie y los ricos en galerías. Había poco decorado: el texto describía el lugar. Los papeles femeninos los hacían <b>muchachos</b>. Junto a Shakespeare destacó <b>Christopher Marlowe</b>, autor de <i>Doctor Fausto</i>.</p>'''),
        ('Las tragedias', r'''<p>En <b>Hamlet</b>, el príncipe de Dinamarca descubre por el fantasma de su padre que su tío lo asesinó para quedarse con el trono y con la reina; Hamlet duda, se finge loco y reflexiona sobre la vida y la muerte en sus <b>monólogos</b>. <b>Otelo</b>, general moro de Venecia, es manipulado por Yago hasta matar por celos a su inocente esposa Desdémona. En <b>Macbeth</b>, un general escocés, empujado por unas brujas y por su esposa, asesina al rey y se hunde en la culpa. <b>El rey Lear</b> reparte su reino entre las hijas que lo adulan y desprecia a la única que lo quiere de verdad. <b>Romeo y Julieta</b> muestra un amor juvenil destruido por el odio entre dos familias de Verona.</p>'''),
        ('Comedias y romances', r'''<p>Las comedias mezclan amor, enredos, disfraces y juegos de palabras: en <b>El sueño de una noche de verano</b>, unos enamorados y unos artesanos se pierden en un bosque mágico gobernado por hadas; en <b>Mucho ruido y pocas nueces</b>, dos enamorados discuten con ingenio. En sus últimas obras, como <b>La tempestad</b>, el mago Próspero, desterrado en una isla, controla a sus enemigos con la magia y acaba perdonándolos.</p>
<div class="box trap"><b>Cuidado</b> Shakespeare no respeta las tres unidades clásicas (acción, tiempo y lugar): sus obras saltan de país en país y pueden durar años.</div>'''),
        ('Influencia', r'''<p>Shakespeare dio al inglés cientos de palabras y expresiones, y sus personajes se han convertido en tipos universales: el indeciso Hamlet, el celoso Otelo, el ambicioso Macbeth. Sus argumentos se han adaptado a la ópera (Verdi), al ballet (Prokófiev), al musical (<i>West Side Story</i>, a partir de Romeo y Julieta), al cine y a la animación. Murió en 1616, el mismo año que Cervantes, aunque no el mismo día real, porque Inglaterra usaba otro calendario.</p>'''),
    ],
    reel='lit1-t5-shakespeare', sim=('shakespeare', 'Fichas de Shakespeare', 'Elige una obra y descubre su argumento, su tema, un personaje clave y alguna adaptación. Después, comprueba si reconoces cada obra por su conflicto.'),
    ejemplos=[
        dict(t='Personaje', enun=r'''<p>¿Por qué se dice que Hamlet es un personaje moderno?</p>''',
             sol=r'''<p>Porque su conflicto es <b>interior</b>: sabe lo que debe hacer (vengar a su padre), pero duda, analiza, se cuestiona el sentido de la vida y de la acción. Sus monólogos muestran una <b>conciencia</b> que piensa en voz alta, algo que la literatura posterior desarrollará en la novela psicológica.</p>'''),
        dict(t='Comparar', enun=r'''<p>Compara el papel de Yago en Otelo con el de las brujas en Macbeth.</p>''',
             sol=r'''<p>Los dos <b>empujan</b> al protagonista hacia el crimen: Yago con mentiras y pruebas falsas; las brujas con profecías. Pero la responsabilidad final es del héroe: Otelo cree a Yago por sus celos; Macbeth actúa por su ambición. Shakespeare muestra cómo una debilidad propia se aprovecha desde fuera.</p>'''),
        dict(t='Adaptaciones', enun=r'''<p>Explica cómo puede adaptarse Romeo y Julieta a un contexto actual.</p>''',
             sol=r'''<p>Respuesta abierta. Lo esencial es mantener el <b>conflicto</b>: un amor juvenil enfrentado a un odio heredado (dos familias, dos bandas, dos barrios, dos institutos rivales) y la <b>prisa</b> que lleva a la tragedia. Así lo hizo <i>West Side Story</i>, que lo trasladó a dos bandas de Nueva York.</p>'''),
    ],
    test=[
        dict(q='El teatro donde actuaba la compañía de Shakespeare se llamaba…', o=[
            ('El Globo', True, 'The Globe.'),
            ('La Comédie-Française', False, 'Es francés y posterior.'),
            ('El Corral de la Pacheca', False, 'Es de Madrid.'),
            ('El Odeón', False, 'No.')]),
        dict(q='¿Qué obra trata de los celos?', o=[
            ('Otelo', True, 'Manipulado por Yago.'),
            ('Macbeth', False, 'Trata de la ambición.'),
            ('La tempestad', False, 'Trata del perdón.'),
            ('Hamlet', False, 'Trata de la duda y la venganza.')]),
        dict(q='Shakespeare, respecto de las reglas clásicas…', o=[
            ('Las rompe: mezcla géneros y no respeta las unidades', True, 'Libertad dramática.'),
            ('Las sigue estrictamente', False, 'Eso hace el clasicismo francés.'),
            ('Las inventa', False, 'Vienen de la lectura de Aristóteles.'),
            ('Solo escribe comedias', False, 'No.')]),
        dict(q='En el teatro isabelino los papeles femeninos los hacían…', o=[
            ('Muchachos', True, 'Las mujeres no podían actuar.'),
            ('Actrices', False, 'No en Inglaterra en esa época.'),
            ('Marionetas', False, 'No.'),
            ('Nadie: no había personajes femeninos', False, 'Sí los había.')]),
    ],
    trucos=['Une cada tragedia a una pasión: duda, celos, ambición, ingratitud, amor.', 'Para comentar, busca el monólogo: ahí está el personaje.', 'Recuerda: tragedia y comedia mezcladas.'],
    errores=['Confundir Macbeth con Hamlet.', 'Decir que Shakespeare y Cervantes murieron el mismo día real.', 'Pensar que el público de Shakespeare era solo aristocrático.'],
    videos=[('dfycmAnH1NQ', 'Hamlet: resumen y análisis en español', 'Aprendiendo con Connie')],
    mas=r'''<p>Mira una representación o adaptación de El sueño de una noche de verano y luego lee una escena. ¿Qué se gana y qué se pierde al pasar del texto a la escena?</p>''',
)
