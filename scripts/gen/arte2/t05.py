from svgs import *
import math


def figs():
    # planta de iglesia de peregrinación en cruz latina con girola
    b = ''
    b += f'<rect x="160" y="20" width="60" height="230" fill="{AC}" opacity=".14" stroke="{AC}"/>'  # nave central
    b += f'<rect x="135" y="20" width="25" height="230" fill="{AC}" opacity=".07" stroke="{AC}"/><rect x="220" y="20" width="25" height="230" fill="{AC}" opacity=".07" stroke="{AC}"/>'
    b += f'<rect x="60" y="150" width="260" height="50" fill="{C2}" opacity=".14" stroke="{C2}"/>'  # transepto
    b += f'<path d="M160,250 L160,265 A30,30 0 0 0 220,265 L220,250" fill="{C4}" opacity=".18" stroke="{C4}"/>'  # ábside
    b += f'<path d="M135,250 L135,268 A55,55 0 0 0 245,268 L245,250" fill="none" stroke="{C4}" stroke-dasharray="4 3"/>'  # girola
    for a in (200, 270, 340):
        r = math.radians(a)
        x, y = 190 + 68 * math.cos(r), 268 - 68 * math.sin(r)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{C3}" opacity=".25" stroke="{C3}"/>'
    for y in range(35, 150, 23):
        b += f'<rect x="157" y="{y}" width="6" height="6" fill="{FG}"/><rect x="217" y="{y}" width="6" height="6" fill="{FG}"/>'
    b += txt(190, 90, 'nave', AC, 12, 'middle', True) + txt(190, 104, 'central', AC, 12, 'middle', True)
    b += txt(112, 60, 'naves', AC, 11, 'end') + txt(112, 74, 'laterales', AC, 11, 'end')
    b += txt(90, 145, 'transepto', C2, 12, 'middle', True) + txt(190, 180, 'crucero', C2, 11)
    b += txt(270, 290, 'girola y', C4, 11.5, 'start', True) + txt(270, 304, 'absidiolos', C3, 11.5, 'start', True)
    b += txt(190, 14, '▼ entrada (oeste): pórtico', MU, 10.5) + txt(330, 60, 'orientada:', MU, 10.5, 'start') + txt(330, 74, 'cabecera al este', MU, 10.5, 'start')
    f1 = svg(440, 330, b, 'Planta de una iglesia románica de peregrinación')
    # sección: bóveda de cañón, arcos fajones, contrafuertes, tribuna
    b = ''
    b += f'<path d="M150,190 L150,90 A60,60 0 0 1 270,90 L270,190" fill="{AC}" fill-opacity=".1" stroke="{AC}" stroke-width="2.5"/>'
    b += f'<path d="M90,190 L90,120 Q110,80 150,90" fill="none" stroke="{C2}" stroke-width="2"/><path d="M330,190 L330,120 Q310,80 270,90" fill="none" stroke="{C2}" stroke-width="2"/>'
    b += f'<rect x="70" y="100" width="20" height="90" fill="{C4}" opacity=".3" stroke="{C4}"/><rect x="330" y="100" width="20" height="90" fill="{C4}" opacity=".3" stroke="{C4}"/>'
    b += line(150, 130, 270, 130, MU, 1, '3 3') + f'<rect x="196" y="100" width="12" height="20" rx="6" fill="{FG}" opacity=".4"/>'
    b += txt(210, 30, 'bóveda de cañón con arcos fajones', AC, 12, 'middle', True)
    b += txt(60, 215, 'contrafuertes y muros gruesos', C4, 11.5, 'start', True) + txt(120, 76, 'tribuna', C2, 11.5, 'end', True)
    b += txt(215, 152, 'ventanas pequeñas: poca luz', MU, 10.5)
    f2 = svg(420, 228, b, 'Sección de una iglesia románica')
    return [('La planta de peregrinación', f1, 'La girola permitía a los peregrinos rodear el altar y visitar las reliquias sin interrumpir el culto.'),
            ('Sección: el peso de la piedra', f2, 'La bóveda de piedra empuja hacia fuera: muros gruesos, contrafuertes y pocas ventanas.')]


