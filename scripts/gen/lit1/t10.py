from svgs import *
from ._fig import tabla


def figs():
    rows = [('Monólogo interior', 'pensamientos del personaje tal como fluyen, sin narrador visible', AC), ('Flujo de conciencia', 'asociaciones libres, sin puntuación ni orden lógico', C2),
            ('Perspectivismo', 'la misma historia contada desde varios puntos de vista', C3), ('Ruptura temporal', 'saltos atrás (analepsis) y adelante (prolepsis)', C4),
            ('Tiempo subjetivo', 'un día puede ocupar un libro entero', C5), ('Final abierto', 'el lector completa el sentido', C6)]
    f1 = tabla(rows, x2=140, size=12, label='Técnicas de la novela moderna')
    rows2 = [('Proust', 'En busca del tiempo perdido: la memoria involuntaria', AC), ('Kafka', 'La metamorfosis, El proceso: lo absurdo y la angustia', C2),
             ('Joyce', 'Ulises (1922): un día en Dublín', C3), ('Virginia Woolf', 'La señora Dalloway, Una habitación propia', C4),
             ('Thomas Mann', 'La montaña mágica', C5), ('Faulkner', 'El ruido y la furia: voces múltiples', C6)]
    f2 = tabla(rows2, x2=120, size=12, label='Renovadores de la novela')
    return [('Técnicas', f1, 'La novela del siglo XX se interesa menos por lo que pasa fuera y más por lo que pasa dentro de la mente.'),
            ('Autores', f2, 'Entre 1910 y 1930 se publicaron varias de las novelas más influyentes de la historia.')]


