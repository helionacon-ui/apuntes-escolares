from svgs import *
from ._fig import eje


def figs():
    # perspectiva lineal con un punto de fuga
    W, H = 440, 250
    fx, fy = 220, 100
    b = f'<rect x="20" y="20" width="400" height="210" fill="none" stroke="{LN}"/>'
    b += line(20, fy, 420, fy, C4, 1.5, '6 4') + txt(415, fy - 6, 'línea de horizonte', C4, 10.5, 'end', True)
    for x in range(20, 421, 50):
        b += line(x, 230, fx, fy, AC, 1)
    for k, y in enumerate([230, 190, 162, 142, 128, 118]):
        t = (y - fy) / (230 - fy)
        x0, x1 = fx - 200 * t, fx + 200 * t
        b += line(x0, y, x1, y, AC, 1)
    b += f'<circle cx="{fx}" cy="{fy}" r="5" fill="{C5}"/>' + txt(fx, fy - 12, 'punto de fuga', C5, 11.5, 'middle', True)
    # columnas que disminuyen
    for k, (x, h) in enumerate([(70, 110), (118, 70), (150, 44)]):
        y = 230 - (k * 34 if k else 0)
        b += f'<rect x="{x}" y="{fy + (y - fy) - h - (0)}" width="{12 - k * 3}" height="{h}" fill="{C3}" opacity=".35" stroke="{C3}"/>'
    b += txt(220, 246, 'las paralelas que se alejan convergen en un punto', MU, 10.5)
    f1 = svg(W, 254, b, 'Perspectiva lineal con un punto de fuga')
    ev = [(1420, 'cúpula de Florencia', AC, 0), (1427, 'Trinidad (Masaccio)', C4, 1), (1440, 'David (Donatello)', C6, 2), (1485, 'Nacimiento de Venus', C5, 3),
          (1495, 'Última Cena', C3, 0), (1504, 'David (Miguel Ángel)', C4, 2), (1510, 'Escuela de Atenas', AC, 1), (1538, 'Venus de Urbino', C5, 3)]
    f2 = eje(ev, 1410, 1550, w=540, label='Quattrocento y Cinquecento')
    return [('La perspectiva', f1, 'Brunelleschi y Alberti formularon la perspectiva lineal: la pintura se convierte en una ventana al mundo.'),
            ('Cronología', f2, 'Florencia en el siglo XV (Quattrocento); Roma y Venecia en el XVI (Cinquecento).')]


