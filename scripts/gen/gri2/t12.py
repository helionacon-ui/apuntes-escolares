from svgs import *
from ._fig import tabla, rejilla


def figs():
    cab = ['Autor', 'Obras', 'Rasgo']
    filas = [('Tragedia', ['Esquilo', 'Orestíada, Persas', 'culpa heredada']), ('', ['Sófocles', 'Edipo rey, Antígona', 'el héroe solo']),
             ('', ['Eurípides', 'Medea, Troyanas', 'pasiones humanas']), ('Comedia', ['Aristófanes', 'Lisístrata, Las nubes', 'sátira política']),
             ('', ['Menandro', 'El díscolo', 'vida cotidiana']), ('Historia', ['Heródoto', 'Historia', 'guerras médicas']),
             ('', ['Tucídides', 'Guerra del Peloponeso', 'causas, rigor']), ('', ['Jenofonte', 'Anábasis', 'prosa sencilla']),
             ('Oratoria', ['Lisias, Demóstenes', 'discursos', 'persuadir']), ('Filosofía', ['Platón, Aristóteles', 'diálogos, tratados', 'razón'])]
    f1 = rejilla(cab, filas, w0=80, cw=140, size=11.5, label='Teatro y prosa')
    rows = [('Teatro', 'θέατρον: orchestra, skené, coro; Teatro Romano de Cartagena', AC), ('Democracia', 'Atenas, siglo V a. C.: asamblea, sorteo, Pericles', C2),
            ('Olimpiadas', 'juegos desde 776 a. C.; recuperados en 1896', C3), ('Ciencia', 'Euclides, Arquímedes, Hipócrates: método y vocabulario', C4),
            ('Hispania', 'Ampurias; cerámica ática en necrópolis ibéricas de Murcia', C5), ('Arte', 'órdenes, proporción, escultura clásica', C6)]
    f2 = tabla(rows, x2=110, size=12, label='El legado griego')
    return [('Géneros en prosa y teatro', f1, 'Atenas en el siglo V a. C. reúne a los tres trágicos, a Aristófanes, a Heródoto, a Tucídides y a Sócrates.'),
            ('Legado', f2, 'En el Museo de Arte Ibérico El Cigarralejo (Mula) y en el Museo Arqueológico de Murcia se exponen vasos griegos importados por los íberos.')]


