from svgs import *
from ._fig import eje, tabla


def figs():
    ev = [(-200, 'Plauto', C4, 0), (-63, 'Cicerón cónsul', AC, 1), (-52, 'César: Galias', C2, 2), (-19, 'Virgilio: Eneida', C5, 3),
          (8, 'Ovidio: Metamorfosis', C3, 0), (65, 'Séneca, Lucano', C6, 1), (100, 'Marcial, Tácito', MU, 2), (370, 'Eutropio', AC, 3)]
    f1 = eje(ev, -230, 400, w=560, label='Autores latinos en el tiempo')
    rows = [('Épica', 'Virgilio (Eneida), Ovidio (Metamorfosis), Lucano', AC), ('Historiografía', 'César, Salustio, Livio, Tácito, Eutropio', C2), ('Lírica', 'Catulo, Horacio', C3),
            ('Elegía', 'Tibulo, Propercio, Ovidio', C4), ('Teatro', 'Plauto, Terencio (comedia), Séneca (tragedia)', C5), ('Oratoria', 'Cicerón, Quintiliano', C6),
            ('Fábula', 'Fedro', MU), ('Epigrama', 'Marcial', AC), ('Sátira', 'Juvenal', C2)]
    f2 = tabla(rows, x2=130, size=12, label='Géneros y autores')
    return [('Cronología', f1, 'La edad de oro de la literatura latina coincide con el final de la República y el reinado de Augusto.'),
            ('Géneros', f2, 'Casi todos los géneros latinos imitan modelos griegos, pero los adaptan a los valores romanos.')]


