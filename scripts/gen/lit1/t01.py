from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Llamada', ['el héroe sale', 'de su mundo'], AC), ('Pruebas', ['monstruos,', 'tentaciones'], C2), ('Ayudantes', ['dioses, amigos,', 'objetos mágicos'], C3),
                ('Descenso', ['viaje al inframundo', 'o gran crisis'], C4), ('Hazaña', ['victoria o', 'conocimiento'], C5), ('Regreso', ['vuelve cambiado'], C6)],
               label='El viaje del héroe', bw=104, gap=22, h=66, size=11, filas=2)
    rows = [('Gilgamesh', 'Mesopotamia, h. 2100-1200 a. C.: la búsqueda de la inmortalidad', AC), ('Ilíada', 'Homero, s. VIII a. C.: la cólera de Aquiles en Troya', C2),
            ('Odisea', 'Homero: el regreso de Ulises a Ítaca', C3), ('Eneida', 'Virgilio, s. I a. C.: Eneas funda el linaje de Roma', C4),
            ('Mahabharata', 'India: la guerra entre dos ramas de una familia', C5), ('Cantar de Roldán', 'Francia, s. XI-XII: la muerte heroica en Roncesvalles', C6)]
    f2 = tabla(rows, x2=130, size=12, label='Grandes epopeyas')
    return [('El viaje del héroe', f1, 'Muchas epopeyas y películas siguen este esquema: salida, pruebas, crisis y regreso transformado.'),
            ('Grandes epopeyas', f2, 'La épica nace en culturas orales: se recitaba de memoria y por eso repite fórmulas y epítetos.')]