T = dict(
    n=5, id='romanico', titulo='El arte románico', bloque='El arte medieval', saberes=['B1', 'C1'],
    objetivo='Explicar el románico como primer estilo internacional europeo, analizar la arquitectura de las iglesias de peregrinación y comentar la escultura monumental y la pintura con su sentido didáctico y simbólico.',
    flash=[
        'Siglos XI-XII; difusión por monasterios (Cluny) y el Camino de Santiago; arte religioso y rural.',
        'Arquitectura: piedra, bóveda de cañón y de arista, arco de medio punto, muros gruesos, contrafuertes, poca luz.',
        'Iglesia de peregrinación: cruz latina, tribuna, girola con absidiolos (Santiago de Compostela, Frómista, San Isidoro).',
        'Escultura en portadas y capiteles, adaptada al marco; tímpano con Pantocrátor, tetramorfos y Juicio Final.',
        'Pintura al fresco y sobre tabla: colores planos, contornos negros, perspectiva jerárquica (Pantocrátor de Taüll, 1123).',
    ],
    cero=[
        'Imagina una sociedad feudal, rural y muy religiosa: la iglesia era el edificio más importante del pueblo.',
        'La mayoría no sabía leer: las imágenes de las portadas y los muros eran la «Biblia de los pobres».',
        'El románico es sólido y oscuro: parece una fortaleza de Dios.',
    ],
    fondo=[
        ('Contexto y arquitectura', r'''<p>El <b>románico</b> (siglos XI-XII) es el primer estilo común a buena parte de Europa. Lo difunden las órdenes monásticas (<b>Cluny</b>) y las <b>peregrinaciones</b> (Camino de Santiago). Su arquitectura sustituye la madera por la <b>piedra</b> para cubrir las iglesias con <b>bóvedas</b>: de <b>cañón</b> reforzada con <b>arcos fajones</b> en la nave y de <b>arista</b> en las laterales; en el crucero, cúpula sobre trompas o pechinas, a veces con <b>cimborrio</b>. Arco de <b>medio punto</b>. Los empujes de la bóveda exigen <b>muros gruesos</b>, <b>contrafuertes</b> exteriores y vanos pequeños: interiores <b>oscuros</b>, que favorecen el recogimiento. Pilares compuestos con columnas adosadas, capiteles decorados.</p>'''),
        ('Las iglesias de peregrinación', r'''<p>Para acoger a los peregrinos se crea un tipo de templo: planta de <b>cruz latina</b> de tres o cinco naves, <b>transepto</b> amplio, <b>tribuna</b> sobre las naves laterales (aumenta el espacio y contrarresta empujes) y cabecera con <b>girola</b> y <b>absidiolos</b> para las reliquias. Ejemplos: <b>Santiago de Compostela</b> (desde 1075), Saint-Sernin de Toulouse. En España destacan <b>San Martín de Frómista</b> (Palencia), modelo de románico pleno, <b>San Isidoro de León</b> y la catedral de Jaca. En Cataluña, las iglesias del valle de Boí (<b>Sant Climent de Taüll</b>) siguen el románico lombardo, con decoración de arquillos ciegos y bandas.</p>'''),
        ('Escultura', r'''<p>La escultura es <b>monumental</b>: está subordinada a la arquitectura y <b>se adapta al marco</b> (ley del marco) de tímpanos, arquivoltas, capiteles y canecillos. Es <b>didáctica</b> y simbólica: el <b>tímpano</b> suele representar al <b>Pantocrátor</b> (Cristo en majestad dentro de una mandorla) rodeado del <b>tetramorfos</b> (los símbolos de los evangelistas), o el Juicio Final. Figuras <b>hieráticas</b>, frontales, con <b>perspectiva jerárquica</b> (el personaje más importante es el más grande), pliegues lineales y anatomía esquemática. Ejemplos: claustro de <b>Santo Domingo de Silos</b> (relieves de la Duda de Santo Tomás), Puerta de las Platerías en Santiago. La escultura exenta se limita a la <b>Virgen sedente</b> con el Niño (Theotokos, trono de Dios) y los crucificados vestidos (<b>Majestad Batlló</b>). Al final del siglo XII, el <b>Pórtico de la Gloria</b> del Maestro Mateo (1188) anuncia el gótico.</p>'''),
        ('Pintura', r'''<p>La pintura mural, al <b>fresco</b>, cubría ábsides y muros; sobre tabla se pintaban frontales de altar. Es <b>antinaturalista</b>: colores planos y vivos, contornos negros gruesos, figuras frontales e hieráticas, ausencia de profundidad y de luz real, fondos de bandas de color. El <b>Pantocrátor de Sant Climent de Taüll</b> (1123, hoy en el Museu Nacional d'Art de Catalunya) es el ejemplo más famoso: Cristo en mandorla bendiciendo con un libro con la inscripción <i>Ego sum lux mundi</i>, entre el alfa y la omega. En <b>San Isidoro de León</b>, el Panteón de los Reyes tiene un ciclo con escenas del Nuevo Testamento y un calendario agrícola.</p>
<div class="box trap"><b>Cuidado</b> El románico no es «tosco»: su falta de realismo es intencionada; quiere mostrar lo sagrado, no imitar la naturaleza.</div>'''),
    ],
    reel='a-t5-romanico', sim=('romgot', '¿Románico o gótico?', 'Lee el rasgo y decide a qué estilo pertenece. Aprenderás a distinguirlos en las láminas.'),
    ejemplos=[
        dict(t='San Martín de Frómista', enun=r'''<p>Comenta los elementos que hacen de San Martín de Frómista un modelo de románico pleno.</p>''',
             sol=r'''<p>Iglesia de hacia 1066-1100, en Palencia, en el Camino de Santiago. Planta basilical de <b>tres naves</b> con transepto que no sobresale y <b>tres ábsides</b> semicirculares. Cubierta con <b>bóveda de cañón</b> y arcos fajones; <b>cimborrio</b> octogonal sobre trompas en el crucero y dos torres cilíndricas en la fachada. Muros de sillar perfecto, <b>ajedrezado jaqués</b> en las impostas, canecillos y capiteles esculpidos. Muy restaurada a finales del siglo XIX, es un manual del estilo: equilibrio de volúmenes, solidez y sobriedad.</p>'''),
        dict(t='Tímpano', enun=r'''<p>Interpreta un tímpano con Pantocrátor y tetramorfos.</p>''',
             sol=r'''<p>En el centro, <b>Cristo Pantocrátor</b> («todopoderoso») sentado en un trono dentro de una <b>mandorla</b> (almendra de luz), bendiciendo con la derecha y con el libro en la izquierda: es el Cristo juez del fin de los tiempos, según el Apocalipsis. Alrededor, el <b>tetramorfos</b>: el hombre o ángel (Mateo), el león (Marcos), el toro (Lucas) y el águila (Juan). En las arquivoltas, a menudo los <b>24 ancianos</b> con instrumentos. Composición simétrica, perspectiva jerárquica y adaptación al semicírculo. Mensaje: quien entra en la iglesia entra en la casa de Dios y debe prepararse para el Juicio.</p>'''),
        dict(t='Pintura', enun=r'''<p>Señala cuatro rasgos de la pintura románica en el Pantocrátor de Taüll.</p>''',
             sol=r'''<p>1) <b>Frontalidad e hieratismo</b>: Cristo mira al fiel, inmóvil. 2) <b>Colores planos</b> y vivos sin modelado, separados por <b>contornos negros</b>. 3) <b>Ausencia de profundidad</b>: fondo de bandas horizontales de color, sin paisaje. 4) <b>Simetría</b> y <b>geometrización</b> del rostro y de los pliegues. Además, <b>perspectiva jerárquica</b>: Cristo domina sobre los evangelistas y apóstoles de los registros inferiores. Técnica: fresco sobre el ábside; hoy trasladado al MNAC de Barcelona.</p>'''),
    ],
    test=[
        dict(q='La girola es…', o=[
            ('Una nave que rodea el presbiterio', True, 'Para los peregrinos.'),
            ('Una torre sobre el crucero', False, 'Es el cimborrio.'),
            ('Un arco que refuerza la bóveda', False, 'Es el arco fajón.'),
            ('La entrada principal', False, 'No.')]),
        dict(q='La «ley del marco» significa que la escultura…', o=[
            ('Se adapta al espacio arquitectónico', True, 'Tímpanos, capiteles…'),
            ('Siempre es exenta', False, 'No.'),
            ('Tiene marco dorado', False, 'No.'),
            ('Es realista', False, 'No.')]),
        dict(q='El Pórtico de la Gloria es obra de…', o=[
            ('El Maestro Mateo', True, '1188, Santiago.'),
            ('Gislebertus', False, 'Autún.'),
            ('Giotto', False, 'Pintor gótico.'),
            ('Juan de Herrera', False, 'Renacimiento.')]),
        dict(q='El tetramorfos representa…', o=[
            ('A los cuatro evangelistas', True, 'Hombre, león, toro y águila.'),
            ('A los cuatro reyes magos', False, 'No.'),
            ('Las cuatro estaciones', False, 'No.'),
            ('Los cuatro ríos del paraíso', False, 'No.')]),
    ],
    trucos=['Románico = medio punto + cañón + muros gruesos + poca luz.', 'Iconografía básica: Pantocrátor, tetramorfos, Theotokos, Juicio Final.', 'Explica que la deformación es simbólica, no torpeza.'],
    errores=['Confundir el arco fajón (transversal) con los nervios góticos.', 'Decir que la pintura románica busca el realismo.', 'Olvidar el Camino de Santiago como vía de difusión.'],
    videos=[('jY0FEfPlzl4', 'Repasa el románico en 7 minutos', 'Menudo Historión')],
    mas=r'''<p>El <a href="https://www.museunacional.cat/es" rel="noopener" target="_blank">Museu Nacional d'Art de Catalunya</a> conserva los ábsides románicos del Pirineo. Busca el de Sant Climent de Taüll e identifica el Pantocrátor y los evangelistas.</p>''',
)
