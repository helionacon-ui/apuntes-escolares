from svgs import *
from ._fig import eje, tabla


def figs():
    ev = [(1905, 'fauvismo · Die Brücke', C4, 0), (1907, 'cubismo', AC, 1), (1909, 'futurismo', C5, 2), (1911, 'abstracción', C3, 3),
          (1916, 'dadá', MU, 0), (1919, 'Bauhaus', C2, 1), (1924, 'surrealismo', C6, 2), (1937, 'Guernica', AC, 3)]
    f1 = eje(ev, 1900, 1945, w=540, label='Las vanguardias históricas')
    rows = [('Fauvismo', 'color puro y arbitrario: Matisse', C4), ('Expresionismo', 'angustia, deformación: Munch, Kirchner', C5), ('Cubismo', 'varios puntos de vista: Picasso, Braque, Juan Gris', AC),
            ('Abstracción', 'sin figuras: Kandinsky, Mondrian', C3), ('Dadá', 'antiarte, ready-made: Duchamp', MU), ('Surrealismo', 'sueño, subconsciente: Dalí, Miró, Maruja Mallo', C6)]
    f2 = tabla(rows, x2=130, size=12, label='Los -ismos en una tabla')
    return [('Cuarenta años de ruptura', f1, 'Entre 1905 y la Segunda Guerra Mundial, cada pocos años aparece un movimiento que rompe con el anterior.'),
            ('Qué rompe cada uno', f2, 'Color, forma, perspectiva, figuración, el propio concepto de arte: las vanguardias lo cuestionan todo.')]


