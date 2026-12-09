from svgs import *
from ._fig import tabla, eje


def figs():
    ev = [(-227, 'Qart Hadasht (Asdrúbal)', C3, 0), (-209, 'Escipión la toma', C4, 1), (-44, 'colonia (h. 44 a. C.)', AC, 2), (-5, 'teatro (época de Augusto)', C6, 3),
          (100, 'esplendor', C2, 0), (298, 'capital de la Carthaginense', C5, 1)]
    f1 = eje(ev, -260, 330, 520, 'Carthago Nova')
    rows = [('Teatro romano', 'época de Augusto; redescubierto en 1988', C6), ('Barrio del Foro', 'termas, edificio del atrio, calles (Molinete)', AC), ('Augusteum', 'sede del culto imperial', C3),
            ('Casa de la Fortuna', 'domus con pinturas y mosaicos', C5), ('Minas de plata', 'sierra de Cartagena-La Unión', C4), ('Región de Murcia', 'Begastri (Cehegín), villa de Los Villaricos (Mula)', C2)]
    f2 = tabla(rows, x2=150, size=12, label='Patrimonio romano')
    return [('Historia de Carthago Nova', f1, 'Algunas fechas son aproximadas: la condición de colonia se fecha en época de César o de Augusto.'),
            ('Patrimonio romano', f2, 'Cartagena conserva uno de los conjuntos romanos más importantes de la península.')]


