from svgs import *
from ._fig import eje, tabla


def figs():
    ev = [(1775, 'cartones para tapices', C6, 0), (1789, 'pintor de cámara', AC, 1), (1799, 'Los Caprichos', MU, 2), (1800, 'La familia de Carlos IV', AC, 3),
          (1814, 'El 3 de mayo', C4, 0), (1820, 'Pinturas negras', FG, 1), (1824, 'Burdeos', C3, 2)]
    f1 = eje(ev, 1765, 1835, w=540, label='La vida y la obra de Goya')
    rows = [('Neoclasicismo', 'razón, orden, Antigüedad: David, Canova, Villanueva', AC), ('Romanticismo', 'sentimiento, libertad, naturaleza: Delacroix, Friedrich', C4),
            ('Realismo', 'la vida de los humildes: Courbet, Millet', C6), ('Academia', 'norma, temas históricos, Salón oficial', MU)]
    f2 = tabla(rows, x2=140, size=12, label='Tres corrientes entre 1780 y 1860')
    return [('Goya, pintor de dos siglos', f1, 'Goya pasa del rococó amable de los tapices a la pintura más libre y amarga, anticipando el arte contemporáneo.'),
            ('Razón, sentimiento y realidad', f2, 'Tras la Revolución francesa, los artistas eligen entre la norma clásica, la pasión romántica o la denuncia realista.')]


