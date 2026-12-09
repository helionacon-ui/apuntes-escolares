from svgs import *
from ._fig import tabla


def figs():
    b = ''
    # bóveda de cañón (arco extruido), de arista y cúpula, en esquema
    # cañón
    b += f'<path d="M20,150 L20,100 A50,50 0 0 1 120,100 L120,150" fill="none" stroke="{AC}" stroke-width="2.5"/>'
    b += f'<path d="M50,130 L50,80 A50,50 0 0 1 150,80 L150,130" fill="none" stroke="{AC}" stroke-width="1.2" opacity=".6"/>'
    b += line(20, 100, 50, 80, AC, 1) + line(120, 100, 150, 80, AC, 1) + line(70, 50, 100, 30, AC, 1)
    b += txt(85, 175, 'Bóveda de cañón', AC, 12, 'middle', True) + txt(85, 191, 'un arco prolongado', MU, 10.5)
    # arista
    b += f'<rect x="190" y="70" width="110" height="80" fill="none" stroke="{C2}" stroke-width="1.2"/>'
    b += line(190, 70, 300, 150, C2, 2.5) + line(300, 70, 190, 150, C2, 2.5)
    b += f'<path d="M190,70 Q245,30 300,70" fill="none" stroke="{C2}" stroke-width="1.2"/>'
    b += txt(245, 175, 'Bóveda de arista', C2, 12, 'middle', True) + txt(245, 191, 'dos cañones que se cruzan', MU, 10.5)
    # cúpula
    b += f'<path d="M340,140 A60,60 0 0 1 460,140" fill="{C3}" fill-opacity=".15" stroke="{C3}" stroke-width="2.5"/><ellipse cx="400" cy="140" rx="60" ry="12" fill="none" stroke="{C3}"/>'
    b += f'<circle cx="400" cy="82" r="7" fill="none" stroke="{C3}" stroke-width="2"/>' + txt(420, 76, 'óculo', C3, 10.5, 'start')
    b += txt(400, 175, 'Cúpula', C3, 12, 'middle', True) + txt(400, 191, 'un arco que gira', MU, 10.5)
    f1 = svg(480, 202, b, 'Bóvedas y cúpula romanas')
    rows = [('Teatro', 'semicircular; Cartagena (Augusto), Mérida', AC), ('Anfiteatro', 'elíptico, gladiadores; Coliseo, Itálica', C4), ('Circo', 'carreras de carros; Mérida', C5),
            ('Termas', 'baños: frigidarium, tepidarium, caldarium', C2), ('Basílica', 'tribunales y negocios: planta rectangular', C3),
            ('Arco de triunfo', 'celebra victorias; arco de Tito, de Bará', C6), ('Acueducto, puente', 'Segovia, Alcántara: ingeniería', MU)]
    f2 = tabla(rows, x2=150, size=12, label='Tipos de edificios romanos')
    return [('Arcos, bóvedas y cúpulas', f1, 'Roma usó el arco y el hormigón (opus caementicium) para cubrir grandes espacios.'),
            ('Edificios para la ciudad', f2, 'La arquitectura romana es sobre todo práctica y pública: ocio, justicia, agua, propaganda.')]


