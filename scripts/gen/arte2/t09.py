from svgs import *
from ._fig import tabla


def figs():
    b = ''
    # composición clásica (triángulo) frente a barroca (diagonal)
    b += f'<rect x="20" y="20" width="190" height="150" fill="none" stroke="{LN}"/><rect x="250" y="20" width="190" height="150" fill="none" stroke="{LN}"/>'
    b += f'<polygon points="115,35 50,160 180,160" fill="{AC}" opacity=".15" stroke="{AC}" stroke-width="2"/>'
    for x, y, r in ((115, 70, 13), (85, 125, 11), (145, 125, 11)):
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{AC}" opacity=".4"/>'
    b += line(260, 160, 430, 30, C4, 2.5)
    for x, y, r in ((285, 140, 12), (330, 110, 14), (380, 70, 11), (410, 48, 8)):
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C4}" opacity=".45"/>'
    b += f'<path d="M250,20 L300,20 L250,70 Z" fill="{FG}" opacity=".12"/><path d="M440,170 L380,170 L440,110 Z" fill="{FG}" opacity=".35"/>'
    b += txt(115, 190, 'Renacimiento: triángulo,', AC, 11.5, 'middle', True) + txt(115, 205, 'equilibrio, forma cerrada', AC, 11.5)
    b += txt(345, 190, 'Barroco: diagonal, movimiento,', C4, 11.5, 'middle', True) + txt(345, 205, 'forma abierta, contraste de luz', C4, 11.5)
    f1 = svg(460, 214, b, 'Composición renacentista y barroca')
    rows = [('Lineal → pictórico', 'del contorno a la mancha de color', AC), ('Plano → profundidad', 'del friso a la diagonal hacia el fondo', C2), ('Cerrada → abierta', 'la escena sigue fuera del marco', C4),
            ('Multiplicidad → unidad', 'todo se subordina a un efecto', C3), ('Claridad → oscuridad', 'luz parcial, misterio', C5)]
    f2 = tabla(rows, x2=170, size=12, label='Los cinco pares de Wölfflin')
    return [('Dos maneras de componer', f1, 'El Barroco busca la emoción del espectador con diagonales, escorzos y contrastes de luz.'),
            ('Renacimiento frente a Barroco', f2, 'El historiador Heinrich Wölfflin resumió el cambio en cinco pares de conceptos.')]


