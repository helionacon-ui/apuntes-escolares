from svgs import *
from ._fig import tabla
import math


def figs():
    # círculo cromático de 6 colores con complementarios
    cols = [('#e11d48', 'rojo'), ('#f97316', 'naranja'), ('#eab308', 'amarillo'), ('#16a34a', 'verde'), ('#2563eb', 'azul'), ('#7c3aed', 'violeta')]
    cx, cy, R = 150, 130, 95
    b = ''
    for i, (c, n) in enumerate(cols):
        a0, a1 = math.radians(-90 + 60 * i - 30), math.radians(-90 + 60 * i + 30)
        x0, y0, x1, y1 = cx + R * math.cos(a0), cy + R * math.sin(a0), cx + R * math.cos(a1), cy + R * math.sin(a1)
        b += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f} Z" fill="{c}" opacity=".85" stroke="var(--bg,#fff)" stroke-width="2"/>'
        am = math.radians(-90 + 60 * i)
        b += txt(cx + (R + 18) * math.cos(am), cy + (R + 18) * math.sin(am) + 4, n, FG, 11)
    b += f'<circle cx="{cx}" cy="{cy}" r="30" fill="var(--bg,#fff)"/>'
    b += line(cx, cy - R + 10, cx, cy + R - 10, FG, 1.5, '4 3')
    b += txt(280, 60, 'Primarios: rojo, amarillo, azul', FG, 11.5, 'start', True) + txt(280, 80, 'Secundarios: naranja, verde, violeta', FG, 11.5, 'start')
    b += txt(280, 110, 'Complementarios: opuestos', C4, 11.5, 'start', True) + txt(280, 128, '(rojo-verde, azul-naranja,', MU, 11, 'start') + txt(280, 144, 'amarillo-violeta)', MU, 11, 'start')
    b += txt(280, 175, 'Juntos se exaltan: los usan', MU, 11, 'start') + txt(280, 191, 'Monet, Van Gogh, los fauvistas', MU, 11, 'start')
    f1 = svg(470, 250, b, 'Círculo cromático y colores complementarios')
    rows = [('Cézanne', 'volúmenes geométricos → cubismo', AC), ('Van Gogh', 'color y pincelada expresivos → expresionismo', C4), ('Gauguin', 'color plano, primitivismo → fauvismo', C6),
            ('Seurat', 'puntillismo, mezcla óptica', C3), ('Toulouse-Lautrec', 'vida nocturna, cartel', C5)]
    f2 = tabla(rows, x2=150, size=12, label='Los postimpresionistas y sus herederos')
    return [('El color de los impresionistas', f1, 'Los impresionistas pintan las sombras con colores complementarios y yuxtaponen pinceladas que el ojo mezcla.'),
            ('Después del Impresionismo', f2, 'Cada postimpresionista abre un camino que seguirán las vanguardias del siglo XX.')]


T = dict(
    n=11, id='impresionismo', titulo='Impresionismo, arquitectura del hierro y Modernismo', bloque='El arte de la era industrial', saberes=['B3', 'C1', 'C2', 'D1'],
    objetivo='Explicar la revolución del Impresionismo y los caminos del Postimpresionismo, analizar la arquitectura de los nuevos materiales y el urbanismo del siglo XIX, y comentar el Modernismo con Gaudí y el modernismo de Cartagena.',
    flash=[
        'Impresionismo (primera exposición, 1874): pintar al aire libre la luz y el instante; pincelada suelta, colores puros, sombras de color.',
        'Monet (Impresión, sol naciente, 1872), Renoir, Degas, Pissarro, Berthe Morisot, Mary Cassatt; escultura: Rodin.',
        'Postimpresionismo: Cézanne, Van Gogh, Gauguin, Seurat; preparan las vanguardias.',
        'Arquitectura del hierro y el cristal: Palacio de Cristal (1851), Torre Eiffel (1889); Escuela de Chicago y el rascacielos.',
        'Modernismo (hacia 1890-1910): línea curva y naturaleza; Gaudí (Sagrada Familia, Casa Batlló); en Cartagena, Víctor Beltrí (Palacio Aguirre, Casa Cervantes).',
    ],
    cero=[
        'La industria trae trenes, fábricas y nuevos materiales: el hierro, el acero y el cristal.',
        'Los impresionistas salen del taller con tubos de pintura y pintan lo que ven en un momento concreto.',
        'Cartagena, enriquecida por la minería, se llenó de edificios modernistas a principios del siglo XX.',
    ],
    fondo=[
        ('El Impresionismo', r'''<p>Un grupo de pintores rechazados por el Salón oficial expone por su cuenta en <b>1874</b>; un crítico los llamó «impresionistas» a partir del cuadro de <b>Monet</b> <i>Impresión, sol naciente</i> (1872). Pintan <b>al aire libre</b> (<i>plein air</i>), con los nuevos tubos de pintura, para captar la <b>luz</b> cambiante y el <b>instante</b>. Rasgos: <b>pincelada suelta</b> y visible, <b>colores puros</b> yuxtapuestos que el ojo mezcla, <b>sombras coloreadas</b> (no negras), desaparición del dibujo, temas cotidianos (paisajes, ocio burgués, la ciudad moderna). Influyen la <b>fotografía</b> (encuadres cortados) y la estampa japonesa. <b>Monet</b>: series de la catedral de Ruan y los nenúfares. <b>Renoir</b>: <i>Baile en el Moulin de la Galette</i>. <b>Degas</b>: bailarinas, encuadres audaces. <b>Berthe Morisot</b> y <b>Mary Cassatt</b>: escenas íntimas, mirada femenina. En escultura, <b>Rodin</b> (<i>El pensador</i>, <i>Los burgueses de Calais</i>): superficies rugosas que vibran con la luz.</p>'''),
        ('El Postimpresionismo', r'''<p>En la década de 1880 varios pintores parten del Impresionismo para superarlo. <b>Cézanne</b> reduce la naturaleza a <b>cilindros, esferas y conos</b> y combina varios puntos de vista (<i>Los jugadores de cartas</i>, la montaña Sainte-Victoire): abre el camino al <b>cubismo</b>. <b>Van Gogh</b> usa el color y la pincelada para expresar emociones (<i>La noche estrellada</i>, 1889): precursor del <b>expresionismo</b>. <b>Gauguin</b>, en Bretaña y Tahití, emplea colores planos y arbitrarios y busca lo primitivo: anuncia el <b>fauvismo</b>. <b>Seurat</b> aplica la teoría del color con pequeños puntos (<b>puntillismo</b>: <i>Tarde de domingo en la isla de la Grande Jatte</i>). <b>Toulouse-Lautrec</b> retrata la noche de Montmartre y renueva el cartel.</p>'''),
        ('Arquitectura y urbanismo del siglo XIX', r'''<p>La Revolución Industrial aporta <b>hierro</b> fundido, <b>acero</b>, <b>cristal</b> y después <b>hormigón armado</b>, que permiten construir rápido, con piezas prefabricadas y grandes luces: estaciones, mercados, puentes, invernaderos. El <b>Palacio de Cristal</b> de Londres (Paxton, 1851) y la <b>Torre Eiffel</b> (1889) para las exposiciones universales. En España, el Palacio de Cristal del Retiro y la estación de Atocha. En Chicago, tras el incendio de 1871, la <b>Escuela de Chicago</b> (Sullivan: «la forma sigue a la función») crea el <b>rascacielos</b> con estructura de acero y ascensor. El crecimiento de las ciudades lleva a los <b>ensanches</b> de plano ortogonal (Barcelona, Cerdà, 1859) y a la reforma de París (Haussmann).</p>'''),
        ('El Modernismo', r'''<p>Hacia 1890-1910 surge en Europa un estilo decorativo llamado Art Nouveau, <b>Modernismo</b> en España: líneas <b>curvas</b> y asimétricas inspiradas en la naturaleza, uso de nuevos materiales (hierro forjado, vidrio) junto a los artesanales (cerámica, mosaico), y unión de arquitectura y artes decorativas. En Barcelona, <b>Antoni Gaudí</b> crea una arquitectura orgánica y estructural: arcos parabólicos y catenarios, columnas inclinadas, <i>trencadís</i>: <b>Sagrada Familia</b> (desde 1883), Casa Batlló, <b>Casa Milà</b> (La Pedrera), Park Güell. Domènech i Montaner: Palau de la Música Catalana. En <b>Cartagena</b>, la riqueza de la minería de la sierra de Cartagena-La Unión financió obras de <b>Víctor Beltrí</b>: el <b>Palacio Aguirre</b> (1898-1901, hoy Museo Regional de Arte Moderno), la <b>Casa Cervantes</b>, la Casa Maestre o el Gran Hotel; y en La Unión, su Mercado Público (1901), sede del Festival del Cante de las Minas.</p>
<div class="box trap"><b>Cuidado</b> Impresionismo no es «pintar borroso»: es analizar la luz y el color de forma casi científica.</div>'''),
    ],
    reel='a-t11-impresionismo', sim=('color', 'Colores complementarios', 'Elige un color del círculo cromático: verás su complementario y cómo cambia al ponerlos juntos (contraste simultáneo).'),
    ejemplos=[
        dict(t='Impresión', enun=r'''<p>Comenta <i>Impresión, sol naciente</i> de Monet.</p>''',
             sol=r'''<p>Óleo sobre lienzo (1872), Museo Marmottan, París. Vista del puerto de Le Havre al amanecer entre la bruma. <b>Pincelada</b> rápida y suelta, casi sin dibujo; los barcos son manchas oscuras. El <b>sol</b> naranja y su reflejo en el agua resaltan sobre los azules y grises: contraste de <b>complementarios</b>. Interesa la <b>atmósfera</b> y el instante, no el detalle. Expuesto en 1874, dio nombre al movimiento de forma burlona. Rompe con la pintura académica: tema sin importancia, acabado «inacabado».</p>'''),
        dict(t='Torre Eiffel', enun=r'''<p>¿Por qué la Torre Eiffel fue polémica y hoy es un símbolo?</p>''',
             sol=r'''<p>Construida por la empresa de Gustave Eiffel para la Exposición Universal de 1889 (centenario de la Revolución). Estructura de <b>hierro pudelado</b> con miles de piezas prefabricadas unidas con remaches, montada en unos dos años; con unos 300 m fue el edificio más alto del mundo hasta 1930. Muchos artistas la criticaron por fea e industrial, sin decoración ni utilidad clara. Hoy es el símbolo de París y de la <b>arquitectura de ingeniería</b>: muestra que la belleza puede nacer de la estructura y la técnica.</p>'''),
        dict(t='Casa Batlló', enun=r'''<p>Señala los rasgos modernistas de la Casa Batlló de Gaudí.</p>''',
             sol=r'''<p>Reforma de un edificio del Paseo de Gracia (1904-1906). Fachada <b>ondulante</b> revestida de <i>trencadís</i> y discos de cerámica de colores que recuerdan el agua; balcones como máscaras y columnas como huesos; el tejado como el lomo de un <b>dragón</b> (relación con la leyenda de San Jorge). Interior sin líneas rectas, patio de luces con azulejos que cambian de tono para repartir la luz. Une <b>naturaleza</b>, simbolismo, artesanía y función: la esencia del Modernismo.</p>'''),
    ],
    test=[
        dict(q='La primera exposición impresionista fue en…', o=[
            ('1874', True, 'París.'),
            ('1851', False, 'Palacio de Cristal.'),
            ('1889', False, 'Torre Eiffel.'),
            ('1907', False, 'Señoritas de Avignon.')]),
        dict(q='Quien reduce la naturaleza a cilindros, esferas y conos es…', o=[
            ('Cézanne', True, 'Precursor del cubismo.'),
            ('Van Gogh', False, 'No.'),
            ('Monet', False, 'No.'),
            ('Seurat', False, 'No.')]),
        dict(q='El Palacio Aguirre de Cartagena es obra de…', o=[
            ('Víctor Beltrí', True, 'Modernismo, 1898-1901.'),
            ('Gaudí', False, 'No.'),
            ('Rafael Moneo', False, 'No.'),
            ('Domènech i Montaner', False, 'No.')]),
        dict(q='«La forma sigue a la función» es un lema de…', o=[
            ('Louis Sullivan', True, 'Escuela de Chicago.'),
            ('Gaudí', False, 'No.'),
            ('Eiffel', False, 'No.'),
            ('Haussmann', False, 'No.')]),
    ],
    trucos=['Impresionismo = luz + instante + pincelada suelta + sombras de color.', 'Asocia cada postimpresionista con la vanguardia que inspira.', 'Usa el modernismo cartagenero como ejemplo regional.'],
    errores=['Confundir Monet y Manet.', 'Llamar impresionista a Van Gogh.', 'Decir que el Modernismo solo existe en Barcelona.'],
    videos=[('f55RXqGIkPM', 'El Impresionismo: características generales', 'Ignacio Sobrón')],
    mas=r'''<p>Recorre la <a href="https://turismo.cartagena.es/itinerario_modernista.asp" rel="noopener" target="_blank">ruta modernista de Cartagena</a>. Elige un edificio de Víctor Beltrí y describe tres rasgos modernistas de su fachada.</p>''',
)
