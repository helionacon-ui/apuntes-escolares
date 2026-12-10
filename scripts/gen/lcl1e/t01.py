from svgs import *
from ._fig import tabla


def figs():
    rows = [('Castellano', 'oficial en todo el Estado', AC), ('Catalán / valenciano', 'Cataluña, C. Valenciana, Baleares', C2),
            ('Gallego', 'cooficial en Galicia', C3), ('Euskera', 'País Vasco y Navarra; no es románica', C4),
            ('Otras', 'asturleonés, aragonés, aranés', C6)]
    f1 = tabla(rows, x2=150, size=12.5, label='Lenguas de España')
    rows = [('Diacrónica', 'el tiempo: castellano medieval / actual', AC), ('Diatópica', 'el lugar: dialectos (andaluz, murciano, canario…)', C2),
            ('Diastrática', 'el nivel sociocultural: culto, medio, vulgar', C3), ('Diafásica', 'la situación: formal, coloquial (registros)', C4)]
    f2 = tabla(rows, x2=130, size=13, label='Tipos de variedades de la lengua')
    return [('Lenguas de España', f1, 'Todas las lenguas peninsulares menos el euskera proceden del latín.'),
            ('Variedades', f2, 'Ninguna variedad es mejor que otra: cada una se adecua a su contexto.')]


