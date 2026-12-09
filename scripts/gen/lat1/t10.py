from svgs import *
from ._fig import tabla, eje


def figs():
    ev = [(-753, 'fundación (leyenda)', C4, 0), (-509, 'República', AC, 1), (-264, 'guerras púnicas', C3, 0), (-218, 'Hispania', C6, 1),
          (-44, 'muerte de César', C5, 2), (-27, 'Augusto', C4, 3), (212, 'ciudadanía', C2, 0), (395, 'división', MU, 1), (476, 'fin de Occidente', C4, 2)]
    f1 = eje(ev, -800, 500, 520, 'Historia de Roma')
    rows = [('Monarquía', '753-509 a. C.: siete reyes, senado de ancianos', C3), ('República', '509-27 a. C.: cónsules, senado, comicios', AC),
            ('Magistraturas', 'cuestor → edil → pretor → cónsul (cursus honorum)', C2), ('Tribunos', 'de la plebe: derecho de veto', C5),
            ('Imperio', '27 a. C.-476 d. C.: el emperador concentra el poder', C4), ('Bajo Imperio', 'crisis del s. III, Diocleciano, Constantino', MU)]
    f2 = tabla(rows, x2=120, size=12, label='Etapas e instituciones')
    return [('Línea del tiempo', f1, 'Roma pasó de pequeña ciudad del Lacio a dominar todo el Mediterráneo, al que llamaban mare nostrum.'),
            ('Etapas e instituciones', f2, 'En la República nadie debía concentrar el poder: las magistraturas eran anuales y colegiadas (dos cónsules).')]