T = dict(
    n=7, id='renacimiento', titulo='El Renacimiento en Italia', bloque='Renacimiento y Barroco', saberes=['B2', 'C1', 'C2'],
    objetivo='Explicar el humanismo y el mecenazgo como base del Renacimiento, analizar la arquitectura, escultura y pintura del Quattrocento y el Cinquecento y reconocer el paso al Manierismo.',
    flash=[
        'Humanismo: el ser humano en el centro, recuperación de la Antigüedad, ciencia y razón; mecenas como los Médici y los papas.',
        'Quattrocento (Florencia): Brunelleschi (cúpula, 1420-1436), Alberti, Donatello, Masaccio, Botticelli.',
        'Cinquecento (Roma, Venecia): Bramante, Leonardo, Miguel Ángel, Rafael, Tiziano.',
        'Perspectiva lineal, proporción, composición triangular y equilibrada; claroscuro y sfumato.',
        'Manierismo (desde 1520): figuras alargadas, posturas forzadas, colores irreales, espacio inestable.',
    ],
    cero=[
        'Renacimiento significa volver a nacer: el arte de Grecia y Roma se toma como modelo.',
        'El artista deja de ser un artesano: firma, estudia matemáticas y anatomía, y es buscado por príncipes y papas.',
        'La perspectiva fue tan revolucionaria como la imprenta: por fin se podía pintar el espacio real.',
    ],
    fondo=[
        ('Humanismo y mecenazgo', r'''<p>El <b>Renacimiento</b> nace en <b>Florencia</b> a comienzos del siglo XV. Su base es el <b>humanismo</b>: confianza en el ser humano y la razón, estudio de los autores clásicos y la naturaleza. Las ciudades-estado italianas, ricas por el comercio y la banca, compiten mediante el arte; familias como los <b>Médici</b> y los papas actúan como <b>mecenas</b>. El artista estudia <b>perspectiva</b>, <b>proporción</b> y <b>anatomía</b>, escribe tratados (Alberti) y se convierte en un intelectual reconocido. En el siglo XVI, el centro pasa a <b>Roma</b> (papas Julio II y León X) y a <b>Venecia</b>.</p>'''),
        ('Arquitectura', r'''<p>Recupera los <b>órdenes clásicos</b>, el arco de medio punto, la cúpula y las proporciones basadas en un módulo; busca espacios claros, medidos y armónicos. <b>Brunelleschi</b> levantó la <b>cúpula de Santa María del Fiore</b> (1420-1436) sin cimbra, con doble casco y nervios, y diseñó San Lorenzo y el Hospital de los Inocentes. <b>Alberti</b> adaptó el arco de triunfo a las fachadas (Sant'Andrea de Mantua). En el Cinquecento, <b>Bramante</b> crea el <b>Tempietto</b> (planta central perfecta) y el proyecto de San Pedro del Vaticano, que <b>Miguel Ángel</b> terminará con su gran cúpula. <b>Palladio</b> (Villa Rotonda) difundirá las villas clásicas.</p>'''),
        ('Escultura y pintura del Quattrocento', r'''<p><b>Ghiberti</b> realizó las <b>Puertas del Paraíso</b> del baptisterio de Florencia, con relieves en perspectiva. <b>Donatello</b> creó el <i>David</i> en bronce (primer desnudo exento desde la Antigüedad) y el <i>Gattamelata</i> ecuestre. En pintura, <b>Masaccio</b> aplicó la perspectiva lineal en la <i>Trinidad</i> (hacia 1427) y el volumen en la Capilla Brancacci. <b>Fra Angelico</b> (<i>Anunciación</i>, Prado), <b>Piero della Francesca</b> (geometría y luz) y <b>Botticelli</b>, con temas mitológicos de inspiración neoplatónica: <i>El nacimiento de Venus</i> y <i>La Primavera</i>, de línea elegante y figuras idealizadas.</p>'''),
        ('El Cinquecento y el Manierismo', r'''<p><b>Leonardo da Vinci</b>: <i>La Última Cena</i> (1495-1498) con composición centrada en Cristo y reacciones de los apóstoles; <i>La Gioconda</i> con el <b>sfumato</b> (contornos difuminados) y la perspectiva aérea. <b>Miguel Ángel</b>: escultor ante todo (<i>Piedad</i> del Vaticano, <i>David</i> de 1501-1504, <i>Moisés</i>), con la <b>terribilità</b> (fuerza interior); pintó la bóveda de la <b>Capilla Sixtina</b> (1508-1512) y el <i>Juicio Final</i>. <b>Rafael</b>: armonía y gracia (<i>La escuela de Atenas</i>, Madonnas). En <b>Venecia</b>, <b>Giorgione</b> y <b>Tiziano</b> dan prioridad al <b>color</b> sobre el dibujo (<i>Venus de Urbino</i>). Desde 1520, el <b>Manierismo</b> rompe el equilibrio: figuras alargadas en <b>serpentinata</b>, colores ácidos, espacio inestable (Parmigianino, Pontormo, Giambologna). La pintora <b>Sofonisba Anguissola</b>, formada en Cremona, trabajó después en la corte de Felipe II.</p>
<div class="box trap"><b>Cuidado</b> La composición triangular (o piramidal) es típica del Cinquecento; si la figura está en diagonal y en tensión, piensa en Manierismo o Barroco.</div>'''),
    ],
    reel='a-t7-renacimiento', sim=('perspectiva', 'Dibuja en perspectiva', 'Mueve el punto de fuga y la altura del horizonte: el suelo ajedrezado se recalcula como en un cuadro de Masaccio o de Rafael.'),
    ejemplos=[
        dict(t='Cúpula', enun=r'''<p>¿Cómo resolvió Brunelleschi la cúpula de Santa María del Fiore?</p>''',
             sol=r'''<p>El vano octogonal medía unos 42 m y no había madera para una cimbra tan grande. Brunelleschi (1420-1436) construyó una cúpula de <b>doble casco</b> (uno interior más grueso y otro exterior que protege y aligera), con <b>nervios</b> en las aristas del octógono, ladrillos en <b>espina de pez</b> que se sostenían a sí mismos y anillos de cadenas que contrarrestan los empujes; todo <b>sin cimbra</b>. Diseñó también máquinas para subir los materiales. Remata con una linterna. Es el inicio de la arquitectura renacentista y un logro técnico y matemático.</p>'''),
        dict(t='Escuela de Atenas', enun=r'''<p>Comenta <i>La escuela de Atenas</i> de Rafael.</p>''',
             sol=r'''<p>Fresco (1509-1511) en las Estancias del Vaticano, encargo del papa <b>Julio II</b>. Reúne a los filósofos griegos en un edificio clásico con bóvedas de cañón y cúpula inspirado en Bramante. <b>Perspectiva lineal</b> con punto de fuga entre <b>Platón</b> (señala al cielo, mundo de las ideas) y <b>Aristóteles</b> (mano hacia la tierra, la experiencia). Composición simétrica y equilibrada, figuras en grupos con gestos variados. Rafael retrata a artistas de su tiempo: Platón con rasgos de Leonardo, Heráclito como Miguel Ángel, y él mismo. Es la síntesis del ideal clásico: armonía entre fe y razón.</p>'''),
        dict(t='David', enun=r'''<p>Compara el <i>David</i> de Donatello y el de Miguel Ángel.</p>''',
             sol=r'''<p><b>Donatello</b> (hacia 1440): bronce, tamaño menor que el natural, adolescente con sombrero y la cabeza de Goliat a sus pies, <b>después</b> de la victoria; contrapposto suave, sensualidad, gracia. <b>Miguel Ángel</b> (1501-1504): mármol de más de 5 m, joven atleta desnudo <b>antes</b> del combate, concentrado, con la tensión en el ceño y las venas de las manos (<b>terribilità</b>); contrapposto clásico. Fue símbolo de la república de Florencia frente a sus enemigos. Uno es Quattrocento, gracia; el otro es Cinquecento, grandiosidad heroica.</p>'''),
    ],
    test=[
        dict(q='El sfumato es…', o=[
            ('Difuminar los contornos con capas de color', True, 'Leonardo.'),
            ('Pintar sobre mortero húmedo', False, 'Es el fresco.'),
            ('Un fuerte contraste de luz', False, 'Es el claroscuro o tenebrismo.'),
            ('Una figura en espiral', False, 'Es la serpentinata.')]),
        dict(q='La bóveda de la Capilla Sixtina la pintó…', o=[
            ('Miguel Ángel', True, '1508-1512.'),
            ('Rafael', False, 'Pintó las Estancias.'),
            ('Leonardo', False, 'No.'),
            ('Botticelli', False, 'Pintó en los muros, antes.')]),
        dict(q='La escuela veneciana prioriza…', o=[
            ('El color', True, 'Tiziano.'),
            ('El dibujo', False, 'Florencia.'),
            ('La perspectiva jerárquica', False, 'Medieval.'),
            ('El fondo dorado', False, 'Bizantino.')]),
        dict(q='La primera obra que aplica la perspectiva lineal en pintura es…', o=[
            ('La Trinidad de Masaccio', True, 'Hacia 1427.'),
            ('La Gioconda', False, 'Posterior.'),
            ('El nacimiento de Venus', False, 'Posterior y sin interés espacial.'),
            ('El Pantocrátor de Taüll', False, 'Románico.')]),
    ],
    trucos=['Quattrocento = Florencia, perspectiva, Médici. Cinquecento = Roma, plenitud, papas.', 'Usa «composición triangular», «sfumato», «terribilità».', 'Relaciona cada obra con su mecenas.'],
    errores=['Decir que el Renacimiento rechaza la religión: la mayoría de las obras son religiosas.', 'Confundir el David de Donatello (bronce) con el de Miguel Ángel (mármol).', 'Llamar renacentista a una obra manierista.'],
    videos=[('D6rT9GPQ2tg', 'Así era el arte del Quattrocento', 'Belén Montilla'), ('zxjg3HhRNsg', 'El Cinquecento', 'Pero eso es otra Historia')],
    mas=r'''<p>El <a href="https://www.uffizi.it/" rel="noopener" target="_blank">sitio de los Uffizi</a> tiene fichas de las obras de Botticelli. Busca <i>La Primavera</i> e identifica a sus personajes mitológicos.</p>''',
)
