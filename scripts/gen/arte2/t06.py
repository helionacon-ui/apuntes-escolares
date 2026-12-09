from svgs import *
from ._fig import tabla


def figs():
    b = ''
    # sección de catedral gótica
    b += f'<path d="M170,250 L170,110 Q170,40 215,25 Q260,40 260,110 L260,250" fill="{AC}" fill-opacity=".1" stroke="{AC}" stroke-width="2.5"/>'
    b += f'<path d="M110,250 L110,170 Q115,135 170,130" fill="none" stroke="{C2}" stroke-width="2"/><path d="M320,250 L320,170 Q315,135 260,130" fill="none" stroke="{C2}" stroke-width="2"/>'
    b += f'<rect x="40" y="100" width="22" height="150" fill="{C4}" opacity=".3" stroke="{C4}"/><rect x="368" y="100" width="22" height="150" fill="{C4}" opacity=".3" stroke="{C4}"/>'
    b += f'<polygon points="40,100 51,72 62,100" fill="{C4}" opacity=".5"/><polygon points="368,100 379,72 390,100" fill="{C4}" opacity=".5"/>'
    b += f'<path d="M62,118 Q115,95 170,95" fill="none" stroke="{C5}" stroke-width="5"/><path d="M368,118 Q315,95 260,95" fill="none" stroke="{C5}" stroke-width="5"/>'
    b += f'<rect x="178" y="120" width="12" height="55" rx="6" fill="{C3}" opacity=".45"/><rect x="240" y="120" width="12" height="55" rx="6" fill="{C3}" opacity=".45"/>'
    b += txt(215, 16, 'bóveda de crucería', AC, 11.5, 'middle', True) + txt(100, 84, 'arbotante', C5, 11.5, 'middle', True)
    b += txt(51, 64, 'pináculo', C4, 10.5) + txt(51, 268, 'contrafuerte', C4, 11, 'middle', True)
    b += txt(215, 200, 'vidrieras: muro', C3, 11, 'middle', True) + txt(215, 214, 'sustituido por luz', C3, 11, 'middle', True)
    b += txt(215, 268, 'nave central alta', AC, 11) + txt(345, 268, 'nave lateral', C2, 11)
    f1 = svg(430, 280, b, 'Sección de una catedral gótica')
    rows = [('Arco', 'medio punto → apuntado', AC), ('Bóveda', 'cañón y arista → crucería (nervios)', C2), ('Empujes', 'muros gruesos → contrafuertes y arbotantes', C4),
            ('Luz', 'penumbra → vidrieras de colores', C3), ('Escultura', 'hierática → naturalista, humana', C5), ('Ámbito', 'rural, monástico → urbano, catedrales', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Del románico al gótico')
    return [('El esqueleto de la catedral', f1, 'Los nervios llevan el peso a los pilares; los arbotantes lo pasan a los contrafuertes. El muro ya no carga y se llena de vidrieras.'),
            ('Qué cambia', f2, 'El gótico no rompe con el románico: lo transforma para ganar altura y luz.')]


T = dict(
    n=6, id='gotico', titulo='El arte gótico', bloque='El arte medieval', saberes=['B1', 'C1', 'D1'],
    objetivo='Explicar las innovaciones técnicas y simbólicas de la catedral gótica, analizar la escultura y la pintura góticas (Giotto y los primitivos flamencos) y reconocer el gótico en España y en Murcia.',
    flash=[
        'Siglos XII-XV; arte urbano y burgués: catedrales, lonjas, ayuntamientos; nace en Saint-Denis (hacia 1140).',
        'Arco apuntado + bóveda de crucería + arbotantes y contrafuertes = altura y muros abiertos a la luz (vidrieras).',
        'La luz como símbolo de Dios; catedrales de Chartres, Notre-Dame, Reims; en España, Burgos, León y Toledo.',
        'Escultura más naturalista y humana; la Virgen sonríe al Niño; sepulcros y retablos.',
        'Pintura: Giotto (volumen, espacio, emoción; Capilla Scrovegni) y los flamencos al óleo (Van Eyck, Van der Weyden, El Bosco).',
    ],
    cero=[
        'Las ciudades crecen y compiten entre sí: la catedral es su orgullo, cada vez más alta.',
        'El gótico consigue que el edificio parezca de cristal: los muros se convierten en vidrieras.',
        'La catedral de Murcia, empezada a finales del siglo XIV, es gótica por dentro aunque su fachada sea barroca.',
    ],
    fondo=[
        ('Una arquitectura de luz', r'''<p>El gótico nace en la abadía de <b>Saint-Denis</b> (abad Suger, hacia 1140) y se extiende con el renacer de las <b>ciudades</b>. Sus claves técnicas: el <b>arco apuntado</b>, que empuja menos hacia los lados; la <b>bóveda de crucería</b>, cuyos <b>nervios</b> concentran el peso en puntos concretos; los <b>pilares</b> fasciculados; y los <b>arbotantes</b>, arcos exteriores que llevan los empujes a los <b>contrafuertes</b>, rematados por <b>pináculos</b>. Así el muro deja de ser necesario y se abre en grandes <b>vidrieras</b> y <b>rosetones</b>. El resultado es <b>verticalidad</b> y <b>luz</b> coloreada, entendida como símbolo de lo divino. Alzado típico: arquerías, <b>triforio</b> y claristorio.</p>'''),
        ('Etapas y ejemplos', r'''<p>Francia marca el ritmo: Notre-Dame de París, <b>Chartres</b> (vidrieras), Reims (escultura), Amiens, la Sainte-Chapelle. En <b>España</b>, en el siglo XIII, las catedrales clásicas de <b>Burgos</b>, <b>León</b> (la de más superficie de vidrieras) y <b>Toledo</b> (con doble girola). En el gótico <b>mediterráneo</b> (siglo XIV), naves anchas y de altura similar, contrafuertes interiores: catedral de Palma, Santa María del Mar. El gótico <b>civil</b>: lonjas (Valencia, Palma), ayuntamientos, palacios. En el siglo XV, el gótico <b>flamígero</b> o tardío con decoración exuberante y bóvedas estrelladas. En <b>Murcia</b>, la catedral de Santa María se empezó a finales del siglo XIV y su interior es gótico; la <b>Capilla de los Vélez</b> (finales del siglo XV - comienzos del XVI) es gótico flamígero con una bóveda estrellada de diez puntas.</p>'''),
        ('Escultura', r'''<p>La escultura se libera poco a poco del muro: en las <b>portadas</b> aparecen estatuas-columna y luego figuras casi exentas. Es más <b>naturalista</b> y <b>humana</b>: rostros sonrientes (el «Ángel de la sonrisa» de Reims), pliegues más blandos, curvas. La <b>Virgen</b> deja de ser trono y se convierte en madre que mira y sonríe al Niño (Virgen Blanca de Toledo). El Cristo crucificado sufre: tres clavos, cabeza caída, cuerpo en curva. Se desarrollan los <b>sepulcros</b> con el difunto yacente y los grandes <b>retablos</b> de madera policromada (siglo XV: Gil de Siloé en la Cartuja de Miraflores).</p>'''),
        ('Pintura: Giotto y los flamencos', r'''<p>En Italia, <b>Giotto</b> (hacia 1267-1337) rompe con la tradición bizantina: en la <b>Capilla Scrovegni</b> de Padua (hacia 1305) da <b>volumen</b> a las figuras, las sitúa en un <b>espacio</b> creíble y expresa <b>emociones</b> (<i>Llanto sobre Cristo muerto</i>). En <b>Flandes</b>, en el siglo XV, los «primitivos flamencos» perfeccionan el <b>óleo</b>: detalle minucioso, calidades táctiles, luz y simbolismo oculto en objetos cotidianos. <b>Jan van Eyck</b>: <i>Matrimonio Arnolfini</i> (1434). <b>Rogier van der Weyden</b>: <i>Descendimiento</i> (Museo del Prado), con dramatismo y composición en friso. <b>El Bosco</b>: <i>El jardín de las delicias</i> (Prado), tríptico moralizante de imaginación desbordante.</p>
<div class="box trap"><b>Cuidado</b> Los arbotantes y contrafuertes están fuera del edificio; dentro solo se ven los pilares y los nervios.</div>'''),
    ],
    reel='a-t6-gotico', sim=('empuje', 'El arco y su empuje', 'Cambia la luz y la flecha de un arco. Verás que cuanto más apuntado es, menos empuja hacia los lados: por eso el gótico pudo subir.'),
    ejemplos=[
        dict(t='Catedral de León', enun=r'''<p>Explica por qué la catedral de León se llama «la Pulchra Leonina» y cómo es posible tanta vidriera.</p>''',
             sol=r'''<p>Catedral del gótico clásico (desde 1255), inspirada en Reims y Amiens. Tiene unos <b>1 800 m²</b> de vidrieras, de las mayores colecciones de Europa: el muro prácticamente desaparece. Es posible gracias al sistema gótico: <b>bóvedas de crucería</b> que concentran el peso en los pilares, <b>arbotantes</b> dobles que lo trasladan a los <b>contrafuertes</b> exteriores. El triforio está también acristalado. La luz coloreada transforma el interior en una imagen de la Jerusalén celestial.</p>'''),
        dict(t='Giotto', enun=r'''<p>¿Qué novedades introduce Giotto en el <i>Llanto sobre Cristo muerto</i> de la Capilla Scrovegni?</p>''',
             sol=r'''<p>Fresco de hacia 1305. Figuras con <b>volumen</b>, modeladas con luz y sombra, que ocupan un espacio con suelo y paisaje (una roca en diagonal que conduce la mirada hacia Cristo). <b>Expresión de emociones</b>: dolor contenido de la Virgen, gestos de desesperación de San Juan, ángeles que lloran en el cielo. Algunas figuras están <b>de espaldas</b>, algo impensable en lo bizantino, que crea profundidad e introduce al espectador en la escena. Es el puente entre el gótico y el Renacimiento.</p>'''),
        dict(t='Arnolfini', enun=r'''<p>Comenta el simbolismo del <i>Matrimonio Arnolfini</i> de Van Eyck.</p>''',
             sol=r'''<p>Óleo sobre tabla (1434, National Gallery de Londres). Retrato de una pareja en su casa, con un <b>detallismo</b> extremo y una luz natural que entra por la ventana. Muchos objetos se han interpretado de forma <b>simbólica</b>: la vela encendida en la lámpara (presencia divina), el perro (fidelidad), los zuecos descalzos (suelo sagrado), las frutas (riqueza o pureza). El <b>espejo</b> convexo refleja la habitación y dos figuras en la puerta, quizá testigos, una de ellas el pintor, que firma «Jan van Eyck estuvo aquí». Muestra el ascenso de la burguesía mercantil.</p>'''),
    ],
    test=[
        dict(q='El elemento que traslada el empuje de la bóveda al contrafuerte es…', o=[
            ('El arbotante', True, 'Arco exterior.'),
            ('El pináculo', False, 'Es un remate que añade peso.'),
            ('El triforio', False, 'Es una galería.'),
            ('El rosetón', False, 'Es una ventana.')]),
        dict(q='El gótico nace en…', o=[
            ('La abadía de Saint-Denis', True, 'Hacia 1140.'),
            ('Santiago de Compostela', False, 'Románico.'),
            ('Florencia', False, 'No.'),
            ('Córdoba', False, 'No.')]),
        dict(q='La Capilla de los Vélez de la catedral de Murcia es…', o=[
            ('Gótico flamígero', True, 'Bóveda estrellada de diez puntas.'),
            ('Románica', False, 'No.'),
            ('Barroca', False, 'La fachada principal sí lo es.'),
            ('Neoclásica', False, 'No.')]),
        dict(q='El Jardín de las delicias es de…', o=[
            ('El Bosco', True, 'Museo del Prado.'),
            ('Van Eyck', False, 'No.'),
            ('Giotto', False, 'No.'),
            ('Van der Weyden', False, 'No.')]),
    ],
    trucos=['Gótico = apuntado + crucería + arbotante + vidriera.', 'Relaciona la luz con el simbolismo religioso (Dios es luz).', 'Cita la catedral de Murcia y la Capilla de los Vélez.'],
    errores=['Decir que el gótico rechaza totalmente el románico.', 'Confundir triforio y claristorio.', 'Atribuir el óleo a un invento de Van Eyck: lo perfeccionó.'],
    videos=[('09VWWNMRe30', 'Historia del arte gótico (arquitectura gótica)', 'Pero eso es otra Historia')],
    mas=r'''<p>La web de la <a href="https://catedralmurcia.org/" rel="noopener" target="_blank">Catedral de Murcia</a> explica sus capillas. Localiza la Capilla de los Vélez y describe su bóveda estrellada.</p>''',
)
