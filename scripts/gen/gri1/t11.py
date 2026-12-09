from svgs import *
from ._fig import eje, tabla


def figs():
    ev = [(-776, 'primeros Juegos', C2, 0), (-575, 'Emporion', C3, 3), (-508, 'Clístenes', AC, 0), (-490, 'guerras médicas', C5, 1),
          (-431, 'guerra del Peloponeso', C4, 2), (-323, 'muere Alejandro', C5, 0), (-146, 'Roma domina Grecia', AC, 1)]
    f1 = eje(ev, -800, -100, 520, 'Historia de Grecia')
    rows = [('Ekklesía', 'asamblea de todos los ciudadanos varones; vota leyes y guerra', AC), ('Boulé', 'consejo de 500, por sorteo; prepara los asuntos', C2),
            ('Heliea', 'tribunales populares con jurados', C3), ('Estrategos', '10, elegidos por votación; mandan el ejército', C4),
            ('Ostracismo', 'destierro por 10 años votado con ὄστρακα', C5), ('Excluidos', 'mujeres, metecos (extranjeros) y esclavos', MU)]
    f2 = tabla(rows, x2=120, size=12, label='La democracia ateniense')
    return [('Línea del tiempo', f1, 'Las fechas antes de Cristo van hacia atrás: la batalla de Salamina (480) es posterior a la de Maratón (490).'),
            ('La democracia de Atenas', f2, 'Era una democracia directa: los ciudadanos votaban en persona, no elegían representantes para todo.')]