T = dict(
    n=1, id='epica', titulo='Épica y mito: los primeros héroes', bloque='Antigüedad', saberes=['B1', 'A1'],
    objetivo='Reconocer los rasgos de la épica antigua, leer fragmentos traducidos de Gilgamesh, la Ilíada, la Odisea y la Eneida, identificar el esquema del viaje del héroe y rastrear su pervivencia en la literatura y el cine actuales.',
    flash=[
        'Épica: relato en verso de hazañas de héroes que representan a un pueblo.',
        'Gilgamesh, el texto épico más antiguo conservado: amistad, muerte e inmortalidad.',
        'Homero: Ilíada (guerra) y Odisea (viaje y regreso).',
        'Rasgos: invocación a la Musa, epítetos, fórmulas, intervención de los dioses.',
        'El viaje del héroe sigue vivo en novelas, cómics, películas y videojuegos.',
    ],
    cero=[
        'Las primeras historias que conservamos cuentan aventuras de héroes.',
        'Se transmitían de memoria antes de escribirse.',
        'Ulises, Aquiles o Gilgamesh son abuelos de los superhéroes.',
    ],
    fondo=[
        ('Qué es la épica', r'''<p>La <b>épica</b> es un relato extenso, en verso, que narra las hazañas de un <b>héroe</b> en un tiempo remoto, con intervención de fuerzas sobrenaturales. Nace en culturas <b>orales</b>: los aedos recitaban de memoria y usaban <b>fórmulas</b> repetidas («la aurora de rosados dedos») y <b>epítetos</b> fijos («Aquiles, el de los pies ligeros») que les ayudaban a componer. El narrador es omnisciente y empieza muchas veces <b>in medias res</b>, en mitad de la acción. La epopeya transmite los valores de una comunidad: el honor, la gloria, la hospitalidad, la lealtad.</p>'''),
        ('Gilgamesh', r'''<p>El <b>Poema de Gilgamesh</b>, escrito en tablillas de arcilla en Mesopotamia, es la obra épica más antigua que conservamos. Gilgamesh, rey de Uruk, se hace amigo de Enkidu, un hombre salvaje; juntos vencen a monstruos, pero los dioses castigan a Enkidu con la muerte. Desesperado, Gilgamesh busca la <b>inmortalidad</b> y llega hasta Utnapishtim, el superviviente de un diluvio. Fracasa, pero vuelve a Uruk aceptando su condición mortal. Es una reflexión sobre la amistad, el duelo y los límites humanos.</p>'''),
        ('Homero y Virgilio', r'''<p>La <b>Ilíada</b> cuenta unos días del último año de la guerra de Troya: la <b>cólera de Aquiles</b>, ofendido por Agamenón, su retirada del combate, la muerte de su amigo Patroclo y su venganza sobre Héctor. Termina con un momento de compasión: Príamo, el anciano rey troyano, pide a Aquiles el cadáver de su hijo. La <b>Odisea</b> narra el <b>regreso</b> de Ulises (Odiseo) a Ítaca tras diez años de viaje (el cíclope, Circe, las sirenas) y su venganza contra los pretendientes de Penélope. La <b>Eneida</b> de Virgilio, ya en latín, imita a Homero para contar cómo el troyano Eneas llega a Italia, origen mítico de Roma.</p>
<div class="box trap"><b>Cuidado</b> El caballo de Troya no aparece contado en la Ilíada: se menciona en la Odisea y lo narra con detalle la Eneida.</div>'''),
        ('El viaje del héroe hoy', r'''<p>Los estudiosos de los mitos han observado que muchos relatos repiten un esquema: el héroe deja su mundo, supera pruebas con ayudantes, atraviesa una gran crisis (a veces un descenso al mundo de los muertos) y regresa transformado. Ese esquema se reconoce en novelas fantásticas, sagas de ciencia ficción, películas de animación y videojuegos. Leer la épica antigua ayuda a entender por qué esas historias nos atrapan.</p>'''),
    ],
    reel='lit1-t1-epica', sim=('epopeyas', 'Explorador de epopeyas', 'Elige una epopeya: época, héroe, argumento, temas y huellas en la cultura actual. Después, pon a prueba lo que sabes.'),
    ejemplos=[
        dict(t='Epítetos', enun=r'''<p>¿Por qué Homero llama a Ulises «el de muchos recursos» y a Aquiles «el de los pies ligeros» una y otra vez?</p>''',
             sol=r'''<p>Son <b>epítetos épicos</b>: fórmulas fijas que definen al personaje por su rasgo esencial (la astucia de Ulises, la rapidez de Aquiles). Ayudaban al recitador a improvisar el verso y al oyente a reconocer a los personajes. Son una huella de la <b>transmisión oral</b>.</p>'''),
        dict(t='Comparar héroes', enun=r'''<p>Compara a Aquiles y a Ulises como héroes.</p>''',
             sol=r'''<p><b>Aquiles</b> es el héroe de la <b>fuerza</b> y del honor: prefiere una vida corta y gloriosa. <b>Ulises</b> es el héroe de la <b>inteligencia</b>: sobrevive gracias a la astucia y a la paciencia, y su meta no es la gloria, sino volver a casa. Representan dos ideales distintos.</p>'''),
        dict(t='Pervivencia', enun=r'''<p>Pon un ejemplo actual de relato que siga el esquema del viaje del héroe.</p>''',
             sol=r'''<p>Respuesta abierta. Por ejemplo, una saga de fantasía en la que un joven sin importancia deja su aldea, recibe ayuda de un mentor, pierde a un amigo en una gran batalla y vuelve convertido en otro. Justifica cada etapa con un momento concreto de la obra elegida.</p>'''),
    ],
    test=[
        dict(q='La obra épica más antigua conservada es…', o=[
            ('El Poema de Gilgamesh', True, 'Mesopotamia.'),
            ('La Ilíada', False, 'Es posterior.'),
            ('La Eneida', False, 'Es del s. I a. C.'),
            ('El Cantar de Roldán', False, 'Es medieval.')]),
        dict(q='La Ilíada trata sobre todo de…', o=[
            ('La cólera de Aquiles', True, 'Unos días del último año de la guerra.'),
            ('El regreso de Ulises', False, 'Es la Odisea.'),
            ('La fundación de Roma', False, 'Es la Eneida.'),
            ('La búsqueda de la inmortalidad', False, 'Es Gilgamesh.')]),
        dict(q='Empezar «in medias res» significa…', o=[
            ('Empezar en mitad de la acción', True, 'Luego se cuenta lo anterior.'),
            ('Empezar por el final', False, 'No exactamente.'),
            ('Empezar con una invocación', False, 'Eso es otro rasgo.'),
            ('Empezar en verso', False, 'No.')]),
        dict(q='Los epítetos épicos se explican por…', o=[
            ('La transmisión oral', True, 'Fórmulas que ayudan a memorizar.'),
            ('La censura', False, 'No.'),
            ('La rima', False, 'La épica griega no rimaba.'),
            ('El teatro', False, 'No.')]),
    ],
    trucos=['Para cada epopeya, recuerda: héroe, conflicto, viaje y final.', 'Busca epítetos y fórmulas: son la marca de la épica oral.', 'Relaciona cada héroe con un valor (honor, astucia, piedad).'],
    errores=['Confundir la Ilíada con la Odisea.', 'Pensar que la épica es una novela en prosa.', 'Contar el caballo de Troya como episodio de la Ilíada.'],
    videos=[('J5b7vbC7Eqg', 'De qué trata la Ilíada de Homero (resumen en 9 minutos)', 'RobbyBook')],
    mas=r'''<p>Lee el canto IX de la Odisea (el cíclope) en una buena traducción y después compáralo con alguna versión en cómic o en película. ¿Qué se conserva y qué cambia?</p>''',
)