T = dict(
    n=11, id='literatura', titulo='La literatura latina: géneros y autores', bloque='Literatura', saberes=['C1', 'E1'],
    objetivo='Caracterizar los géneros literarios latinos (épica, historiografía, lírica, elegía, teatro, oratoria, fábula, epigrama y sátira), sus autores y obras principales, y su pervivencia en la literatura posterior.',
    flash=[
        'Épica: Virgilio, Eneida (Eneas huye de Troya y funda el linaje de Roma); Ovidio, Metamorfosis (mitos de transformación); Lucano, Farsalia.',
        'Historiografía: César (Guerra de las Galias, en 3.ª persona), Salustio, Tito Livio (Ab urbe condita), Tácito, Eutropio (Breviario, siglo IV).',
        'Lírica: Catulo (amor por Lesbia), Horacio (carpe diem, beatus ille); elegía amorosa: Tibulo, Propercio, Ovidio.',
        'Teatro: comedia de Plauto y Terencio; tragedia de Séneca. Oratoria: Cicerón (Catilinarias).',
        'Hispanos: Séneca y Lucano (Córdoba), Marcial (Bílbilis), Quintiliano (Calahorra), Columela (Gades).',
    ],
    cero=[
        'Los romanos aprendieron a escribir literatura imitando a los griegos.',
        'Muchos textos de la PAU son de Eutropio, que resumió la historia de Roma, y de Ovidio, que contó cientos de mitos.',
        'Frases como «carpe diem» o «beatus ille» siguen vivas en la literatura y la publicidad.',
    ],
    fondo=[
        ('La épica', r'''<p>Poema largo en <b>hexámetros</b> que narra hazañas de héroes. <b>Virgilio</b> (70-19 a. C.) escribió la <b><i>Eneida</i></b>, encargo del entorno de Augusto: el troyano <b>Eneas</b> huye de Troya en llamas con su padre Anquises a hombros y su hijo Ascanio de la mano, llega a Cartago (amores con Dido), baja a los infiernos y funda en el Lacio el linaje del que nacerán Rómulo y Augusto. También las <i>Bucólicas</i> y las <i>Geórgicas</i>. <b>Ovidio</b> (43 a. C. - 17 d. C.) compuso las <b><i>Metamorfosis</i></b>, quince libros con unos doscientos cincuenta mitos de transformaciones (Aracne, Dafne, Narciso, Faetón, Píramo y Tisbe), y murió desterrado en Tomis. <b>Lucano</b>, cordobés, narra la guerra civil entre César y Pompeyo en la <i>Farsalia</i>.</p>'''),
        ('La historiografía', r'''<p>Los historiadores romanos buscan enseñar con ejemplos morales y exaltar a Roma. <b>Julio César</b> cuenta sus campañas en <i>La guerra de las Galias</i> y <i>La guerra civil</i>, en tercera persona y con estilo claro, para justificar sus actos. <b>Salustio</b> escribe monografías (<i>La conjuración de Catilina</i>). <b>Tito Livio</b> narra la historia de Roma desde su fundación (<i>Ab urbe condita</i>), con discursos y leyendas. <b>Tácito</b> analiza críticamente el Imperio (<i>Anales</i>). <b>Suetonio</b> escribe las <i>Vidas de los doce césares</i>. <b>Eutropio</b> (siglo IV) resumió la historia de Roma en el <i>Breviario</i> (<i>Breviarium ab urbe condita</i>), de estilo sencillo: por eso es tan usado en Bachillerato.</p>'''),
        ('Lírica, elegía, teatro y oratoria', r'''<p>La <b>lírica</b> expresa sentimientos personales. <b>Catulo</b> canta su amor por Lesbia con pasión y humor. <b>Horacio</b> fija tópicos como <i>carpe diem</i> («aprovecha el día»), <i>beatus ille</i> (elogio del campo), <i>aurea mediocritas</i> (el término medio), <i>locus amoenus</i>. La <b>elegía</b> amorosa (Tibulo, Propercio, Ovidio en los <i>Amores</i> y el <i>Arte de amar</i>) usa el dístico elegíaco. El <b>teatro</b>: comedias de <b>Plauto</b> (<i>Anfitrión</i>, <i>La olla</i>) y <b>Terencio</b>, de personajes tipo (el esclavo astuto, el viejo avaro, el soldado fanfarrón); tragedias de <b>Séneca</b>, también filósofo estoico. En la <b>oratoria</b>, <b>Cicerón</b> fue el gran maestro: <i>Catilinarias</i> (<i>Quousque tandem abutere, Catilina, patientia nostra?</i>).</p>'''),
        ('Fábula, epigrama, sátira y pervivencia', r'''<p><b>Fedro</b> adaptó en verso las fábulas de Esopo, con animales y moraleja (el lobo y el cordero). <b>Marcial</b>, nacido en Bílbilis (Calatayud), escribió <b>epigramas</b>: poemas breves y satíricos sobre la vida en Roma. <b>Juvenal</b> censuró los vicios de la sociedad en sus <b>sátiras</b> (<i>panem et circenses</i>, <i>mens sana in corpore sano</i>). La literatura latina <b>pervive</b> en Garcilaso (tópicos de Horacio y Ovidio), Cervantes, Shakespeare (que tomó de Ovidio la historia de Píramo y Tisbe para <i>Sueño de una noche de verano</i>), Quevedo (que imitó a Marcial) y en el teatro clásico europeo (Molière se basó en Plauto para <i>El avaro</i>).</p>
<div class="box trap"><b>Cuidado</b> En la PAU no basta con la lista de autores: explica las características del género y relaciona cada obra con su contexto.</div>'''),
    ],
    reel='l-t11-literatura', sim=('autores', 'Explorador de autores', 'Elige un autor latino y consulta su época, su género, sus obras y un tema o tópico que dejó en la literatura posterior.'),
    ejemplos=[
        dict(t='Eneida', enun=r'''<p>Explica el argumento y la intención de la <i>Eneida</i>.</p>''',
             sol=r'''<p>Poema épico de Virgilio en doce libros y hexámetros. Los seis primeros (inspirados en la <i>Odisea</i>) narran los viajes de Eneas tras la caída de Troya, su estancia en Cartago con la reina Dido, que se suicida al ser abandonada, y su descenso a los infiernos, donde ve el futuro de Roma. Los seis últimos (inspirados en la <i>Ilíada</i>) cuentan la guerra en el Lacio contra Turno. <b>Intención</b>: dar a Roma un origen glorioso y divino (Eneas es hijo de Venus) y exaltar a Augusto, descendiente de Iulo (Ascanio); presentar la <i>pietas</i> (deber hacia los dioses, la familia y la patria) como virtud romana.</p>'''),
        dict(t='César', enun=r'''<p>¿Por qué César escribe en tercera persona en <i>La guerra de las Galias</i>?</p>''',
             sol=r'''<p>Para dar una apariencia de <b>objetividad</b>: parece un informe neutro (<i>commentarii</i>) y no una autoalabanza. En realidad la obra justifica su conquista de la Galia (58-50 a. C.) ante el Senado y el pueblo, y presenta sus decisiones como necesarias. Su estilo es claro, sobrio y preciso, con muchos ablativos absolutos y oraciones de <i>cum</i>.</p>'''),
        dict(t='Tópicos', enun=r'''<p>Explica tres tópicos literarios latinos y un ejemplo de su pervivencia.</p>''',
             sol=r'''<p><b>Carpe diem</b> (Horacio): disfrutar del presente porque la vida es breve; pervive en el soneto XXIII de Garcilaso («En tanto que de rosa y azucena»). <b>Beatus ille</b> (Horacio): elogio de la vida retirada en el campo; Fray Luis de León, «Oda a la vida retirada». <b>Locus amoenus</b>: paisaje ideal con prado, agua y sombra; aparece en las églogas de Garcilaso y en el <i>Quijote</i>.</p>'''),
    ],
    test=[
        dict(q='Las Metamorfosis son de…', o=[
            ('Ovidio', True, 'Mitos de transformación.'),
            ('Virgilio', False, 'Eneida.'),
            ('Lucano', False, 'Farsalia.'),
            ('Horacio', False, 'Odas.')]),
        dict(q='El Breviario es de…', o=[
            ('Eutropio', True, 'Siglo IV.'),
            ('Tito Livio', False, 'Ab urbe condita.'),
            ('César', False, 'Comentarios.'),
            ('Tácito', False, 'Anales.')]),
        dict(q='Marcial cultivó…', o=[
            ('El epigrama', True, 'Nació en Bílbilis.'),
            ('La épica', False, 'No.'),
            ('La tragedia', False, 'Séneca.'),
            ('La fábula', False, 'Fedro.')]),
        dict(q='Carpe diem es un tópico de…', o=[
            ('Horacio', True, 'Odas, I, 11.'),
            ('Catulo', False, 'No.'),
            ('Cicerón', False, 'No.'),
            ('Plauto', False, 'No.')]),
    ],
    trucos=['Para cada género: definición, características, autores, obras y pervivencia.', 'Relaciona los textos de la PAU con su autor: Eutropio (historia sencilla), Ovidio (mitos).', 'Cita autores hispanos: Séneca, Lucano, Marcial, Quintiliano.'],
    errores=['Confundir la Eneida con la Odisea.', 'Decir que César escribió en primera persona.', 'Mezclar comedia (Plauto) y tragedia (Séneca).'],
    videos=[('T74BIaRxATg', 'De qué trata la Eneida (en 5 minutos)', 'RobbyBook')],
    mas=r'''<p>Lee en traducción el libro II de la <i>Eneida</i> (la caída de Troya) o el mito de Aracne en el libro VI de las <i>Metamorfosis</i>. Los textos latinos están en <a href="https://www.thelatinlibrary.com/" rel="noopener" target="_blank">The Latin Library</a>.</p>''',
)