T = dict(
    n=12, id='hispania', titulo='Hispania romana y Carthago Nova', bloque='Legado y patrimonio', saberes=['E1', 'D1'],
    objetivo='Explicar la conquista y la romanización de Hispania, describir la ciudad romana y sus obras públicas, conocer la historia y el patrimonio de Carthago Nova y de la Región de Murcia y leer inscripciones latinas sencillas.',
    flash=[
        '218 a. C.: los romanos desembarcan en Ampurias; la conquista dura unos dos siglos (hasta el 19 a. C.).',
        'Carthago Nova: fundada por Asdrúbal como Qart Hadasht (h. 227 a. C.); tomada por Escipión en el 209 a. C.',
        'Colonia Urbs Iulia Nova Carthago; capital de la provincia Carthaginense desde finales del s. III.',
        'Ciudad romana: foro, templos, teatro, termas, acueducto, calzadas.',
        'Romanización: lengua, derecho, urbanismo, religión, ciudadanía.',
    ],
    cero=[
        'Cartagena fue una de las ciudades más importantes de la Hispania romana.',
        'Hoy se pueden visitar su teatro, sus calles y casas de hace dos mil años.',
        'La herencia romana se nota en el idioma, las leyes, las ciudades y las carreteras.',
    ],
    fondo=[
        ('La conquista de Hispania', r'''<p>Roma llegó a Hispania en el <b>218 a. C.</b>, durante la segunda guerra púnica, para cortar los recursos de Aníbal: los Escipiones desembarcaron en Ampurias. Tras expulsar a los cartagineses, Roma fue conquistando el interior frente a la resistencia de pueblos como los lusitanos (Viriato) y los celtíberos (Numancia, 133 a. C.). La conquista terminó con las guerras cántabras en el 19 a. C. Hispania se dividió primero en dos provincias (Citerior y Ulterior), luego en tres (Tarraconense, Bética y Lusitania) y más tarde en más, entre ellas la <b>Carthaginense</b>. Hispania dio a Roma emperadores (Trajano, Adriano, Teodosio) y escritores (Séneca, Lucano, Marcial, Quintiliano).</p>'''),
        ('Carthago Nova', r'''<p>El general cartaginés <b>Asdrúbal</b> fundó hacia el 227 a. C. <b>Qart Hadasht</b> («ciudad nueva») en una península protegida, con un gran puerto natural y cerca de minas de plata. En el <b>209 a. C.</b> Publio Cornelio <b>Escipión</b> la conquistó con un ataque por la laguna (el Almarjal) aprovechando la marea baja, según cuenta Polibio. Los romanos la llamaron <b>Carthago Nova</b>; en el siglo I a. C. se convirtió en colonia, <i>Colonia Urbs Iulia Nova Carthago</i>. Su riqueza venía de las <b>minas de plata</b> y plomo de la sierra, el comercio del puerto, el esparto y la salazón y el <i>garum</i> (salsa de pescado). Con Augusto se monumentalizó: teatro, foro, templos. Diocleciano la hizo capital de la provincia <b>Carthaginensis</b>.</p>'''),
        ('La ciudad romana y su patrimonio', r'''<p>Las ciudades romanas tenían un <b>foro</b> (plaza pública con templos, basílica y curia), <b>termas</b>, edificios de espectáculos, <b>acueductos</b> y alcantarillado, y estaban unidas por <b>calzadas</b>. En Cartagena se conservan el <b>Teatro Romano</b>, redescubierto en 1988 y abierto como museo, de época de Augusto; el <b>Barrio del Foro Romano</b> en el cerro del Molinete, con termas y edificios públicos; el <b>Augusteum</b>; la <b>Casa de la Fortuna</b> y una gran colección de inscripciones en el Museo Arqueológico Municipal. En la Región también destacan la ciudad de <b>Begastri</b> (Cehegín) y la villa de <b>Los Villaricos</b> (Mula), una explotación agrícola con almazara.</p>
<div class="box trap"><b>Cuidado</b> La muralla púnica de Cartagena es cartaginesa, anterior a la conquista romana: no es un monumento romano.</div>'''),
        ('Leer una inscripción', r'''<p>La <b>epigrafía</b> estudia los textos grabados en piedra, bronce u otros soportes. Las inscripciones usan muchas <b>abreviaturas</b>: D M (Dis Manibus, «a los dioses Manes», en las funerarias), H S E (hic situs est, «aquí yace»), S T T L (sit tibi terra levis, «que la tierra te sea leve»), ANN (annorum, «de años»), F (filius, «hijo»). Una inscripción típica: <i>D M · M · VALERIUS · F · ANN · XXV · H S E · S T T L</i> → «A los dioses Manes. Marco Valerio, hijo de…, de 25 años, aquí yace. Que la tierra te sea leve».</p>'''),
    ],
    reel='lat1-t12-hispania', sim=('carthago', 'Paseo por Carthago Nova', 'Elige un lugar de la Cartagena romana o de la Región: qué era, qué se conserva, de qué época es y qué palabras latinas aprendes allí.'),
    ejemplos=[
        dict(t='Inscripción', enun=r'''<p>Desarrolla y traduce: <i>D · M · CORNELIA · L · F · ANN · XXX · H · S · E</i>.</p>''',
             sol=r'''<p><i>Dis Manibus. Cornelia, Lucii filia, annorum triginta, hic sita est.</i> → «<b>A los dioses Manes. Cornelia, hija de Lucio, de treinta años, aquí yace</b>». (Con mujer, <i>sita</i>; L = Lucius en genitivo.)</p>'''),
        dict(t='Texto traducido', enun=r'''<p>Polibio, historiador griego, cuenta que Escipión supo por pescadores que la laguna que rodeaba la ciudad era vadeable con la marea baja. ¿Qué nos dice esto de la geografía antigua de Cartagena?</p>''',
             sol=r'''<p>Que la ciudad estaba casi rodeada de agua: el mar al sur y una <b>laguna</b> al norte (el Almarjal, hoy desecada y urbanizada), unida a tierra por un istmo estrecho. Esa posición defensiva y su puerto explican que Asdrúbal la eligiera.</p>'''),
        dict(t='Romanización', enun=r'''<p>Da tres ejemplos de la herencia romana que puedes ver hoy en la Región de Murcia.</p>''',
             sol=r'''<p>1) La <b>lengua</b>: el castellano. 2) El <b>urbanismo</b> y monumentos: teatro y foro de Cartagena. 3) Las <b>vías de comunicación</b>: muchas carreteras siguen trazados de calzadas antiguas. También el derecho, el calendario y el cultivo del olivo y la vid.</p>'''),
    ],
    test=[
        dict(q='¿Quién fundó Qart Hadasht, la futura Carthago Nova?', o=[
            ('El cartaginés Asdrúbal', True, 'Hacia el 227 a. C.'),
            ('Escipión', False, 'Él la conquistó.'),
            ('Augusto', False, 'La monumentalizó.'),
            ('Aníbal', False, 'Era su cuñado, pero no la fundó.')]),
        dict(q='Escipión conquistó Carthago Nova en…', o=[
            ('209 a. C.', True, 'Segunda guerra púnica.'),
            ('218 a. C.', False, 'Desembarco en Ampurias.'),
            ('44 a. C.', False, 'No.'),
            ('476 d. C.', False, 'No.')]),
        dict(q='«H S E» en una inscripción funeraria significa…', o=[
            ('hic situs est: «aquí yace»', True, 'Fórmula habitual.'),
            ('«hijo de»', False, 'Eso es F (filius).'),
            ('«a los dioses Manes»', False, 'Eso es D M.'),
            ('«de años»', False, 'Eso es ANN.')]),
        dict(q='La principal riqueza minera de Carthago Nova era…', o=[
            ('La plata', True, 'De la sierra de Cartagena-La Unión.'),
            ('El oro', False, 'No.'),
            ('El carbón', False, 'No.'),
            ('El cobre', False, 'No principalmente.')]),
    ],
    trucos=['Tres fechas de Cartagena: 227 (fundación púnica), 209 (Escipión), época de Augusto (teatro).', 'En las inscripciones, desarrolla primero las abreviaturas y luego traduce.', 'Relaciona cada monumento con su función: teatro, espectáculo; foro, política; termas, higiene.'],
    errores=['Atribuir la muralla púnica a los romanos.', 'Confundir la fundación cartaginesa con la conquista romana.', 'Traducir las abreviaturas sin desarrollarlas.'],
    videos=[('S16UxnlRMGI', 'Carthago Nova: reconstrucción virtual del teatro romano', 'kartageneroo')],
    mas=r'''<p>Visita el Museo del Teatro Romano de Cartagena y el Barrio del Foro Romano. Antes, repasa el plano de un teatro (cávea, orchestra, scaena) y busca en la visita cada parte. Fotografía una inscripción e intenta desarrollarla.</p>''',
)
