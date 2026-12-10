from svgs import *
from ._fig import tabla


def figs():
    rows = [('Plateresco', 'decoración menuda sobre la fachada; Universidad de Salamanca', C4), ('Purismo', 'clasicismo italiano; Palacio de Carlos V (Granada)', AC),
            ('Herreriano', 'austeridad y geometría; El Escorial (1563-1584)', MU), ('Escultura', 'madera policromada: Berruguete, Juni', C3),
            ('Pintura', 'Juan de Juanes, Morales, Sofonisba Anguissola, El Greco', C5), ('Murcia', 'torre de la catedral (1.º cuerpo), capilla de los Junterones', C6)]
    f1 = tabla(rows, x2=120, size=12, label='El Renacimiento en España')
    # El Escorial: planta esquemática en parrilla
    b = f'<rect x="40" y="20" width="360" height="250" fill="none" stroke="{MU}" stroke-width="2.5"/>'
    b += f'<rect x="150" y="20" width="140" height="70" fill="{C2}" opacity=".12" stroke="{C2}"/>' + txt(220, 60, 'Patio de los Reyes', C2, 11)
    b += f'<rect x="150" y="90" width="140" height="130" fill="{AC}" opacity=".16" stroke="{AC}"/>' + txt(220, 150, 'Basílica', AC, 13, 'middle', True)
    b += f'<circle cx="220" cy="165" r="26" fill="none" stroke="{AC}" stroke-width="1.5"/>' + txt(220, 196, 'cúpula', AC, 10)
    b += f'<rect x="185" y="220" width="70" height="50" fill="{C4}" opacity=".18" stroke="{C4}"/>' + txt(220, 250, 'palacio', C4, 10.5)
    b += txt(220, 290, 'mango: palacio de Felipe II detrás del altar mayor', C4, 10.5)
    for x0, nom, c in ((40, 'Convento', C3), (290, 'Colegio y palacio', C5)):
        b += f'<rect x="{x0}" y="20" width="110" height="250" fill="{c}" opacity=".08"/>'
        for i in range(2):
            for j in range(2):
                b += f'<rect x="{x0 + 14 + i * 46}" y="{40 + j * 70}" width="36" height="52" fill="none" stroke="{c}"/>'
        b += f'<rect x="{x0 + 14}" y="180" width="82" height="70" fill="none" stroke="{c}"/>' + txt(x0 + 55, 266, nom, c, 11, 'middle', True)
    f2 = svg(440, 300, b, 'Planta simplificada del Monasterio de El Escorial')
    return [('Tres fases', f1, 'Del adorno plateresco a la desnudez herreriana: España adapta el Renacimiento a su manera.'),
            ('El Escorial', f2, 'Monasterio, palacio, panteón real y colegio en un solo edificio cuadriculado, símbolo de la monarquía de Felipe II.')]


