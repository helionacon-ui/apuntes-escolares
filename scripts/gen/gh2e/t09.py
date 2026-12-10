from svgs import *
from ._fig import tabla


def figs():
    rows = [('Monasterios', 'oración, trabajo y copia de libros (scriptorium)', AC), ('Cluny y el Císter', 'órdenes que reforman la vida monástica', C2), ('Mendicantes', 'franciscanos y dominicos predican en las ciudades', C3),
            ('Universidades', 'Bolonia, París, Salamanca (1218)', C4), ('Camino de Santiago', 'peregrinación que difunde arte e ideas', C5), ('Escuela de Traductores', 'Toledo: textos árabes y griegos al latín y al castellano', C6)]
    f1 = tabla(rows, x2=165, size=12, label='Iglesia y cultura')
    rows2 = [('Lenguas', 'latín culto; nacen el castellano, el catalán, el gallego…', AC), ('Glosas', 'anotaciones en romance en San Millán y Silos', C2), ('Cantar de mio Cid', 'poema épico castellano (s. XII-XIII)', C3),
             ('Gonzalo de Berceo', 'primer poeta castellano de nombre conocido', C4), ('Cruzadas', 'expediciones a Tierra Santa (1096-1291)', C5), ('Tres culturas', 'cristianos, musulmanes y judíos en la península', C6)]
    f2 = tabla(rows2, x2=150, size=12, label='Lenguas y cultura')
    return [('Una sociedad religiosa', f1, 'La Iglesia organizaba buena parte de la vida: el calendario, la enseñanza, la asistencia a pobres y enfermos.'),
            ('Nacen nuestras lenguas', f2, 'El castellano escrito avanzó mucho con Alfonso X.')]