T = dict(
    n=12, id='teatro', titulo='Teatro, prosa y legado de Grecia', bloque='Literatura', saberes=['C2', 'D1', 'E1'],
    objetivo='Describir el origen y los rasgos de la tragedia y la comedia, conocer a los grandes historiadores, oradores y filósofos y valorar el legado griego en la cultura actual, en Hispania y en la Región de Murcia.',
    flash=[
        'Tragedia: Esquilo, Sófocles, Eurípides; nace del culto a Dioniso; coro, episodios, catarsis.',
        'Comedia: Aristófanes (antigua, sátira política) y Menandro (nueva, vida cotidiana).',
        'Historiografía: Heródoto («padre de la historia»), Tucídides (rigor y causas), Jenofonte.',
        'Oratoria: Lisias, Isócrates, Demóstenes (Filípicas). Filosofía: Sócrates, Platón, Aristóteles.',
        'Legado: democracia, teatro, olimpiadas, ciencia; en Murcia, cerámica griega en yacimientos ibéricos.',
    ],
    cero=[
        'El teatro nació en Atenas en las fiestas de Dioniso: cada año competían varios autores.',
        'Las palabras tragedia, comedia, escena, orquesta, coro y drama son griegas.',
        'La forma de los teatros (gradas en semicírculo, escena) se mantiene hasta hoy, como se ve en Cartagena.',
    ],
    fondo=[
        ('La tragedia', r'''<p>Nace en Atenas en el siglo VI a. C. a partir de cantos corales en honor de <b>Dioniso</b> (ditirambos) y se representa en concursos durante las Grandes Dionisias. Estructura: prólogo, entrada del coro (párodo), <b>episodios</b> dialogados alternando con cantos del <b>coro</b> (estásimos) y éxodo. Pocos actores (de uno a tres, con máscara), todos hombres. Tema: el héroe ante el destino y los dioses, el error trágico y la <b>catarsis</b> o purificación del público (Aristóteles, <i>Poética</i>). <b>Esquilo</b>: la <i>Orestíada</i>, la justicia divina y la culpa heredada. <b>Sófocles</b>: <i>Edipo rey</i>, <i>Antígona</i> (ley divina frente a ley del Estado). <b>Eurípides</b>: <i>Medea</i>, <i>Las troyanas</i>, personajes movidos por las pasiones. Pervivencia: Séneca, Racine, Lorca, Buero Vallejo, la ópera.</p>'''),
        ('La comedia', r'''<p>También nace del culto a Dioniso (cortejos festivos, el κῶμος). La <b>comedia antigua</b> de <b>Aristófanes</b> (siglo V a. C.) satiriza a políticos, filósofos y poetas con humor grueso y fantasía: <i>Las nubes</i> (contra Sócrates), <i>Lisístrata</i> (las mujeres hacen huelga para acabar con la guerra), <i>Las ranas</i>, <i>Las aves</i>. La <b>comedia nueva</b> de <b>Menandro</b> (siglo IV a. C.) abandona la política y presenta enredos familiares con personajes tipo (el viejo avaro, el joven enamorado, el esclavo astuto); de ella beben Plauto, Terencio, Molière y la comedia de enredo.</p>'''),
        ('Historiografía, oratoria y filosofía', r'''<p><b>Heródoto</b> de Halicarnaso, «padre de la historia», narra las <b>guerras médicas</b> entre griegos y persas con viajes, costumbres y relatos. <b>Tucídides</b> cuenta la <b>guerra del Peloponeso</b> buscando las causas profundas y con discursos reconstruidos (el epitafio de Pericles). <b>Jenofonte</b>, en la <i>Anábasis</i>, relata la retirada de diez mil mercenarios griegos; su prosa ática sencilla es ideal para aprender. La <b>oratoria</b> florece con la democracia: <b>Lisias</b> (discursos judiciales), <b>Isócrates</b>, <b>Demóstenes</b> (las <i>Filípicas</i> contra Filipo de Macedonia). La <b>filosofía</b> va de los presocráticos (Tales, Heráclito, Demócrito) a <b>Sócrates</b>, <b>Platón</b> (diálogos, teoría de las Ideas) y <b>Aristóteles</b> (lógica, ética, política, biología).</p>'''),
        ('El legado griego en Hispania y en Murcia', r'''<p>Los griegos fundaron colonias en la costa mediterránea de la península, como <b>Emporion</b> (Ampurias, Girona), y comerciaron con los pueblos íberos. En el sureste, los íberos compraban vasos de cerámica <b>ática</b> de figuras rojas, que aparecen como ajuar en necrópolis de la Región de Murcia; se pueden ver en el <b>Museo de Arte Ibérico El Cigarralejo</b> (Mula) y en el <b>Museo Arqueológico de Murcia</b>. Roma transmitió después la cultura griega: el <b>Teatro Romano de Cartagena</b> sigue el modelo del teatro griego (gradas, orquesta y escena). Hoy el legado se ve en la democracia, el teatro, los Juegos Olímpicos, la filosofía, la medicina (el juramento hipocrático) y el vocabulario científico.</p>
<div class="box trap"><b>Cuidado</b> No confundas tragedia y comedia por el final: la tragedia griega no siempre acaba en muerte, pero sí trata un conflicto grave del héroe con el destino.</div>'''),
    ],
    reel='g-t12-teatro', sim=('generos', 'Explorador de géneros', 'Elige un autor de teatro, historia, oratoria o filosofía y repasa sus obras, sus rasgos y su pervivencia.'),
    ejemplos=[
        dict(t='Tema de PAU', enun=r'''<p>Esquema del tema «La tragedia griega».</p>''',
             sol=r'''<p>1) Origen: culto a Dioniso, ditirambo, concursos en las Dionisias (siglo V a. C.). 2) Elementos: actores con máscara, coro, estructura (prólogo, párodo, episodios, estásimos, éxodo), teatro al aire libre. 3) Autores: Esquilo, Sófocles, Eurípides, con una obra y un rasgo de cada uno. 4) Temas: destino, culpa, ley divina y humana, catarsis. 5) Pervivencia: Séneca, Shakespeare, Racine, Lorca, Buero Vallejo, cine.</p>'''),
        dict(t='Antígona', enun=r'''<p>Resume el conflicto de <i>Antígona</i> de Sófocles.</p>''',
             sol=r'''<p>Antígona quiere enterrar a su hermano Polinices, muerto atacando Tebas, aunque el rey Creonte lo ha prohibido. Ella defiende las leyes no escritas de los dioses y de la familia frente a la ley del Estado; es condenada y se quita la vida, y la desgracia alcanza también a Creonte (mueren su hijo y su esposa). Plantea un conflicto que sigue vigente: conciencia individual frente a autoridad.</p>'''),
        dict(t='Legado', enun=r'''<p>¿Qué relación hay entre el Teatro Romano de Cartagena y el teatro griego?</p>''',
             sol=r'''<p>El teatro romano adapta el modelo griego: <b>cávea</b> (gradas semicirculares, en griego θέατρον), <b>orchestra</b> (en Grecia, espacio circular del coro; en Roma, semicircular y reservado a autoridades) y <b>escena</b> (σκηνή) con un frente monumental. Los romanos lo construyen a menudo sobre estructuras y no solo en laderas, y el teatro de Cartagena, de época de Augusto, aprovecha la ladera de un cerro.</p>'''),
    ],
    test=[
        dict(q='¿Quién escribió Edipo rey?', o=[
            ('Sófocles', True, 'También Antígona.'),
            ('Esquilo', False, 'Orestíada.'),
            ('Eurípides', False, 'Medea.'),
            ('Aristófanes', False, 'Comedia.')]),
        dict(q='La catarsis es…', o=[
            ('La purificación de las emociones del público', True, 'Aristóteles, Poética.'),
            ('El canto del coro', False, 'Estásimo.'),
            ('La máscara', False, 'No.'),
            ('El final feliz', False, 'No.')]),
        dict(q='Tucídides narró…', o=[
            ('La guerra del Peloponeso', True, 'Atenas contra Esparta.'),
            ('Las guerras médicas', False, 'Heródoto.'),
            ('La retirada de los diez mil', False, 'Jenofonte.'),
            ('La guerra de Troya', False, 'Homero.')]),
        dict(q='En la Región de Murcia la presencia griega se ve sobre todo en…', o=[
            ('Cerámica ática importada en yacimientos ibéricos', True, 'El Cigarralejo, Museo Arqueológico.'),
            ('Una colonia griega en Cartagena', False, 'Cartagena es de fundación púnica.'),
            ('Templos griegos', False, 'No los hay.'),
            ('Inscripciones de Homero', False, 'No.')]),
    ],
    trucos=['Asocia un trágico con una idea: Esquilo, dioses; Sófocles, héroe; Eurípides, pasiones.', 'Heródoto = persas; Tucídides = Peloponeso.', 'Termina cada tema con pervivencia y un ejemplo cercano.'],
    errores=['Atribuir Medea a Sófocles.', 'Confundir comedia antigua y nueva.', 'Decir que Cartagena fue una colonia griega.'],
    videos=[('InU_Eqnd2s4', 'La tragedia: orígenes del teatro griego', 'Mr. Plans Academy')],
    mas=r'''<p>Visita el <a href="https://teatroromano.cartagena.es/" rel="noopener" target="_blank">Museo del Teatro Romano de Cartagena</a> para ver cómo Roma heredó el teatro griego.</p>''',
)