T = dict(
    n=10, id='novela', titulo='La renovación de la novela en el siglo XX', bloque='Siglo XX', saberes=['B4', 'C1', 'B5'],
    objetivo='Explicar la crisis del Realismo y la renovación de la novela a principios del siglo XX, conocer la obra de Proust, Kafka, Joyce y Woolf y reconocer técnicas narrativas como el monólogo interior, el flujo de conciencia y la ruptura temporal.',
    flash=[
        'Crisis de principios del XX: guerras, psicoanálisis, relatividad, ciudad moderna.',
        'Proust: la memoria involuntaria (la magdalena).',
        'Kafka: La metamorfosis, El proceso; lo «kafkiano».',
        'Joyce (Ulises) y Woolf (La señora Dalloway): monólogo interior y flujo de conciencia.',
        'Ruptura del tiempo lineal, perspectivismo, finales abiertos.',
    ],
    cero=[
        'A principios del siglo XX los novelistas sintieron que el mundo ya no se podía contar como antes.',
        'Quisieron contar cómo pensamos y recordamos, no solo lo que hacemos.',
        'Son novelas que exigen un lector activo.',
    ],
    fondo=[
        ('Un mundo en crisis', r'''<p>La <b>Primera Guerra Mundial</b>, el <b>psicoanálisis</b> de Freud (el inconsciente), la teoría de la <b>relatividad</b> y la vida en las grandes ciudades cambiaron la forma de ver el mundo. La novela realista, con su narrador omnisciente y su tiempo ordenado, pareció insuficiente. Los novelistas exploraron la <b>conciencia</b>, el <b>tiempo subjetivo</b> y la fragmentación de la experiencia.</p>'''),
        ('Proust y Kafka', r'''<p><b>Marcel Proust</b> escribió <b>En busca del tiempo perdido</b>, una novela en siete volúmenes en la que el narrador recupera su vida a través de la <b>memoria involuntaria</b>: el sabor de una magdalena mojada en té le devuelve de golpe toda su infancia. <b>Franz Kafka</b>, escritor checo en lengua alemana, creó mundos absurdos y angustiosos narrados con frialdad: en <b>La metamorfosis</b> (1915), Gregor Samsa amanece convertido en un insecto y su familia lo va rechazando; en <b>El proceso</b>, Josef K. es detenido y juzgado sin saber de qué se le acusa. De ahí el adjetivo <b>kafkiano</b>: una situación absurda y opresiva, sobre todo burocrática.</p>'''),
        ('Joyce y Woolf', r'''<p><b>James Joyce</b> publicó <b>Ulises</b> (1922), que traslada la Odisea a un solo día (el 16 de junio de 1904) en Dublín, siguiendo a Leopold Bloom. Cada capítulo usa un estilo distinto y el último es el largo <b>monólogo interior</b> sin puntuación de Molly Bloom. <b>Virginia Woolf</b>, en <b>La señora Dalloway</b> (1925), sigue a una mujer de Londres durante un día mientras prepara una fiesta, entrando y saliendo de la mente de varios personajes (<b>flujo de conciencia</b>). En su ensayo <i>Una habitación propia</i> defendió que las mujeres necesitaban independencia económica y un espacio propio para escribir.</p>
<div class="box trap"><b>Cuidado</b> El monólogo interior no es un diálogo con uno mismo en voz alta: reproduce el pensamiento tal como surge, con sus saltos y asociaciones.</div>'''),
        ('Otras voces', r'''<p><b>Thomas Mann</b> (<i>La montaña mágica</i>) reflexionó sobre el tiempo y la crisis de Europa en un sanatorio de los Alpes. <b>William Faulkner</b> contó historias del sur de Estados Unidos con varias voces y saltos temporales (<i>El ruido y la furia</i>). Estas técnicas pasaron después a la novela latinoamericana, al cine (flashbacks, montaje) y a las series actuales con varias líneas temporales.</p>'''),
    ],
    reel='lit1-t10-novela', sim=('tecnicas', 'Técnicas narrativas', 'Lee cada fragmento escrito para el ejercicio y decide qué técnica usa: monólogo interior, analepsis, perspectivismo, estilo indirecto libre…'),
    ejemplos=[
        dict(t='Kafkiano', enun=r'''<p>Pon un ejemplo actual de situación «kafkiana».</p>''',
             sol=r'''<p>Respuesta abierta. Por ejemplo: para pedir un certificado te exigen otro documento, que solo te dan si presentas el certificado que estás pidiendo. Es <b>absurda</b>, <b>opresiva</b> y nadie parece responsable: los rasgos del mundo de Kafka.</p>'''),
        dict(t='Monólogo interior', enun=r'''<p>Escribe tres líneas de monólogo interior de alguien que espera el autobús.</p>''',
             sol=r'''<p>Respuesta abierta. Por ejemplo: «otra vez tarde y el examen a las ocho y si no llega ya cojo el otro pero el otro va por la Alameda y tarda más qué frío tengo». Sin narrador, sin orden lógico, con <b>asociaciones</b> y poca puntuación.</p>'''),
        dict(t='Tiempo', enun=r'''<p>¿Qué relación hay entre Ulises de Joyce y la Odisea?</p>''',
             sol=r'''<p>Joyce toma la estructura de la <b>Odisea</b> (el viaje de regreso de Ulises) y la convierte en un solo día de un hombre corriente en Dublín: Bloom es un Ulises moderno, su esposa Molly es Penélope y el joven Stephen es Telémaco. Es un ejemplo de <b>reescritura</b> de un clásico.</p>'''),
    ],
    test=[
        dict(q='La magdalena de Proust ilustra…', o=[
            ('La memoria involuntaria', True, 'Un sabor despierta el pasado.'),
            ('El absurdo', False, 'Eso es Kafka.'),
            ('El naturalismo', False, 'No.'),
            ('La sátira', False, 'No.')]),
        dict(q='En La metamorfosis, Gregor Samsa…', o=[
            ('Amanece convertido en insecto', True, 'Kafka, 1915.'),
            ('Es juzgado sin saber por qué', False, 'Ese es Josef K.'),
            ('Pasa un día en Dublín', False, 'Ese es Bloom.'),
            ('Prepara una fiesta', False, 'Esa es Clarissa Dalloway.')]),
        dict(q='Ulises de Joyce transcurre en…', o=[
            ('Un solo día en Dublín', True, '16 de junio de 1904.'),
            ('Diez años de viaje', False, 'Eso es la Odisea.'),
            ('Una isla desierta', False, 'No.'),
            ('Un sanatorio', False, 'Eso es La montaña mágica.')]),
        dict(q='Una habitación propia es un ensayo de…', o=[
            ('Virginia Woolf', True, 'Sobre las mujeres y la escritura.'),
            ('Kafka', False, 'No.'),
            ('Proust', False, 'No.'),
            ('Joyce', False, 'No.')]),
    ],
    trucos=['Proust = memoria; Kafka = absurdo; Joyce = un día; Woolf = conciencia.', 'Para reconocer el monólogo interior: primera persona, presente, sin orden lógico.', 'Relaciona cada técnica con su equivalente en el cine.'],
    errores=['Pensar que estas novelas «no tienen argumento»: lo tienen, pero contado de otra manera.', 'Confundir Kafka con un autor de terror.', 'Confundir flujo de conciencia con estilo directo.'],
    videos=[('Z74xRoAu3ls', 'La metamorfosis de Franz Kafka: resumen y análisis', 'Sofia VM')],
    mas=r'''<p>Lee La metamorfosis (es breve) y anota cómo cambia la actitud de cada miembro de la familia hacia Gregor. ¿Qué crees que representa la transformación?</p>''',
)