T = dict(
    n=1, id='variedades', titulo='Las lenguas de España y las variedades del español', bloque='Las lenguas y sus hablantes', saberes=['A1', 'A2'],
    objetivo='Conocer el origen y la situación de las lenguas de España y del español en el mundo, distinguir los tipos de variedades lingüísticas, describir el habla de la Región de Murcia y rechazar los prejuicios lingüísticos.',
    flash=[
        'Lenguas románicas de España: castellano, catalán, gallego, asturleonés, aragonés y aranés; el euskera es prerromano.',
        'Bilingüismo: uso de dos lenguas; diglosia: una se reserva para usos de prestigio.',
        'Variedades: diacrónicas (tiempo), diatópicas (lugar), diastráticas (nivel), diafásicas (situación).',
        'El murciano es una variedad meridional del castellano con rasgos aragoneses, catalanes y andaluces.',
        'Un dialecto no es una lengua «peor»: todas las variedades son igual de válidas.',
    ],
    cero=[
        'En España se hablan varias lenguas; el castellano es oficial en todo el país.',
        'Hablamos distinto según de dónde somos, nuestra formación y la situación.',
        'Hablar «bien» es hablar de forma adecuada a la situación.',
    ],
    fondo=[
        ('Origen de las lenguas peninsulares', r'''<p>Con la romanización, el latín vulgar se impuso en casi toda la península, salvo en la zona vasca. Tras la caída del Imperio y la invasión musulmana (711), el latín evolucionó de forma distinta en cada reino cristiano y surgieron los romances: gallego-portugués, asturleonés, castellano, navarroaragonés y catalán. El castellano nació en una pequeña zona de Cantabria y Burgos y se extendió hacia el sur con la Reconquista. Las <b>Glosas Emilianenses</b> (siglo X-XI) contienen anotaciones en romance.</p>'''),
        ('El español en el mundo', r'''<p>El español es lengua oficial en una veintena de países y la segunda lengua del mundo por número de hablantes nativos. Se extendió por América desde 1492. El español de América comparte rasgos con el andaluz y el canario, como el <b>seseo</b> y el uso de <i>ustedes</i> por <i>vosotros</i>; en algunas zonas se da el <b>voseo</b>. La Asociación de Academias de la Lengua Española cuida la unidad de la norma.</p>'''),
        ('Bilingüismo y variedades', r'''<p>En las comunidades con dos lenguas oficiales hay <b>bilingüismo</b> social; si una lengua queda relegada a usos familiares y la otra ocupa los de prestigio, se habla de <b>diglosia</b>. Toda lengua presenta variedades: históricas, geográficas (dialectos), sociales (niveles culto, estándar y vulgar) y situacionales (registros formal y coloquial).</p>'''),
        ('El habla de la Región de Murcia', r'''<p>El murciano es una variedad meridional del castellano. Rasgos frecuentes: aspiración o pérdida de la <i>-s</i> final con abertura de la vocal («loh niñoh»), pérdida de la <i>-d-</i> intervocálica («cansao»), diminutivo en <b>-ico</b> («chiquico») y léxico propio, con aragonesismos y catalanismos: <i>pésol</i> (guisante), <i>bajoca</i> (judía verde), <i>acorrucarse</i>. El <b>panocho</b> es la variedad tradicional de la huerta, con literatura propia. En Cartagena hay además léxico marinero y minero.</p>
<div class="box trap"><b>Cuidado</b> El murciano no es una lengua distinta ni un «castellano mal hablado»: es un dialecto, como el andaluz o el canario.</div>'''),
    ],
    reel='l1e-t1-variedades', sim=('registro', 'Cambia el registro', 'Elige una situación y compara cuatro formas de decir lo mismo, del registro más coloquial al más formal.'),
    ejemplos=[
        dict(t='Identificar la variedad', enun='¿Qué tipo de variedad muestra cada caso? a) «Pos yo no sabía na». b) «Estimado señor:». c) «Fermoso» por «hermoso».',
             sol=r'''<p>a) Vulgarismos («pos», «na»): nivel. b) Fórmula de cortesía escrita: situación. c) Forma medieval: tiempo.</p><p class="sol-ok">a) diastrática; b) diafásica; c) diacrónica.</p>'''),
        dict(t='Rasgos del murciano', enun='Señala los rasgos dialectales en: «Me he comío un plato de bajocas y estoy cansaíco».',
             sol=r'''<p>«comío», «cansaíco»: pérdida de -d- intervocálica. «-ico»: diminutivo. «bajocas»: léxico propio (judías verdes).</p><p class="sol-ok">Pérdida de -d-, diminutivo -ico y léxico dialectal.</p>'''),
        dict(t='Bilingüismo y diglosia', enun='Explica la diferencia entre bilingüismo y diglosia con un ejemplo.',
             sol=r'''<p>Bilingüismo: dos lenguas conviven y se usan en todos los ámbitos. Diglosia: una lengua se usa solo en casa y la otra en la escuela, la administración y los medios.</p><p class="sol-ok">La diglosia es una situación de desequilibrio entre dos lenguas.</p>'''),
    ],
    test=[
        dict(q='¿Qué lengua de España no procede del latín?', o=[('el euskera', True, 'Es prerromana.'), ('el gallego', False, 'Es románica.'), ('el catalán', False, 'Es románica.'), ('el aranés', False, 'Es occitano, románico.')]),
        dict(q='Pronunciar «caza» como «casa» es…', o=[('seseo', True, 'Pronunciar z como s.'), ('ceceo', False, 'Es al revés.'), ('yeísmo', False, 'Es ll = y.'), ('voseo', False, 'Es usar vos.')]),
        dict(q='Las variedades según la situación comunicativa son…', o=[('diafásicas', True, 'Registros.'), ('diatópicas', False, 'Lugar.'), ('diastráticas', False, 'Nivel sociocultural.'), ('diacrónicas', False, 'Tiempo.')]),
        dict(q='«Bajoca» es una palabra murciana que significa…', o=[('judía verde', True, 'Léxico de la huerta.'), ('patata', False, 'No.'), ('guisante', False, 'Es «pésol».'), ('cebolla', False, 'No.')]),
    ],
    trucos=['Recuerda las cuatro variedades con «tiempo, lugar, nivel y situación».', 'En el comentario, cita rasgos concretos del texto.', 'Distingue nivel (formación del hablante) de registro (situación).'],
    errores=['Llamar «lengua» a un dialecto o «dialecto» a una lengua cooficial.', 'Confundir seseo y ceceo.', 'Considerar incorrecto todo rasgo dialectal.'],
    videos=[('pdBbOoDegc8', 'Variedades diacrónicas, diastráticas, diatópicas y diafásicas', 'El don de la palabra')],
    mas=r'''<p>Busca en el Atlas Lingüístico de la Península Ibérica o en vocabularios murcianos cómo se dice «guisante» o «grifo» en los pueblos de la Región. Compara con tus familiares mayores.</p>''',
)