T = dict(
    n=8, id='espana16', titulo='Renacimiento en España y El Greco', bloque='Renacimiento y Barroco', saberes=['B2', 'C2', 'D1'],
    objetivo='Distinguir las etapas de la arquitectura renacentista española, analizar El Escorial como símbolo de la monarquía, comentar la escultura en madera y la pintura de El Greco, y reconocer el Renacimiento en Murcia.',
    flash=[
        'Llegada tardía y mezclada con lo gótico; etapas: plateresco (hacia 1500-1530), purismo (1530-1560), herreriano (desde 1560).',
        'Plateresco: decoración menuda «de platero» sobre fachadas: Universidad de Salamanca, San Marcos de León.',
        'Purismo: Palacio de Carlos V en la Alhambra (Pedro Machuca, desde 1527), con patio circular.',
        'El Escorial (1563-1584): Juan Bautista de Toledo y Juan de Herrera; desornamentación, sobriedad, simetría.',
        'El Greco (1541-1614): formación veneciana, manierismo, figuras alargadas, colores fríos, espiritualidad (Entierro del señor de Orgaz).',
    ],
    cero=[
        'En España el gótico duró mucho: el Renacimiento llegó primero como adorno sobre edificios de estructura gótica.',
        'Felipe II quería un edificio que fuera a la vez templo, tumba de sus padres y palacio: El Escorial.',
        'El Greco, nacido en Creta, encontró en Toledo su sitio para pintar visiones místicas.',
    ],
    fondo=[
        ('Arquitectura: del plateresco a Herrera', r'''<p>El Renacimiento llega a España a finales del siglo XV y convive con el gótico. El <b>plateresco</b> aplica decoración italiana (grutescos, medallones, candelieri) de forma menuda, como un trabajo de platero, sobre fachadas que funcionan como un tapiz: <b>fachada de la Universidad de Salamanca</b>, Hospital de Santa Cruz de Toledo. El <b>purismo</b> (segundo tercio del siglo XVI) asimila la estructura clásica: <b>Palacio de Carlos V</b> en Granada (Pedro Machuca), planta cuadrada con patio circular de dos órdenes; catedrales de Granada y Jaén (Diego de Siloé, Vandelvira). El <b>estilo herreriano</b> culmina en <b>El Escorial</b>: geometría, desornamentación, granito, simetría, chapiteles de pizarra; modelo para edificios oficiales durante un siglo.</p>'''),
        ('El Escorial', r'''<p>Fundado por <b>Felipe II</b> para conmemorar la victoria de San Quintín (1557) y servir de panteón a Carlos V. Lo inició <b>Juan Bautista de Toledo</b> (1563) y lo terminó <b>Juan de Herrera</b> (1584). Planta rectangular en <b>parrilla</b> con un eje central: Patio de los Reyes, <b>basílica</b> de planta centralizada con cúpula y, detrás del altar, el <b>palacio</b> del rey, que podía seguir la misa desde su dormitorio. A un lado, el convento; al otro, el colegio y el palacio. Exteriores de granito casi sin decoración, de proporciones grandiosas: expresa la monarquía católica, la austeridad y el espíritu de la Contrarreforma.</p>'''),
        ('Escultura y pintura', r'''<p>La escultura española prefiere la <b>madera policromada</b> para retablos y sillerías, con fines religiosos. <b>Alonso Berruguete</b> (formado en Italia) da a sus figuras una expresividad nerviosa y manierista (retablo de San Benito, Valladolid); <b>Juan de Juni</b>, francés, crea figuras monumentales y dramáticas (<i>Santo Entierro</i>). En pintura destacan Juan de Juanes (influencia de Rafael), Luis de Morales «el Divino» (devoción intimista) y los retratistas de corte: <b>Alonso Sánchez Coello</b> y <b>Sofonisba Anguissola</b>, pintora italiana llamada por Felipe II, que retrató a la familia real.</p>'''),
        ('El Greco y el Renacimiento en Murcia', r'''<p><b>Doménikos Theotokópoulos, El Greco</b> (Creta, 1541 - Toledo, 1614), se formó como pintor de iconos, luego en Venecia (color de Tiziano) y en Roma (Miguel Ángel, Manierismo). Tras no convencer a Felipe II en El Escorial, se estableció en <b>Toledo</b>. Su estilo: figuras muy <b>alargadas</b>, colores fríos y ácidos, luz irreal, espacio sin profundidad, división entre el mundo terrenal y el celestial: <b><i>El entierro del señor de Orgaz</i></b> (1586-1588, iglesia de Santo Tomé), <i>El caballero de la mano en el pecho</i>, <i>La Trinidad</i>. En <b>Murcia</b>, el primer cuerpo de la <b>torre de la catedral</b> (iniciada en 1521) y la <b>capilla de los Junterones</b> muestran la llegada de las formas renacentistas italianas a través de artistas como los Florentino y Jerónimo Quijano.</p>
<div class="box trap"><b>Cuidado</b> El Greco no deforma por un defecto en la vista: alarga las figuras para expresar espiritualidad, como los manieristas.</div>'''),
    ],
    reel='a-t8-espana16', sim=('canon', 'El canon de la figura', 'Cambia el número de cabezas de una figura y compara los cánones de Policleto, Lisipo, el Renacimiento y El Greco.'),
    ejemplos=[
        dict(t='Fachada plateresca', enun=r'''<p>¿Por qué la fachada de la Universidad de Salamanca se considera plateresca?</p>''',
             sol=r'''<p>Es un gran <b>paño decorativo</b> rectangular (hacia 1520-1530) sobre una puerta doble con arcos carpaneles, organizado en tres cuerpos con calles separadas por pilastras. Toda la superficie está cubierta de decoración menuda en relieve: <b>grutescos</b>, medallones con retratos (los Reyes Católicos), escudos (de Carlos V), veneras y la famosa rana. La decoración es italiana, pero su uso como tapiz sobre una estructura que no es clásica y su minuciosidad recuerdan el trabajo de los <b>plateros</b>. Exalta la monarquía y la universidad.</p>'''),
        dict(t='El entierro del señor de Orgaz', enun=r'''<p>Comenta la composición de <i>El entierro del señor de Orgaz</i>.</p>''',
             sol=r'''<p>Óleo sobre lienzo (1586-1588), Santo Tomé de Toledo. Representa un <b>milagro</b>: San Agustín y San Esteban bajan del cielo para enterrar al señor de Orgaz (muerto en 1323). Dos <b>zonas</b>: abajo, el mundo terrenal, con un friso de caballeros toledanos retratados con realismo, colores sobrios, negro y blanco de las golas; arriba, la gloria celestial, con figuras <b>alargadas</b>, nubes, luces irreales y colores brillantes. Un ángel lleva el alma a Cristo. Composición en forma de cruz o de dos niveles, sin profundidad. El niño que señala es el hijo del pintor. Mensaje contrarreformista: las buenas obras se premian con la salvación.</p>'''),
        dict(t='El Escorial', enun=r'''<p>Relaciona la arquitectura de El Escorial con la monarquía de Felipe II.</p>''',
             sol=r'''<p>Su <b>austeridad</b> y <b>geometría</b> (granito, casi sin decoración, simetría, chapiteles de pizarra) reflejan el espíritu de la <b>Contrarreforma</b> y el carácter del rey, que vigiló la obra. La <b>unión</b> de templo, palacio, panteón y monasterio expresa la alianza entre la monarquía y la Iglesia católica. Su emplazamiento junto a Madrid, nueva capital, y su grandeza imponen la imagen de un Imperio universal. Su modelo, el herreriano, se repitió en edificios oficiales del siglo XVII (Plaza Mayor de Madrid).</p>'''),
    ],
    test=[
        dict(q='El Palacio de Carlos V en Granada es obra de…', o=[
            ('Pedro Machuca', True, 'Purismo, desde 1527.'),
            ('Juan de Herrera', False, 'El Escorial.'),
            ('Diego de Siloé', False, 'Catedral de Granada.'),
            ('Gil de Siloé', False, 'Gótico.')]),
        dict(q='El estilo herreriano se caracteriza por…', o=[
            ('La desornamentación y la geometría', True, 'Austeridad.'),
            ('La decoración menuda', False, 'Plateresco.'),
            ('Las columnas salomónicas', False, 'Barroco.'),
            ('El arco apuntado', False, 'Gótico.')]),
        dict(q='El Greco se estableció en…', o=[
            ('Toledo', True, 'Desde 1577.'),
            ('Sevilla', False, 'No.'),
            ('Valladolid', False, 'No.'),
            ('Murcia', False, 'No.')]),
        dict(q='La escultura renacentista española prefiere…', o=[
            ('La madera policromada', True, 'Religiosa.'),
            ('El bronce', False, 'Poco usado.'),
            ('El mármol blanco', False, 'Más italiano.'),
            ('El hierro', False, 'No.')]),
    ],
    trucos=['Tres etapas: plateresco (adorno), purismo (estructura), herreriano (desnudez).', 'El Greco: alargamiento, luz irreal, dos mundos.', 'Cita la torre de la catedral de Murcia y sus diferentes estilos.'],
    errores=['Decir que El Escorial es barroco.', 'Confundir el plateresco con el gótico isabelino.', 'Atribuir a El Greco un estilo realista.'],
    videos=[('zw3dpLGkUR4', 'El entierro del señor de Orgaz, de El Greco', 'La Galería - Arte y Cultura')],
    mas=r'''<p>Busca en el <a href="https://www.museodelprado.es/coleccion/obras-de-arte" rel="noopener" target="_blank">Museo del Prado</a> <i>El caballero de la mano en el pecho</i> y un retrato de Sofonisba Anguissola. Compara cómo representan a sus modelos.</p>''',
)