T = dict(
    n=11, id='historia', titulo='Historia de Grecia y la pólis: Atenas y Esparta', bloque='La Antigüedad clásica', saberes=['D1'],
    objetivo='Situar en el tiempo las grandes etapas de la historia griega, explicar qué era una pólis, comparar la democracia ateniense y el sistema espartano y valorar críticamente qué heredamos de ellos y qué no.',
    flash=[
        'Etapas: micénica, época oscura, arcaica (colonias, pólis), clásica (s. V-IV a. C.), helenística (desde Alejandro).',
        'Pólis: ciudad-estado independiente con su territorio, sus leyes y sus dioses.',
        'Atenas: democracia desde Clístenes (508/507 a. C.); apogeo con Pericles.',
        'Esparta: oligarquía militar con dos reyes, gerusía, éforos y asamblea.',
        'Guerras médicas (490-479) contra Persia; guerra del Peloponeso (431-404) entre Atenas y Esparta.',
    ],
    cero=[
        'Grecia no era un país: eran cientos de ciudades independientes.',
        'Cada ciudad tenía su forma de gobierno.',
        'Atenas inventó la democracia, pero no votaba todo el mundo.',
    ],
    fondo=[
        ('De Micenas a la época arcaica', r'''<p>Hacia el 1600 a. C. surgen los reinos <b>micénicos</b>, con palacios fortificados (Micenas, Pilos) y escritura lineal B; son el fondo de los héroes de Homero. Hacia el 1200 a. C. esos palacios se destruyen y llega una <b>época oscura</b> sin escritura. En la <b>época arcaica</b> (siglos VIII-VI a. C.) nace la <b>pólis</b>, se adopta el alfabeto, se celebran los primeros Juegos Olímpicos (según la tradición, el 776 a. C.) y los griegos fundan <b>colonias</b> por todo el Mediterráneo y el mar Negro, desde Marsella hasta Crimea, también en la península ibérica (Emporion, actual Ampurias).</p>'''),
        ('La pólis y la democracia ateniense', r'''<p>La <b>pólis</b> era una comunidad de ciudadanos con su territorio (ciudad y campo), su acrópolis, su ágora y sus leyes. En <b>Atenas</b>, las reformas de Solón (principios del s. VI) y sobre todo de <b>Clístenes</b> (508/507 a. C.) crearon la <b>democracia</b> («poder del pueblo»): la <b>ekklesía</b> reunía a los ciudadanos para votar; la <b>boulé</b> de 500 miembros, elegidos por <b>sorteo</b>, preparaba los asuntos; los tribunales tenían jurados populares; diez <b>estrategos</b> elegidos dirigían el ejército. Con <b>Pericles</b> (mediados del s. V) se pagó a los ciudadanos por participar y se construyó el Partenón.</p>
<div class="box trap"><b>Cuidado</b> La democracia ateniense excluía a las mujeres, a los metecos (extranjeros residentes) y a los esclavos: votaba una minoría de la población.</div>'''),
        ('Esparta', r'''<p><b>Esparta</b> tenía un sistema mixto: <b>dos reyes</b> con mando militar, una <b>gerusía</b> (consejo de 28 ancianos más los reyes), cinco <b>éforos</b> elegidos cada año que vigilaban todo, y una asamblea de ciudadanos. Los <b>espartiatas</b>, pocos, se dedicaban solo a la guerra y recibían una educación durísima (la agogé). Los <b>periecos</b> eran libres pero sin derechos políticos y se dedicaban al comercio y la artesanía; los <b>hilotas</b> eran siervos que cultivaban la tierra. Las mujeres espartanas tenían más libertad que las atenienses: hacían ejercicio y administraban propiedades.</p>'''),
        ('Guerras y helenismo', r'''<p>En las <b>guerras médicas</b> los griegos frenaron al Imperio persa: <b>Maratón</b> (490 a. C.), las Termópilas y <b>Salamina</b> (480 a. C.), Platea (479 a. C.). Atenas dirigió después la Liga de Delos y se convirtió en un imperio marítimo, lo que provocó la <b>guerra del Peloponeso</b> (431-404 a. C.) contra Esparta, que Atenas perdió. En el siglo IV, Filipo II de Macedonia se impuso a las pólis y su hijo <b>Alejandro Magno</b> (336-323 a. C.) conquistó el Imperio persa hasta la India. Empezó el <b>helenismo</b>: la lengua y la cultura griegas se extendieron por Oriente (Alejandría, con su Biblioteca). En el 146 a. C. Roma dominó Grecia, pero, como dijo Horacio, la Grecia conquistada conquistó a su fiero vencedor con su cultura.</p>'''),
    ],
    reel='gri1-t11-historia', sim=('cronologia', 'Ordena la historia de Grecia', 'Pulsa los acontecimientos del más antiguo al más reciente. Si te equivocas, verás la fecha.'),
    ejemplos=[
        dict(t='Calcular', enun=r'''<p>¿Cuántos años pasaron entre Maratón (490 a. C.) y la muerte de Alejandro (323 a. C.)? ¿En qué siglo fue la guerra del Peloponeso?</p>''',
             sol=r'''<p>490 − 323 = <b>167 años</b> (en fechas a. C. se resta). La guerra del Peloponeso (431-404 a. C.) fue en el <b>siglo V a. C.</b> (del 500 al 401).</p>'''),
        dict(t='Comparar', enun=r'''<p>Compara la participación política en Atenas y en Esparta.</p>''',
             sol=r'''<p>En <b>Atenas</b>, todos los ciudadanos varones podían hablar y votar en la asamblea y muchos cargos se sorteaban; en <b>Esparta</b>, el poder real estaba en pocos (reyes, gerusía y éforos) y la asamblea solo aprobaba o rechazaba. En ambas quedaban fuera las mujeres, los extranjeros y los esclavos o hilotas.</p>'''),
        dict(t='Fuentes', enun=r'''<p>Tucídides pone en boca de Pericles que Atenas se llama democracia porque se gobierna en interés de la mayoría y no de unos pocos. ¿Cómo valorarías esta afirmación?</p>''',
             sol=r'''<p>Es un discurso para elogiar a Atenas en un funeral, así que exagera las virtudes. Es cierto que la participación era amplia para la época, pero la «mayoría» era solo la de los ciudadanos varones, y Atenas dominaba a otras ciudades de su liga. Hay que leer las fuentes teniendo en cuenta quién habla y para qué.</p>'''),
    ],
    test=[
        dict(q='¿Quién creó la democracia ateniense?', o=[
            ('Clístenes (508/507 a. C.)', True, 'Con reformas de Solón antes.'),
            ('Pericles', False, 'Pericles la llevó a su apogeo.'),
            ('Alejandro Magno', False, 'No.'),
            ('Licurgo', False, 'Legislador legendario de Esparta.')]),
        dict(q='En Atenas, la boulé se elegía por…', o=[
            ('Sorteo', True, 'Para que cualquiera pudiera participar.'),
            ('Herencia', False, 'No.'),
            ('Votación de los reyes', False, 'No había reyes.'),
            ('Riqueza', False, 'No.')]),
        dict(q='Los hilotas eran…', o=[
            ('Siervos que cultivaban la tierra en Esparta', True, 'Sin libertad.'),
            ('Ciudadanos espartanos', False, 'Eran los espartiatas.'),
            ('Extranjeros en Atenas', False, 'Eran los metecos.'),
            ('Sacerdotes', False, 'No.')]),
        dict(q='La batalla de Maratón fue en…', o=[
            ('490 a. C.', True, 'Primera guerra médica.'),
            ('480 a. C.', False, 'Es Salamina.'),
            ('431 a. C.', False, 'Comienza la guerra del Peloponeso.'),
            ('323 a. C.', False, 'Muerte de Alejandro.')]),
    ],
    trucos=['Recuerda cuatro fechas: 776, 490-480, 431-404 y 323 a. C.', 'Compara Atenas y Esparta en una tabla: gobierno, educación, mujeres, economía.', 'Con fechas a. C., resta para calcular distancias.'],
    errores=['Pensar que en Atenas votaba todo el mundo.', 'Confundir hilotas, periecos y metecos.', 'Creer que Grecia era un estado unido.'],
    videos=[('Ki7nwGnFzEQ', 'Las reformas de Dracón, Solón y Clístenes de Atenas', "HistoriaEn10'"), ('x9U7oP3t-FI', 'Pericles y la democracia', 'aulamedia')],
    mas=r'''<p>Investiga qué era el ostracismo y por qué se votaba escribiendo un nombre en un trozo de cerámica. ¿Qué ventajas e inconvenientes tendría hoy un sistema así?</p>''',
)
