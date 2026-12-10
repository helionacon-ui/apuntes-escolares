from svgs import *
from ._fig import tabla


def figs():
    rows = [('Íberos', 'poblados, escritura, Dama de Elche', AC), ('Celtas', 'centro y oeste: castros', C2), ('Fenicios', 'Gadir (Cádiz)', C3), ('Griegos', 'Emporion', C4), ('Cartagineses', 'Qart Hadasht (Cartagena), h. 227 a. C.', C5),
            ('En la Región', 'La Luz, El Cigarralejo, Coimbra del B. Ancho', C6)]
    f1 = tabla(rows, x2=110, size=13, label='Pueblos prerromanos')
    rows2 = [('218 a. C.', 'Roma desembarca en Ampurias (2.ª guerra púnica)', AC), ('209 a. C.', 'Escipión conquista Qart Hadasht → Carthago Nova', C2), ('19 a. C.', 'fin de la conquista (Cantabria)', C3),
             ('s. I a. C.', 'teatro romano de Carthago Nova', C4), ('Legado', 'latín, derecho, ciudades, calzadas, acueductos', C5)]
    f2 = tabla(rows2, x2=95, size=13, label='Hispania romana')
    return [('Antes de Roma', f1, 'La península era un mosaico de pueblos y colonias.'),
            ('Hispania', f2, 'Carthago Nova fue uno de los grandes puertos de Hispania.')]


T = dict(
    n=11, id='hispania', titulo='Íberos, cartagineses e Hispania romana', bloque='Sociedades y territorios: la Antigüedad', saberes=['B5', 'C1'],
    objetivo='Describir los pueblos prerromanos de la península y las colonizaciones, explicar la conquista y romanización de Hispania y valorar el patrimonio ibérico, púnico y romano de la Región de Murcia, en especial de Carthago Nova.',
    flash=[
        'Íberos (este y sur) y celtas (centro y oeste).',
        'Colonizadores: fenicios, griegos y cartagineses.',
        'Qart Hadasht (h. 227 a. C.) → Carthago Nova (209 a. C.).',
        'Romanización: latín, ciudades, calzadas, derecho.',
        'Teatro romano de Cartagena: finales del siglo I a. C.',
    ],
    cero=[
        'Cartagena se llama así por Cartago.',
        'Los íberos vivían en nuestra Región antes de los romanos.',
        'Muchas ciudades actuales nacieron como ciudades romanas.',
    ],
    fondo=[
        ('Pueblos prerromanos y colonizadores', r'''<p>En el primer milenio a. C. vivían en la península los <b>íberos</b> (este y sur: poblados en alto, cerámica pintada, escritura propia, esculturas como la Dama de Elche) y los <b>celtas</b> (centro y oeste: castros). Llegaron <b>fenicios</b> (Gadir), <b>griegos</b> (Emporion) y <b>cartagineses</b>, que fundaron <b>Qart Hadasht</b> (Cartagena) hacia el 227 a. C. En la Región hay importantes yacimientos íberos: el santuario de La Luz (Murcia), El Cigarralejo (Mula) y Coimbra del Barranco Ancho (Jumilla).</p>'''),
        ('Conquista y romanización', r'''<p>La conquista empezó en el 218 a. C., durante la segunda guerra púnica contra Cartago. En el 209 a. C., <b>Escipión</b> tomó Qart Hadasht, que pasó a llamarse <b>Carthago Nova</b>. La conquista terminó en el 19 a. C. La <b>romanización</b> extendió el <b>latín</b>, el derecho, la moneda, las ciudades con foro, termas, teatro y anfiteatro, las <b>calzadas</b> (como la Vía Augusta) y la religión romana y, más tarde, el cristianismo.</p>'''),
        ('Carthago Nova', r'''<p>Fue un gran puerto y centro minero (plata y plomo de la sierra de Cartagena). Su <b>teatro romano</b>, de finales del siglo I a. C., se descubrió en 1988 y hoy es museo. También se conservan restos de la muralla púnica, el foro, el Augusteum y casas como la de la Fortuna.</p>
<div class="box"><b>Visita</b> Muchos museos de la Región, como el Arqueológico de Murcia o el del Teatro Romano de Cartagena, tienen tarifas reducidas o días gratuitos para estudiantes; consulta su web.</div>'''),
    ],
    reel='gh1e-t11-hispania', sim=('carthago', 'Paseo por Carthago Nova', 'Elige un monumento: verás su época, para qué servía y qué se puede ver hoy.'),
    ejemplos=[
        dict(t='Nombre', enun='¿Qué significan Qart Hadasht y Carthago Nova?',
             sol='<p>Mismo significado en dos lenguas.</p><p class="sol-ok">«Ciudad nueva» en púnico y «Cartago nueva» en latín: la nueva Cartago en Hispania.</p>'),
        dict(t='Romanización', enun='Di tres huellas de la romanización en tu vida diaria.',
             sol='<p>Lengua, derecho, ciudad.</p><p class="sol-ok">El castellano viene del latín; muchas leyes se basan en el derecho romano; calles y ciudades siguen trazados romanos (también el calendario).</p>'),
        dict(t='Íberos', enun='¿Dónde vivían los íberos y qué sabemos de ellos?',
             sol='<p>Fuentes arqueológicas.</p><p class="sol-ok">En el este y sur peninsular, en poblados en alto; conocemos su cerámica, sus santuarios, sus esculturas y su escritura, aunque no la entendemos del todo.</p>'),
    ],
    test=[
        dict(q='Qart Hadasht fue fundada por los…', o=[
            ('cartagineses', True, 'Hacia el 227 a. C.'),
            ('romanos', False, 'La conquistaron en el 209 a. C.'),
            ('griegos', False, 'No.'),
            ('íberos', False, 'No.')]),
        dict(q='La conquista romana de Hispania empezó durante…', o=[
            ('la segunda guerra púnica', True, '218 a. C.'),
            ('el Imperio de Augusto', False, 'Terminó con él.'),
            ('la Edad Media', False, 'No.'),
            ('la guerra de Troya', False, 'No.')]),
        dict(q='El teatro romano de Cartagena es de…', o=[
            ('finales del siglo I a. C.', True, 'Época de Augusto.'),
            ('la Prehistoria', False, 'No.'),
            ('el siglo XV', False, 'No.'),
            ('1988', False, 'Ese año se descubrió.')]),
        dict(q='La romanización es…', o=[
            ('la adopción de la cultura romana', True, 'Lengua, leyes, costumbres.'),
            ('la caída de Roma', False, 'No.'),
            ('un tipo de cerámica', False, 'No.'),
            ('una batalla', False, 'No.')]),
    ],
    trucos=['Íberos este, celtas oeste.', '227 fundan, 209 conquistan.', 'Latín → castellano.'],
    errores=['Pensar que Cartagena la fundaron los romanos.', 'Confundir íberos y celtas.', 'Creer que la conquista fue rápida (duró casi dos siglos).'],
    videos=[('S16UxnlRMGI', 'Carthago Nova: reconstrucción virtual del teatro romano', 'kartageneroo')],
    mas=r'''<p>Diseña una ruta de un día por la Cartagena romana con cinco paradas y explica en una frase qué se ve en cada una.</p>''',
)