T = dict(
    n=3, id='roma', titulo='El arte romano', bloque='Las raíces del arte europeo', saberes=['B1', 'D1'],
    objetivo='Explicar las aportaciones de la arquitectura y la ingeniería romanas, analizar sus tipos de edificios y el urbanismo, y comentar el retrato y el relieve histórico como arte al servicio del poder.',
    flash=[
        'Roma hereda a Grecia y a los etruscos, pero su arte es práctico, monumental y propagandístico.',
        'Arquitectura abovedada: arco de medio punto, bóvedas de cañón y de arista, cúpula; hormigón y ladrillo.',
        'Órdenes: añade el toscano y el compuesto; los superpone en las fachadas (Coliseo).',
        'Edificios: templo (Maison Carrée), Panteón, teatro (Cartagena), anfiteatro, circo, termas, basílica, arco de triunfo, acueducto.',
        'Escultura: retrato realista (Augusto de Prima Porta, ecuestre de Marco Aurelio) y relieve histórico (Ara Pacis, Columna de Trajano).',
    ],
    cero=[
        'Si Grecia pensaba en la belleza, Roma pensaba en la utilidad: puentes, calzadas, acueductos y baños.',
        'Los romanos fundaban ciudades con un plano en cuadrícula y dos calles principales.',
        'Cartagena, la antigua Carthago Nova, conserva uno de los teatros romanos mejor estudiados de España.',
    ],
    fondo=[
        ('Rasgos de la arquitectura', r'''<p>La arquitectura romana combina el sistema <b>adintelado</b> griego con el <b>abovedado</b>: el <b>arco de medio punto</b> y sus derivados, la <b>bóveda de cañón</b>, la <b>bóveda de arista</b> y la <b>cúpula</b>. Su gran invento técnico es el <b>hormigón</b> (<i>opus caementicium</i>), barato y resistente, revestido de ladrillo, piedra o mármol. Usa los órdenes griegos como decoración y añade el <b>toscano</b> y el <b>compuesto</b> (volutas jónicas más acanto); en edificios de varios pisos los <b>superpone</b> (dórico-toscano abajo, jónico, corintio arriba). Es una arquitectura <b>monumental</b>, pensada para el espacio interior y para la vida pública.</p>'''),
        ('Templos, Panteón y edificios públicos', r'''<p>El <b>templo romano</b> se eleva sobre un podio con escalinata frontal y suele ser <b>pseudoperíptero</b> (columnas adosadas a los muros): Maison Carrée de Nimes. El <b>Panteón</b> de Roma (reconstruido por Adriano, hacia 118-125) une un pórtico columnado a una rotonda cubierta por una <b>cúpula</b> de hormigón de unos 43 m con un <b>óculo</b> central: su altura igual a su diámetro crea un espacio perfecto. Para el ocio, <b>teatros</b> (semicirculares, con escena monumental), <b>anfiteatros</b> (el Coliseo, siglo I) y <b>circos</b>; las <b>termas</b> (baños públicos con salas fría, templada y caliente); la <b>basílica</b> (tribunales), modelo de las iglesias cristianas.</p>'''),
        ('Ingeniería y urbanismo; Hispania', r'''<p>Las ciudades de nueva planta siguen un trazado en <b>cuadrícula</b> con dos calles principales, el <b>cardo</b> (norte-sur) y el <b>decumano</b> (este-oeste), que se cruzan en el <b>foro</b>. Roma construyó <b>calzadas</b>, <b>puentes</b> (Alcántara) y <b>acueductos</b> (Segovia, de sillares sin argamasa). En <b>Hispania</b> destacan Mérida (teatro, anfiteatro, puente), Tarragona, Itálica y <b>Carthago Nova</b>: su <b>teatro</b>, de época de Augusto (finales del siglo I a. C.), con capacidad para unos 6 000 espectadores, apareció en excavaciones iniciadas en 1988; el museo de Rafael Moneo lo abrió al público en 2008. La ciudad conserva además el foro, el barrio del Molinete y la Casa de la Fortuna.</p>'''),
        ('Escultura: retrato y relieve', r'''<p>El <b>retrato</b> romano nace del culto a los antepasados (máscaras de cera) y es <b>realista</b>: arrugas, calvicie, rasgos individuales. En época de Augusto se idealiza con fines políticos: el <i>Augusto de Prima Porta</i> sigue el modelo del <i>Doríforo</i>, con coraza de relieves de propaganda y un pequeño Cupido que recuerda el origen divino de la familia. Tipos: <b>togado</b>, <b>thoracato</b> (con coraza), <b>ecuestre</b> (Marco Aurelio, bronce) y busto. El <b>relieve histórico</b> narra hechos reales: el <b>Ara Pacis</b> de Augusto (procesión de la familia imperial) y la <b>Columna de Trajano</b> (relieve helicoidal de las guerras dacias), con un sentido narrativo y de perspectiva nuevo.</p>
<div class="box trap"><b>Cuidado</b> El retrato romano no es solo copia del natural: en el Imperio sirve a la propaganda.</div>'''),
    ],
    reel='a-t3-roma', sim=('romano', 'Edificios romanos', 'Elige un tipo de edificio y descubre su forma, su función y un ejemplo en Hispania o en Roma.'),
    ejemplos=[
        dict(t='Panteón', enun=r'''<p>¿Por qué el Panteón de Roma es una obra maestra de la ingeniería?</p>''',
             sol=r'''<p>Su <b>cúpula</b> semiesférica de unos 43 m de diámetro fue durante siglos la mayor del mundo. Se construyó en <b>hormigón</b> con áridos cada vez más ligeros hacia arriba (piedra pómez en la parte alta), con <b>casetones</b> que aligeran peso y decoran, y un <b>óculo</b> de unos 9 m que ilumina el interior sin cargar la clave. El muro del tambor, muy grueso, contrarresta los empujes. El espacio interior es una esfera inscrita: altura igual al diámetro. Influyó en el Renacimiento (Brunelleschi, Miguel Ángel) y en el Neoclasicismo.</p>'''),
        dict(t='Teatro de Cartagena', enun=r'''<p>Describe las partes del Teatro Romano de Cartagena y en qué se diferencia del teatro griego.</p>''',
             sol=r'''<p>Partes: <b>cavea</b> (graderío semicircular, dividida en sectores), <b>orchestra</b> (semicircular, en el romano para autoridades), <b>proscaenium</b> y <b>scaenae frons</b> (fachada monumental de la escena con columnas de mármol de dos pisos). Se apoya en parte en la ladera del cerro de la Concepción. <b>Diferencias con el griego</b>: la orchestra es semicircular y no circular; la escena es monumental y une cávea y escena en un edificio cerrado; puede construirse sobre estructuras abovedadas, no solo en una ladera. Su decoración y las inscripciones a Cayo y Lucio César lo convierten en propaganda de Augusto.</p>'''),
        dict(t='Retrato', enun=r'''<p>Comenta el <i>Augusto de Prima Porta</i> como obra de propaganda.</p>''',
             sol=r'''<p>Estatua en mármol (copia de un bronce, hacia 20 a. C.), hallada en la villa de Livia. Retrato <b>thoracato</b> en actitud de arenga (adlocutio). Sigue el canon y el <b>contrapposto</b> del <i>Doríforo</i>: idealiza al emperador como un héroe joven. La <b>coraza</b> lleva relieves con la devolución de las enseñas romanas por los partos: un logro diplomático. Va <b>descalzo</b> (rasgo de los héroes divinizados) y a sus pies un <b>Cupido</b> sobre un delfín recuerda que la familia Julia descendía de Venus. Todo comunica poder, paz y origen divino.</p>'''),
    ],
    test=[
        dict(q='La bóveda de arista se forma…', o=[
            ('Cruzando dos bóvedas de cañón', True, 'Las aristas son las líneas de cruce.'),
            ('Haciendo girar un arco', False, 'Es la cúpula.'),
            ('Prolongando un arco', False, 'Es la de cañón.'),
            ('Con nervios de piedra', False, 'Es la de crucería, gótica.')]),
        dict(q='El Coliseo era un…', o=[
            ('Anfiteatro', True, 'Espectáculos de gladiadores.'),
            ('Teatro', False, 'No es semicircular.'),
            ('Circo', False, 'El circo era para carreras.'),
            ('Templo', False, 'No.')]),
        dict(q='El Teatro Romano de Cartagena es de época…', o=[
            ('De Augusto', True, 'Finales del siglo I a. C.'),
            ('De Trajano', False, 'No.'),
            ('Griega', False, 'No.'),
            ('Visigoda', False, 'No.')]),
        dict(q='La Columna de Trajano narra…', o=[
            ('Las guerras dacias', True, 'En un relieve en espiral.'),
            ('La fundación de Roma', False, 'No.'),
            ('Una procesión imperial', False, 'Es el Ara Pacis.'),
            ('La vida de Augusto', False, 'No.')]),
    ],
    trucos=['Roma = utilidad + propaganda.', 'Al comentar un edificio, nombra el material (hormigón, sillar, ladrillo) y su función social.', 'Usa el teatro de Cartagena como ejemplo cercano.'],
    errores=['Confundir anfiteatro y teatro.', 'Decir que el templo romano es igual al griego: tiene podio y es frontal.', 'Olvidar el hormigón como clave de la arquitectura romana.'],
    videos=[('LvT17bTRH14', 'Arte romano (apuntes y presentación)', 'Diego ArteHistoria')],
    mas=r'''<p>Visita virtualmente el <a href="https://teatroromano.cartagena.es/" rel="noopener" target="_blank">Museo del Teatro Romano de Cartagena</a>. Identifica la cávea, la orquestra y el frente de escena, y busca los capiteles de mármol de la escena.</p>''',
)