T = dict(
    n=12, id='vanguardias', titulo='Las vanguardias y el arte desde 1945', bloque='El arte contemporáneo', saberes=['B4', 'C2', 'D1', 'D2'],
    objetivo='Explicar la ruptura de las vanguardias históricas, comentar a Picasso y el Guernica, analizar la arquitectura del Movimiento Moderno y conocer las principales tendencias del arte desde 1945, con ejemplos españoles y murcianos.',
    flash=[
        'Vanguardias: fauvismo (1905), expresionismo, cubismo (1907), futurismo, abstracción, dadá, surrealismo (1924).',
        'Picasso (1881-1973): épocas azul y rosa, Las señoritas de Avignon (1907), cubismo analítico y sintético, Guernica (1937).',
        'Movimiento Moderno en arquitectura: funcionalismo, hormigón, planta libre; Bauhaus (Gropius), Le Corbusier, Mies van der Rohe, Wright.',
        'Desde 1945: expresionismo abstracto (Pollock), pop art (Warhol), minimalismo, arte conceptual, performance, instalación, arte digital.',
        'España: Dalí, Miró, Maruja Mallo, Chillida, Tàpies, Antonio López; Murcia: Ramón Gaya y la ampliación del ayuntamiento de Moneo (1991-1998).',
    ],
    cero=[
        'A principios del siglo XX los artistas deciden que el arte no tiene que imitar la realidad.',
        'Cada grupo publica un manifiesto y cambia una regla: el color, la forma, la perspectiva, incluso qué es arte.',
        'Después de 1945 el centro del arte pasa de París a Nueva York, y aparecen la performance y el arte digital.',
    ],
    fondo=[
        ('Las primeras vanguardias', r'''<p>Las <b>vanguardias</b> rompen con la imitación de la realidad y la perspectiva renacentista. El <b>fauvismo</b> (Salón de Otoño de 1905, <b>Matisse</b>) libera el <b>color</b>: puro, arbitrario, en manchas planas. El <b>expresionismo</b> deforma figuras y colores para expresar <b>angustia</b>: precursor <b>Munch</b> (<i>El grito</i>, 1893), grupos alemanes <i>Die Brücke</i> (1905, Kirchner) y <i>Der Blaue Reiter</i>. El <b>cubismo</b> (Picasso y Braque, desde 1907) descompone los objetos en planos y los muestra desde <b>varios puntos de vista</b> a la vez: analítico (colores apagados) y sintético (collage, papeles pegados); Juan Gris. El <b>futurismo</b> italiano (manifiesto de 1909) exalta la velocidad y la máquina. La <b>abstracción</b> renuncia a la figura: <b>Kandinsky</b> (abstracción lírica, hacia 1910-1911), <b>Mondrian</b> (geométrica: líneas negras y colores primarios), Malévich.</p>'''),
        ('Dadá, surrealismo y Picasso', r'''<p><b>Dadá</b> (Zúrich, 1916) nace como protesta contra la Primera Guerra Mundial: antiarte, azar, humor. <b>Marcel Duchamp</b> expone un urinario como <i>Fuente</i> (1917): el <b>ready-made</b> plantea que es arte lo que el artista elige. El <b>surrealismo</b> (manifiesto de Breton, 1924) explora el <b>sueño</b> y el <b>subconsciente</b> (Freud): <b>Dalí</b> (<i>La persistencia de la memoria</i>, 1931, figuración minuciosa de imágenes absurdas), <b>Miró</b> (signos y colores planos), Magritte y <b>Maruja Mallo</b>, de la generación del 27. <b>Pablo Picasso</b> (Málaga, 1881 - 1973) recorre casi todo el siglo: épocas azul y rosa, <b><i>Las señoritas de Avignon</i></b> (1907, influencia del arte africano y de Cézanne), cubismo, clasicismo y, en 1937, el <b><i>Guernica</i></b>.</p>'''),
        ('La arquitectura del Movimiento Moderno', r'''<p>Usa <b>hormigón armado</b>, acero y vidrio; rechaza la decoración; la forma nace de la <b>función</b>. La <b>Bauhaus</b> (Weimar, 1919, Walter Gropius) une arte, artesanía e industria. <b>Le Corbusier</b> formula los <b>cinco puntos</b>: pilotes, planta libre, fachada libre, ventana corrida y terraza jardín (<b>Villa Savoye</b>, 1929). <b>Mies van der Rohe</b>: «menos es más» (Pabellón de Alemania en Barcelona, 1929). <b>Frank Lloyd Wright</b>, arquitectura orgánica integrada en la naturaleza (<b>Casa de la Cascada</b>, Museo Guggenheim de Nueva York). Después llegan el estilo internacional, la arquitectura <b>high-tech</b> (Centro Pompidou) y la <b>deconstructivista</b> (Guggenheim de Bilbao de Gehry, 1997). En <b>Murcia</b>, <b>Rafael Moneo</b> amplió el ayuntamiento en la plaza Belluga (1991-1998) con una fachada de piedra que dialoga con la catedral como un retablo civil.</p>'''),
        ('El arte desde 1945', r'''<p>Tras la Segunda Guerra Mundial, el centro pasa a <b>Nueva York</b>. El <b>expresionismo abstracto</b>: <b>Pollock</b> (<i>action painting</i>, goteo sobre el lienzo en el suelo) y Rothko (campos de color). En Europa, el <b>informalismo</b>: en España, el grupo <b>El Paso</b> (Saura, Millares) y <b>Tàpies</b> (materia). El <b>pop art</b> (<b>Andy Warhol</b>, Lichtenstein) toma imágenes de la publicidad y el consumo. Después: minimalismo, arte conceptual, <b>performance</b>, <b>land art</b>, instalación, videoarte, hiperrealismo (<b>Antonio López</b>), y hoy el arte digital y el arte que reflexiona sobre la <b>sostenibilidad</b>. En escultura destacan <b>Chillida</b> (<i>El peine del viento</i>) y <b>Louise Bourgeois</b>. El murciano <b>Ramón Gaya</b> (1910-2005), pintor y escritor, tiene museo propio en Murcia.</p>
<div class="box trap"><b>Cuidado</b> Al comentar una obra de vanguardia, no digas «no se entiende»: explica qué regla tradicional rompe y por qué.</div>'''),
    ],
    reel='a-t12-vanguardias', sim=('ismos', 'Explorador de -ismos', 'Elige un movimiento y consulta su fecha, sus artistas, una obra clave y qué rompe con la tradición.'),
    ejemplos=[
        dict(t='Guernica', enun=r'''<p>Comenta el <i>Guernica</i> de Picasso.</p>''',
             sol=r'''<p>Óleo sobre lienzo, 1937, de unos 3,5 × 7,8 m; Museo Reina Sofía. Encargo de la República para su pabellón en la <b>Exposición Internacional de París</b>, tras el <b>bombardeo de Gernika</b> (26 de abril de 1937) por la aviación alemana. Colores reducidos a <b>blanco, negro y grises</b>, como una fotografía de periódico. Lenguaje <b>cubista</b> y expresionista: figuras deformadas y fragmentadas. Composición <b>triangular</b> central (como un frontón), con un toro, un caballo herido, una madre con su hijo muerto, un guerrero caído con una espada rota y una flor, una mujer que lleva una lámpara, una bombilla-ojo. Símbolo universal contra la guerra; volvió a España en 1981.</p>'''),
        dict(t='Villa Savoye', enun=r'''<p>Explica los cinco puntos de Le Corbusier en la Villa Savoye.</p>''',
             sol=r'''<p>Villa en Poissy (1929-1931). 1) <b>Pilotes</b>: la casa se eleva sobre columnas de hormigón, el suelo queda libre. 2) <b>Planta libre</b>: los muros no soportan peso, se distribuyen libremente. 3) <b>Fachada libre</b>: independiente de la estructura. 4) <b>Ventana corrida</b> horizontal que ilumina de forma uniforme. 5) <b>Terraza jardín</b> en la cubierta. Volumen blanco y puro, rampa interior, sin decoración: la casa como «máquina de habitar».</p>'''),
        dict(t='Fuente', enun=r'''<p>¿Por qué <i>Fuente</i> de Duchamp es una de las obras más influyentes del siglo XX?</p>''',
             sol=r'''<p>En 1917 Duchamp presentó a una exposición un <b>urinario</b> industrial firmado «R. Mutt». Fue rechazado. Es un <b>ready-made</b>: un objeto cotidiano que se convierte en arte por la <b>elección</b> del artista y el contexto (el museo). Desplaza el valor del arte de la habilidad manual a la <b>idea</b>: pregunta qué es arte y quién lo decide. De él derivan el arte conceptual, el pop art y gran parte del arte contemporáneo.</p>'''),
    ],
    test=[
        dict(q='Las señoritas de Avignon (1907) inicia…', o=[
            ('El cubismo', True, 'Picasso.'),
            ('El surrealismo', False, 'Es de 1924.'),
            ('El fauvismo', False, 'Es de 1905.'),
            ('El pop art', False, 'No.')]),
        dict(q='El ready-made es característico de…', o=[
            ('Dadá (Duchamp)', True, 'Objeto cotidiano elegido.'),
            ('Futurismo', False, 'No.'),
            ('Expresionismo', False, 'No.'),
            ('Bauhaus', False, 'No.')]),
        dict(q='«Menos es más» es un lema de…', o=[
            ('Mies van der Rohe', True, 'Movimiento Moderno.'),
            ('Le Corbusier', False, 'Cinco puntos.'),
            ('Wright', False, 'Arquitectura orgánica.'),
            ('Gaudí', False, 'No.')]),
        dict(q='La ampliación del ayuntamiento de Murcia es de…', o=[
            ('Rafael Moneo', True, '1991-1998, plaza Belluga.'),
            ('Víctor Beltrí', False, 'No.'),
            ('Santiago Calatrava', False, 'No.'),
            ('Juan de Herrera', False, 'No.')]),
    ],
    trucos=['Para cada -ismo: fecha, artista, obra y qué rompe.', 'Guernica: contexto, composición, símbolos, mensaje.', 'Cita a mujeres artistas: Maruja Mallo, Sonia Delaunay, Frida Kahlo, Louise Bourgeois.'],
    errores=['Confundir fauvismo con expresionismo.', 'Decir que Dalí fundó el surrealismo (fue Breton).', 'Olvidar la arquitectura en las preguntas del siglo XX.'],
    videos=[('wTqTIx0Itt8', 'Guernica: la historia detrás del cuadro de Picasso', 'Estación Educativa')],
    mas=r'''<p>El <a href="https://www.museoreinasofia.es/coleccion" rel="noopener" target="_blank">Museo Reina Sofía</a> permite ver el <i>Guernica</i> en alta resolución. Localiza cinco símbolos de la obra y explica qué representan.</p>''',
)