T = dict(
    n=10, id='historia', titulo='Historia de Roma: monarquía, república e imperio', bloque='La Antigüedad clásica', saberes=['D1'],
    objetivo='Situar en el tiempo las grandes etapas de la historia de Roma, explicar sus instituciones políticas y relacionar sus conquistas, conflictos y crisis con la formación del mundo romano y su legado.',
    flash=[
        'Monarquía (753-509 a. C.), República (509-27 a. C.) e Imperio (27 a. C.-476 d. C. en Occidente).',
        'República: dos cónsules anuales, senado y asambleas (comicios); tribunos de la plebe.',
        'Guerras púnicas contra Cartago (264-146 a. C.): Roma domina el Mediterráneo.',
        'Augusto, primer emperador (27 a. C.); Pax Romana.',
        '395: división del Imperio; 476: fin del Imperio de Occidente.',
    ],
    cero=[
        'Roma empezó como un poblado junto al río Tíber y acabó gobernando un imperio enorme.',
        'Pasó por tres formas de gobierno: reyes, república y emperadores.',
        'Mucho de lo que somos (leyes, idioma, ciudades) viene de esa historia.',
    ],
    fondo=[
        ('La monarquía', r'''<p>Según la leyenda, Rómulo fundó Roma en el <b>753 a. C.</b>; la arqueología muestra aldeas en las colinas junto al Tíber que se unieron en una ciudad. Hubo siete reyes, los últimos de origen <b>etrusco</b>, que dieron a Roma obras públicas como la Cloaca Máxima. El rey tenía el poder militar, religioso y judicial, aconsejado por el <b>senado</b> (consejo de ancianos de las familias patricias). En el 509 a. C. los romanos expulsaron al último rey, Tarquinio el Soberbio, y desde entonces la palabra <i>rex</i> fue odiosa para ellos.</p>'''),
        ('La república', r'''<p>La <b>república</b> (res publica) repartía el poder: los <b>magistrados</b> se elegían por un año y en parejas; los <b>cónsules</b> mandaban el ejército y presidían el senado; pretores, ediles, cuestores y censores se ocupaban de la justicia, la ciudad, las finanzas y el censo. El <b>senado</b> controlaba la política exterior y las finanzas; los <b>comicios</b> (asambleas de ciudadanos) votaban leyes y elegían magistrados. Tras largas luchas, los <b>plebeyos</b> consiguieron los <b>tribunos de la plebe</b>, con derecho de veto, y leyes escritas (las Doce Tablas). Roma conquistó Italia y venció a Cartago en las <b>guerras púnicas</b>; en la segunda, Aníbal partió de Hispania y cruzó los Alpes. En el siglo I a. C. las guerras civiles (Mario y Sila, César y Pompeyo) acabaron con la república; Julio César fue asesinado en el <b>44 a. C.</b></p>'''),
        ('El imperio', r'''<p>Octavio venció a Marco Antonio y Cleopatra y en el <b>27 a. C.</b> recibió el título de <b>Augusto</b>: mantuvo las instituciones republicanas en apariencia, pero concentró el poder. Comenzó la <b>Pax Romana</b>, dos siglos de relativa estabilidad, con dinastías como la Julio-Claudia, la Flavia y la Antonina (Trajano y Adriano, nacidos en Hispania). En el 212 el edicto de Caracalla dio la <b>ciudadanía</b> a casi todos los habitantes libres. Tras la crisis del siglo III, Diocleciano reorganizó el imperio y Constantino legalizó el cristianismo (313). En el <b>395</b> Teodosio lo dividió entre sus hijos; el de <b>Occidente</b> cayó en el <b>476</b> ante los pueblos germánicos; el de Oriente (bizantino) duró hasta 1453.</p>
<div class="box trap"><b>Cuidado</b> En los años antes de Cristo las cifras van hacia atrás: el 509 a. C. es anterior al 44 a. C.</div>'''),
        ('El ejército y la expansión', r'''<p>El ejército romano se organizaba en <b>legiones</b> de unos cinco mil soldados, divididas en cohortes y centurias, con disciplina, ingeniería (campamentos, puentes, calzadas) y tácticas flexibles. Desde Mario fue un ejército profesional. La expansión dio a Roma riquezas, esclavos y territorios organizados en <b>provincias</b>, gobernadas por magistrados y unidas por calzadas, comercio y una lengua común. La <b>romanización</b> fue la adopción progresiva de la lengua, las leyes, la religión y las costumbres romanas por los pueblos conquistados.</p>'''),
    ],
    reel='lat1-t10-historia', sim=('cronologia', 'Ordena la historia de Roma', 'Pulsa los acontecimientos del más antiguo al más reciente. Si te equivocas, verás la fecha.'),
    ejemplos=[
        dict(t='Calcular siglos', enun=r'''<p>¿Cuántos años duró la República? ¿En qué siglo cayó Cartago (146 a. C.)?</p>''',
             sol=r'''<p>Del 509 al 27 a. C.: 509 − 27 = <b>482 años</b>. El 146 a. C. está en el <b>siglo II a. C.</b> (del 200 al 101 a. C.).</p>'''),
        dict(t='Instituciones', enun=r'''<p>¿Por qué había dos cónsules y por qué duraban un año?</p>''',
             sol=r'''<p>Para que nadie volviera a tener el poder de un rey: la <b>colegialidad</b> (cada cónsul podía vetar al otro) y la <b>anualidad</b> limitaban el poder personal. En caso de peligro extremo se nombraba un dictador, pero solo por seis meses.</p>'''),
        dict(t='Texto traducido', enun=r'''<p>Augusto escribió en su autobiografía oficial que había recibido una república en guerra y la había devuelto al senado y al pueblo. ¿Es creíble?</p>''',
             sol=r'''<p>Es <b>propaganda</b>: Augusto mantuvo las formas republicanas, pero controlaba el ejército, las provincias clave y los nombramientos. Su título de <i>princeps</i> («primer ciudadano») disimulaba un poder monárquico. Hay que leer las fuentes antiguas con espíritu crítico.</p>'''),
    ],
    test=[
        dict(q='La República romana empezó en…', o=[
            ('509 a. C.', True, 'Expulsión de Tarquinio.'),
            ('753 a. C.', False, 'Fundación legendaria.'),
            ('27 a. C.', False, 'Comienzo del Imperio.'),
            ('476 d. C.', False, 'Fin de Occidente.')]),
        dict(q='Los tribunos de la plebe podían…', o=[
            ('Vetar decisiones que perjudicaran a la plebe', True, 'Derecho de veto.'),
            ('Mandar el ejército', False, 'Eso era de los cónsules.'),
            ('Nombrar al emperador', False, 'No.'),
            ('Elegir a los reyes', False, 'No.')]),
        dict(q='Las guerras púnicas enfrentaron a Roma con…', o=[
            ('Cartago', True, 'Púnico = cartaginés.'),
            ('Grecia', False, 'No.'),
            ('Los galos', False, 'No.'),
            ('Egipto', False, 'No.')]),
        dict(q='El primer emperador fue…', o=[
            ('Augusto', True, 'Desde el 27 a. C.'),
            ('Julio César', False, 'Fue dictador, no emperador.'),
            ('Rómulo', False, 'Primer rey legendario.'),
            ('Constantino', False, 'Fue muy posterior.')]),
    ],
    trucos=['Recuerda tres fechas clave: 753, 509 y 27 a. C.; y dos después de Cristo: 395 y 476.', 'Asocia cada magistratura a una función: cónsul, ejército; pretor, justicia; censor, censo.', 'Con fechas a. C., resta para calcular duraciones.'],
    errores=['Llamar emperador a Julio César.', 'Ordenar al revés las fechas antes de Cristo.', 'Pensar que el Imperio de Oriente cayó en el 476.'],
    videos=[('CKqx-VMqJwE', 'Antigua Roma: monarquía, república e imperio (resumen)', 'Chelsea Barker')],
    mas=r'''<p>Lee una biografía de un personaje romano en una edición escolar: las <i>Vidas de los doce césares</i> de Suetonio están llenas de anécdotas. Compara lo que cuenta con lo que dicen los historiadores actuales.</p>''',
)