T = dict(
    n=10, id='goya', titulo='Neoclasicismo, Goya, Romanticismo y Realismo', bloque='El arte de la era industrial', saberes=['B3', 'C1'],
    objetivo='Explicar el Neoclasicismo como arte de la razón y de la Revolución, analizar la obra de Goya en sus etapas y comentar los rasgos del Romanticismo y del Realismo en la pintura del siglo XIX.',
    flash=[
        'Neoclasicismo (hacia 1750-1820): imitación de Grecia y Roma, razón y orden; David (Juramento de los Horacios, 1784), Canova; Museo del Prado (Villanueva).',
        'Goya (1746-1828): tapices, retratos de corte, grabados (Caprichos, Desastres), El 3 de mayo (1814), Pinturas negras (1819-1823).',
        'Romanticismo: sentimiento, libertad, nacionalismo, lo sublime; Géricault (La balsa de la Medusa), Delacroix (La Libertad guiando al pueblo, 1830), Friedrich.',
        'Realismo (desde 1848): pintar la realidad social contemporánea; Courbet (Entierro en Ornans), Millet (Las espigadoras).',
        'El artista se independiza: academias, exposiciones, crítica y mercado sustituyen al mecenazgo.',
    ],
    cero=[
        'En pocas décadas Europa vive la Ilustración, la Revolución francesa y Napoleón: el arte cambia igual de rápido.',
        'Goya es el pintor que mejor muestra ese cambio: empieza pintando fiestas y acaba pintando pesadillas.',
        'Después, unos pintan sentimientos (románticos) y otros la realidad cotidiana (realistas).',
    ],
    fondo=[
        ('El Neoclasicismo', r'''<p>A mediados del siglo XVIII, frente a los excesos del rococó, la <b>Ilustración</b> propone un arte basado en la <b>razón</b>, el orden y la <b>Antigüedad clásica</b>, redescubierta en las excavaciones de <b>Pompeya y Herculano</b> y en los escritos de Winckelmann. Las <b>academias</b> fijan las normas. <b>Arquitectura</b>: órdenes clásicos, frontones, cúpulas, simetría: el Panteón de París, la Puerta de Alcalá (Sabatini) y el <b>Museo del Prado</b> de <b>Juan de Villanueva</b> (proyectado en 1785 como gabinete de ciencias). <b>Escultura</b>: <b>Canova</b> (<i>Paulina Bonaparte</i>, <i>Eros y Psique</i>), mármol pulido, belleza ideal. <b>Pintura</b>: <b>Jacques-Louis David</b>, pintor de la Revolución y de Napoleón: <i>El juramento de los Horacios</i> (1784), dibujo preciso, composición en friso, virtud cívica; <i>La muerte de Marat</i>.</p>'''),
        ('Goya', r'''<p><b>Francisco de Goya</b> (Fuendetodos, 1746 - Burdeos, 1828). <b>1.ª etapa</b>: <b>cartones para tapices</b> de la Real Fábrica (<i>El quitasol</i>, <i>La gallina ciega</i>): escenas amables, colores claros, influencia rococó. <b>2.ª</b>: retratista de la nobleza y la corte; pintor de cámara (1789): <b><i>La familia de Carlos IV</i></b> (1800), retrato colectivo sin adulación que recuerda <i>Las Meninas</i>; las <i>Majas</i>. Tras una grave enfermedad queda <b>sordo</b> (1793): crítica social en los grabados de <b><i>Los Caprichos</i></b> (1799). <b>3.ª</b>: la <b>Guerra de la Independencia</b>: <i>El 2 de mayo</i> y <b><i>El 3 de mayo de 1808 en Madrid</i></b> (1814), grabados de <i>Los desastres de la guerra</i>. <b>4.ª</b>: las <b>Pinturas negras</b> (1819-1823) en la Quinta del Sordo (<i>Saturno</i>), pesimismo, colores oscuros, pincelada violenta. Muere exiliado en Burdeos. Anticipa el <b>Romanticismo</b>, el <b>Impresionismo</b> y el <b>Expresionismo</b>.</p>'''),
        ('El Romanticismo', r'''<p>El <b>Romanticismo</b> (primera mitad del siglo XIX) exalta el <b>sentimiento</b>, la imaginación y la <b>libertad</b> individual frente a la razón y la norma; le atraen lo exótico, la Edad Media, el nacionalismo, la naturaleza salvaje y <b>lo sublime</b> (lo que sobrecoge). El <b>color</b> y la <b>pincelada</b> se imponen al dibujo; composiciones dinámicas en diagonal. <b>Géricault</b>: <i>La balsa de la Medusa</i> (1818-1819), un naufragio real convertido en drama humano. <b>Delacroix</b>: <b><i>La Libertad guiando al pueblo</i></b> (1830), alegoría de la revolución de julio. En el paisaje, <b>Friedrich</b> (<i>Caminante sobre un mar de nubes</i>), soledad ante la naturaleza; y en Inglaterra, <b>Turner</b> (luz y atmósfera) y Constable. En arquitectura domina el <b>historicismo</b> (neogótico: Parlamento de Londres).</p>'''),
        ('El Realismo', r'''<p>Tras las revoluciones de <b>1848</b>, el <b>Realismo</b> quiere pintar la <b>realidad contemporánea</b>, sin idealizar, incluidas la vida de campesinos y obreros, con una intención a menudo social. <b>Gustave Courbet</b> lo convierte en programa: <i>Entierro en Ornans</i> (escena de pueblo en formato de gran cuadro de historia), <i>Los picapedreros</i>; organizó su propia exposición al margen del Salón oficial (1855). <b>Jean-François Millet</b>: <i>Las espigadoras</i>, <i>El Ángelus</i>, dignidad del trabajo rural. <b>Daumier</b>, caricatura y crítica. La <b>escuela de Barbizon</b> pinta paisaje al aire libre, preparando el Impresionismo. La <b>fotografía</b> (1839) obliga a la pintura a replantearse su función.</p>
<div class="box trap"><b>Cuidado</b> Goya no pertenece a una sola corriente: pasa del rococó al neoclasicismo y anticipa el Romanticismo y el Expresionismo.</div>'''),
    ],
    reel='a-t10-goya', sim=('estilos', '¿Qué movimiento es?', 'Lee la descripción de una obra y decide si es Neoclasicismo, Romanticismo, Realismo o una etapa de Goya.'),
    ejemplos=[
        dict(t='El 3 de mayo', enun=r'''<p>Comenta <i>El 3 de mayo de 1808 en Madrid</i>.</p>''',
             sol=r'''<p>Óleo sobre lienzo (1814), Museo del Prado, encargado tras la guerra. Representa los <b>fusilamientos</b> de madrileños por las tropas francesas tras el levantamiento del 2 de mayo. <b>Composición</b>: a la derecha, el pelotón de soldados de espaldas, sin rostro, en línea, una máquina de matar; a la izquierda, las víctimas. Un <b>farol</b> en el suelo ilumina con violencia al protagonista de <b>camisa blanca</b> que abre los brazos como un Cristo (estigmas en las manos). Colores oscuros con contraste de luz, pincelada suelta, cadáveres en escorzo. Goya no pinta héroes, sino el <b>horror</b> y la injusticia de la guerra: anticipa el Romanticismo y el <i>Guernica</i>.</p>'''),
        dict(t='Libertad', enun=r'''<p>¿Por qué <i>La Libertad guiando al pueblo</i> es una obra romántica?</p>''',
             sol=r'''<p>Delacroix (1830, Louvre) pinta un acontecimiento contemporáneo, la revolución de julio de 1830, con <b>exaltación</b>: una mujer alegórica, la Libertad con gorro frigio y bandera tricolor, avanza sobre una barricada seguida de gentes de distintas clases (un burgués con chistera, un obrero, un niño). <b>Composición piramidal</b> dinámica que avanza hacia el espectador, cadáveres en primer plano, humo, <b>color</b> vibrante con el rojo, el blanco y el azul repetidos. Exalta la libertad, la nación y la emoción colectiva: rasgos románticos.</p>'''),
        dict(t='Neoclásico', enun=r'''<p>Relaciona <i>El juramento de los Horacios</i> con la Ilustración.</p>''',
             sol=r'''<p>David (1784, Louvre) toma un episodio de la historia de Roma: tres hermanos juran ante su padre luchar por la patria. Composición <b>en friso</b>, ritmo de tres arcos al fondo, figuras como estatuas, <b>dibujo</b> nítido, colores limitados, luz clara. Contrapone la firmeza de los hombres (líneas rectas) y el dolor de las mujeres (curvas). Mensaje de <b>virtud cívica</b>, sacrificio por el bien común y razón: valores ilustrados que alimentaron la Revolución francesa poco después.</p>'''),
    ],
    test=[
        dict(q='Las Pinturas negras se pintaron en…', o=[
            ('La Quinta del Sordo', True, '1819-1823.'),
            ('El Palacio Real', False, 'No.'),
            ('Burdeos', False, 'No.'),
            ('Zaragoza', False, 'No.')]),
        dict(q='El Museo del Prado lo proyectó…', o=[
            ('Juan de Villanueva', True, 'Neoclasicismo, 1785.'),
            ('Sabatini', False, 'Puerta de Alcalá.'),
            ('Juan de Herrera', False, 'No.'),
            ('Gaudí', False, 'No.')]),
        dict(q='La balsa de la Medusa es de…', o=[
            ('Géricault', True, 'Romanticismo.'),
            ('Delacroix', False, 'No.'),
            ('David', False, 'No.'),
            ('Courbet', False, 'No.')]),
        dict(q='El Realismo pinta sobre todo…', o=[
            ('La vida contemporánea, incluida la de los humildes', True, 'Courbet, Millet.'),
            ('Mitología', False, 'No.'),
            ('Escenas de la Edad Media', False, 'Romanticismo.'),
            ('Sueños', False, 'Surrealismo.')]),
    ],
    trucos=['Goya en cuatro etapas: tapices, corte, guerra, pinturas negras.', 'Dibujo = Neoclasicismo; color y emoción = Romanticismo; vida real = Realismo.', 'Relaciona El 3 de mayo con el Guernica.'],
    errores=['Llamar neoclásico a todo Goya.', 'Confundir Romanticismo con «temas de amor».', 'Olvidar el papel de la fotografía.'],
    videos=[('LRxoOGVZdYY', 'Goya para Selectividad', 'Carolina Tellez')],
    mas=r'''<p>La <a href="https://fundaciongoyaenaragon.es/" rel="noopener" target="_blank">Fundación Goya en Aragón</a> tiene un catálogo de toda su obra. Busca dos grabados de <i>Los Caprichos</i> y explica qué critican.</p>''',
)