T = dict(
    n=9, id='barroco', titulo='El Barroco', bloque='Renacimiento y Barroco', saberes=['B2', 'C1', 'C2', 'D1'],
    objetivo='Explicar el Barroco como arte de la persuasión al servicio de la Iglesia contrarreformista y de las monarquías absolutas, y comentar sus grandes maestros en Italia, Flandes, Holanda y España, con Velázquez y la imaginería de Salzillo.',
    flash=[
        'Siglo XVII y primera mitad del XVIII; Contrarreforma (Concilio de Trento) y monarquías absolutas; arte que persuade y emociona.',
        'Arquitectura: curvas, movimiento, juegos de luz, columnas salomónicas; Bernini (plaza de San Pedro), Borromini (San Carlo).',
        'Escultura: Bernini (Apolo y Dafne, Éxtasis de Santa Teresa); en España, imaginería en madera: Gregorio Fernández, Montañés, Salzillo.',
        'Pintura: naturalismo y tenebrismo (Caravaggio), Rubens, Rembrandt; en España, Ribera, Zurbarán, Murillo y Velázquez.',
        'Murcia: fachada de la catedral (Jaime Bort, siglo XVIII) y Francisco Salzillo (1707-1783).',
    ],
    cero=[
        'El Barroco quiere conmover: el espectador debe sentir, no solo admirar.',
        'Tras la Reforma protestante, la Iglesia católica usó el arte para atraer a los fieles.',
        'En España triunfa la imagen religiosa en madera: los pasos de Semana Santa son Barroco puro.',
    ],
    fondo=[
        ('Contexto y arquitectura', r'''<p>El <b>Barroco</b> responde a la <b>Contrarreforma</b>: el Concilio de Trento defendió las imágenes como medio para enseñar y conmover. También sirve al <b>absolutismo</b> (Versalles). La arquitectura busca el <b>movimiento</b>: plantas elípticas y mixtas, muros ondulados (cóncavos y convexos), frontones partidos, <b>columnas salomónicas</b>, efectos de <b>luz</b> escenográficos y la unión de las artes. En Roma, <b>Bernini</b> diseña la <b>plaza de San Pedro</b> (columnata elíptica como unos brazos que acogen) y el <b>baldaquino</b>; <b>Borromini</b> crea <b>San Carlo alle Quattro Fontane</b>, de planta elíptica y fachada ondulante. En España: Plaza Mayor de Madrid, los <b>Churriguera</b> (Plaza Mayor de Salamanca), el <b>Transparente</b> de Toledo (Narciso Tomé), el Obradoiro de Santiago.</p>'''),
        ('Escultura', r'''<p><b>Gian Lorenzo Bernini</b> es el gran escultor: virtuosismo técnico (el mármol parece carne, hojas, telas), <b>movimiento</b> y momento culminante de la acción: <i>Apolo y Dafne</i> (la ninfa transformándose en laurel), <i>David</i> (en plena torsión, a punto de lanzar), <b><i>Éxtasis de Santa Teresa</i></b> (Capilla Cornaro, 1647-1652), escenografía con luz natural oculta y rayos dorados. En España, la <b>imaginería</b> en <b>madera policromada</b> busca el realismo y la emoción religiosa: escuela castellana (<b>Gregorio Fernández</b>, dramatismo, pasos procesionales), andaluza (<b>Martínez Montañés</b>, <b>Pedro de Mena</b>, <b>Luisa Roldán «La Roldana»</b>, escultora de cámara de Carlos II) y, ya en el siglo XVIII, la escuela murciana de <b>Francisco Salzillo</b>.</p>'''),
        ('Pintura europea', r'''<p><b>Caravaggio</b> (1571-1610) introduce el <b>naturalismo</b> (modelos de la calle, santos con pies sucios) y el <b>tenebrismo</b>: fondos oscuros y un foco de luz dirigida que recorta las figuras (<i>La vocación de San Mateo</i>, hacia 1599-1600). Frente a él, el <b>clasicismo</b> de los Carracci. <b>Artemisia Gentileschi</b> lleva el dramatismo caravaggista a escenas con protagonistas femeninas (<i>Judit decapitando a Holofernes</i>). En <b>Flandes</b>, <b>Rubens</b>: color, movimiento, sensualidad y composiciones en diagonal (<i>Las tres Gracias</i>, Prado). En <b>Holanda</b>, protestante y burguesa, pintura de género, paisaje y retrato: <b>Rembrandt</b> (<i>La ronda de noche</i>, 1642, luz dorada) y <b>Vermeer</b> (interiores serenos).</p>'''),
        ('Pintura española y Salzillo', r'''<p>El «Siglo de Oro» de la pintura: <b>Ribera</b> (tenebrismo, santos y mártires), <b>Zurbarán</b> (monjes, bodegones místicos), <b>Murillo</b> (Inmaculadas, niños, dulzura) y Valdés Leal (vanitas). <b>Diego Velázquez</b> (1599-1660), pintor de cámara de Felipe IV, evoluciona del tenebrismo sevillano a una pincelada suelta y una <b>perspectiva aérea</b> que pinta el aire entre las figuras: <i>La rendición de Breda</i>, <i>Las hilanderas</i> y <b><i>Las Meninas</i></b> (1656), un juego de miradas y espejos sobre la pintura y el poder. En <b>Murcia</b>, la <b>fachada de la catedral</b> (Jaime Bort, mediados del siglo XVIII) es un gran retablo de piedra en forma de arco de triunfo. <b>Francisco Salzillo</b> (Murcia, 1707-1783) llenó la región de imágenes: los pasos de la cofradía de Jesús (<i>La Oración en el Huerto</i>, <i>Los Azotes</i>) y el <b>Belén</b>, con cientos de figuras; hoy en el Museo Salzillo.</p>
<div class="box trap"><b>Cuidado</b> Tenebrismo no es simplemente «oscuro»: es un foco de luz intenso que contrasta con sombras profundas.</div>'''),
    ],
    reel='a-t9-barroco', sim=('luz', 'Luz tenebrista', 'Mueve el foco de luz y su intensidad sobre una figura: pasa de una luz homogénea renacentista al contraste violento de Caravaggio.'),
    ejemplos=[
        dict(t='Las Meninas', enun=r'''<p>Comenta <i>Las Meninas</i> de Velázquez.</p>''',
             sol=r'''<p>Óleo sobre lienzo, 1656, Museo del Prado. En el estudio del pintor en el Alcázar, la <b>infanta Margarita</b> aparece rodeada de sus damas (meninas), enanos, un perro y servidores; a la izquierda, <b>Velázquez</b> se autorretrata pintando un gran lienzo; al fondo, un <b>espejo</b> refleja a los <b>reyes</b> Felipe IV y Mariana, que estarían donde está el espectador; en la puerta, un aposentador. <b>Perspectiva aérea</b>: el aire parece envolver a las figuras y desdibuja lo lejano; luz desde varias ventanas; <b>pincelada suelta</b> que de cerca son manchas. Significado: reflexión sobre la pintura como arte noble (la cruz de Santiago del pintor), sobre la realidad y su representación, y sobre el poder real.</p>'''),
        dict(t='Bernini', enun=r'''<p>Comenta el <i>Éxtasis de Santa Teresa</i> como obra total barroca.</p>''',
             sol=r'''<p>Mármol, mármoles de colores y bronce dorado (1647-1652), capilla Cornaro de Santa Maria della Vittoria (Roma). Representa la <b>transverberación</b> descrita por Santa Teresa: un ángel sonriente va a clavar un dardo en su corazón y ella se abandona en el éxtasis. Une <b>arquitectura</b> (edículo cóncavo), <b>escultura</b> y <b>pintura</b> (bóveda), y luz natural de una ventana oculta que cae sobre rayos de bronce. A los lados, en palcos, miembros de la familia Cornaro contemplan la escena como en un teatro. Virtuosismo técnico (paños agitados), momento culminante y emoción: es el Barroco al servicio de la fe.</p>'''),
        dict(t='Salzillo', enun=r'''<p>Comenta <i>La Oración en el Huerto</i> de Salzillo.</p>''',
             sol=r'''<p>Paso procesional en madera policromada (hacia 1754), Museo Salzillo, Murcia. Cristo, arrodillado, recibe el consuelo de un <b>ángel</b> de gran belleza que le señala el cáliz, junto a una palmera natural; delante duermen tres apóstoles. Composición en diagonal ascendente y abierta, pensada para verse desde varios puntos durante la procesión. Rasgos de Salzillo: <b>elegancia</b> y gracia del siglo XVIII (influencia del rococó y de la escultura napolitana), más dulzura que dramatismo, policromía refinada con <b>estofados</b>. Es un ejemplo de la imaginería barroca española que sigue viva en la Semana Santa murciana.</p>'''),
    ],
    test=[
        dict(q='La vocación de San Mateo es de…', o=[
            ('Caravaggio', True, 'Tenebrismo.'),
            ('Rubens', False, 'No.'),
            ('Velázquez', False, 'No.'),
            ('Annibale Carracci', False, 'No.')]),
        dict(q='La plaza de San Pedro del Vaticano la diseñó…', o=[
            ('Bernini', True, 'Columnata elíptica.'),
            ('Borromini', False, 'San Carlo.'),
            ('Miguel Ángel', False, 'La cúpula.'),
            ('Bramante', False, 'Proyecto de la basílica.')]),
        dict(q='La fachada principal de la catedral de Murcia es…', o=[
            ('Barroca, de Jaime Bort', True, 'Siglo XVIII.'),
            ('Gótica', False, 'El interior sí.'),
            ('Renacentista', False, 'No.'),
            ('Neoclásica', False, 'No.')]),
        dict(q='La pintura holandesa del siglo XVII destaca por…', o=[
            ('Retrato, paisaje y escenas cotidianas', True, 'Clientela burguesa protestante.'),
            ('Grandes retablos', False, 'Eso es católico.'),
            ('Mitologías para la Iglesia', False, 'No.'),
            ('Pintura de iconos', False, 'No.')]),
    ],
    trucos=['Barroco = movimiento + luz + emoción + persuasión.', 'En Velázquez nombra siempre la perspectiva aérea y la pincelada suelta.', 'Salzillo y la fachada de Bort son tus ejemplos murcianos.'],
    errores=['Confundir naturalismo (modelos reales) con tenebrismo (luz).', 'Atribuir el Transparente a Churriguera (es de Narciso Tomé).', 'Decir que Velázquez fue tenebrista toda su vida.'],
    videos=[('4zpNctE0fc0', 'Análisis y explicación de Las Meninas', 'Los Secretos del Arte')],
    mas=r'''<p>El <a href="https://www.museosalzillo.es/" rel="noopener" target="_blank">Museo Salzillo</a> muestra los pasos y el Belén. Elige una figura del Belén y explica qué escena de la vida cotidiana del siglo XVIII murciano representa.</p>''',
)