T = dict(
    n=9, id='iglesia-cultura', titulo='La Iglesia y la cultura medieval', bloque='Sociedades y territorios: la Edad Media', saberes=['B6', 'C1'],
    objetivo='Valorar el papel de la Iglesia en la sociedad medieval, describir la vida en los monasterios, el nacimiento de las universidades y las lenguas romances, y analizar la convivencia y los conflictos entre culturas.',
    flash=[
        'La Iglesia: poder espiritual, económico y cultural.',
        'Monasterios: «ora et labora»; copia de manuscritos.',
        'Universidades desde el siglo XII; Salamanca en 1218.',
        'Camino de Santiago: ruta de peregrinación y de intercambio.',
        'Lenguas romances, Cantar de mio Cid y Escuela de Traductores de Toledo.',
    ],
    cero=[
        'Las campanas marcaban las horas del día.',
        'Durante siglos los libros se copiaban a mano en los monasterios.',
        'El español nació en la Edad Media.',
    ],
    fondo=[
        ('La Iglesia', r'''<p>La Iglesia, encabezada por el <b>papa</b>, tenía una enorme influencia: bautizos, bodas y entierros, fiestas del calendario, educación y asistencia en hospitales. Poseía muchas tierras y cobraba el <b>diezmo</b>. El clero <b>secular</b> (obispos, párrocos) vivía entre los fieles; el <b>regular</b> (monjes, frailes) seguía una regla. Los monasterios benedictinos, como los de <b>Cluny</b> y el <b>Císter</b>, siguieron el lema «reza y trabaja»; en sus <b>scriptoria</b> se copiaban libros. En el siglo XIII surgieron las órdenes <b>mendicantes</b> (franciscanos y dominicos), que predicaban en las ciudades; en Murcia se instalaron pronto, tras 1266.</p>'''),
        ('Cultura y universidades', r'''<p>El <b>latín</b> era la lengua de la Iglesia y la cultura, pero el pueblo hablaba lenguas <b>romances</b>. Las <b>Glosas Emilianenses</b> (San Millán de la Cogolla) contienen algunas de las primeras palabras escritas en romance. En el siglo XII nacieron las <b>universidades</b> (Bolonia, París, Oxford; <b>Salamanca</b> en 1218). La <b>Escuela de Traductores de Toledo</b> tradujo obras científicas árabes y griegas, que llegaron así a Europa. El <b>Camino de Santiago</b> atrajo peregrinos de toda Europa y difundió el arte románico.</p>'''),
        ('Convivencia y conflicto', r'''<p>En la península convivieron <b>cristianos, musulmanes y judíos</b>, con intercambios culturales, pero también con desigualdad y violencia. Las <b>Cruzadas</b> (1096-1291) enfrentaron a cristianos y musulmanes por Jerusalén. En el siglo XIV se extendió el antijudaísmo: en 1391 hubo asaltos a juderías en muchas ciudades. Conocer este pasado nos ayuda a valorar hoy la libertad religiosa y el respeto.</p>
<div class="box trap"><b>Cuidado</b> «Convivencia de tres culturas» no significa igualdad: las minorías tenían menos derechos y pagaban impuestos especiales.</div>'''),
    ],
    reel='gh2-t9-cultura', sim=('cultura', 'Fichas de cultura medieval', 'Elige un concepto o personaje y lee su ficha; después pon a prueba lo aprendido.'),
    ejemplos=[
        dict(t='Monasterio', enun='¿Por qué los monasterios fueron tan importantes para la cultura?',
             sol='<p>Libros.</p><p class="sol-ok">Porque en sus scriptoria se copiaron y conservaron muchos textos antiguos, y tenían escuelas y bibliotecas.</p>'),
        dict(t='Camino', enun='Explica por qué el Camino de Santiago difundió ideas y arte.',
             sol='<p>Movimiento de personas.</p><p class="sol-ok">Porque miles de peregrinos de toda Europa recorrían la ruta, con iglesias, hospitales y ciudades que se influían mutuamente.</p>'),
        dict(t='Lenguas', enun='¿Qué son las lenguas romances? Cita cuatro.',
             sol='<p>Derivan del latín.</p><p class="sol-ok">Lenguas nacidas del latín hablado: castellano, catalán, gallego-portugués, francés, italiano.</p>'),
    ],
    test=[
        dict(q='El lema de los benedictinos era…', o=[
            ('«reza y trabaja»', True, 'Ora et labora.'),
            ('«libertad, igualdad, fraternidad»', False, 'No.'),
            ('«divide y vencerás»', False, 'No.'),
            ('«conócete a ti mismo»', False, 'No.')]),
        dict(q='La Universidad de Salamanca se fundó en…', o=[
            ('1218', True, 'Una de las más antiguas de Europa.'),
            ('1492', False, 'No.'),
            ('1085', False, 'No.'),
            ('800', False, 'No.')]),
        dict(q='La Escuela de Traductores estaba en…', o=[
            ('Toledo', True, 'Traducía del árabe y el griego.'),
            ('Murcia', False, 'Allí estuvo la escuela de al-Riquti.'),
            ('Santiago', False, 'No.'),
            ('Córdoba', False, 'No.')]),
        dict(q='Los franciscanos y dominicos eran órdenes…', o=[
            ('mendicantes', True, 'Vivían de limosnas y predicaban en las ciudades.'),
            ('militares', False, 'No.'),
            ('de caballería', False, 'No.'),
            ('protestantes', False, 'No.')]),
    ],
    trucos=['Secular = en el mundo; regular = con regla.', 'Monasterio copia, universidad enseña.', 'Latín culto, romance hablado.'],
    errores=['Pensar que en la Edad Media no había cultura.', 'Idealizar la convivencia de tres culturas.', 'Confundir clero secular y regular.'],
    videos=[('1rXB4TUCFxY', 'Los monasterios medievales', 'Los Viajes de Aspasia')],
    mas=r'''<p>Busca información sobre las Glosas Emilianenses (web del monasterio de San Millán de la Cogolla, en La Rioja) y escribe tres palabras de tu lengua que reconozcas en ellas.</p>''',
)
