from svgs import *
from ._fig import tabla


def figs():
    rows = [('Sinalefa', 'vocal + vocal entre palabras = 1', AC), ('Última aguda', '+1 sílaba (canción)', C2), ('Última llana', 'igual', C3), ('Última esdrújula', '−1 sílaba', C4),
            ('Rima consonante', 'todo: canción / corazón', C5), ('Rima asonante', 'solo vocales: mar / San Juan', C6)]
    f1 = tabla(rows, x2=135, size=12, label='Medir y rimar')
    rows2 = [('Comparación', 'tus ojos son como el mar', AC), ('Metáfora', 'las perlas de tu boca (= dientes)', C2), ('Personificación', 'el viento canta', C3),
             ('Hipérbole', 'te lo he dicho mil veces', C4), ('Anáfora', 'repetir al inicio de versos', C5), ('Aliteración', 'repetir sonidos: rr, rr…', C6)]
    f2 = tabla(rows2, x2=130, size=12, label='Recursos literarios')
    return [('Métrica', f1, 'Arte menor: hasta 8 sílabas; arte mayor: 9 o más.'),
            ('Recursos', f2, 'Los recursos juegan con el sonido, el significado o el orden.')]


T = dict(
    n=10, id='lirica', titulo='La lírica: verso, rima y recursos', bloque='Educación literaria', saberes=['C3', 'C1'],
    objetivo='Medir versos aplicando la sinalefa y la ley del acento final, reconocer la rima y las estrofas más frecuentes e identificar los recursos literarios básicos en poemas de autores clásicos y populares.',
    flash=[
        'Verso: cada línea de un poema; estrofa: grupo de versos.',
        'Sinalefa, y +1 / −1 según la última palabra.',
        'Arte menor (≤ 8) y arte mayor (≥ 9).',
        'Rima consonante o asonante; versos libres o sueltos.',
        'Estrofas: pareado, terceto, cuarteto, redondilla, cuarteta, soneto, romance.',
    ],
    cero=[
        'La poesía juega con el ritmo, como una canción.',
        'Contar sílabas es como dar palmadas.',
        'Los recursos hacen que el lenguaje sorprenda.',
    ],
    fondo=[
        ('Medir el verso', r'''<p>Cuenta las sílabas fonéticas: si una palabra termina en vocal y la siguiente empieza por vocal (o h), se unen en <b>sinalefa</b>. Después mira la última palabra: <b>aguda</b> suma 1, <b>llana</b> se queda igual, <b>esdrújula</b> resta 1. Los versos de hasta ocho sílabas son de <b>arte menor</b> (el más popular, el <b>octosílabo</b>); los de nueve o más, de <b>arte mayor</b> (el <b>endecasílabo</b>, de once, el <b>alejandrino</b>, de catorce).</p>'''),
        ('Rima y estrofas', r'''<p><b>Rima consonante</b>: coinciden todos los sonidos desde la última vocal tónica (<i>flores / colores</i>). <b>Asonante</b>: solo las vocales (<i>cielo / beso</i>). Se marca con letras: mayúsculas para arte mayor y minúsculas para arte menor. Estrofas: <b>pareado</b> (aa), <b>terceto</b> (ABA), <b>cuarteto</b> (ABBA), <b>redondilla</b> (abba), <b>cuarteta</b> (abab), <b>soneto</b> (14 endecasílabos: dos cuartetos y dos tercetos) y <b>romance</b> (octosílabos, rima asonante en los pares).</p>'''),
        ('Recursos literarios', r'''<p>De <b>sonido</b>: aliteración, rima. De <b>repetición</b>: anáfora, paralelismo. De <b>significado</b>: comparación (con <i>como</i>), metáfora (identifica dos realidades sin nexo), personificación, hipérbole (exageración), antítesis (ideas opuestas). De <b>orden</b>: hipérbaton (altera el orden normal: <i>del salón en el ángulo oscuro</i>, Bécquer).</p>
<div class="box"><b>Prueba</b> «Volverán las oscuras golondrinas» (Bécquer): vol-ve-rán-las-os-cu-ras-go-lon-dri-nas = 11, llana → endecasílabo.</div>'''),
    ],
    reel='l1e-t10-lirica', sim=('metrica', 'Medidor de versos', 'Elige o escribe un verso: el simulador separa sílabas, marca las sinalefas y aplica la ley del acento final.'),
    ejemplos=[
        dict(t='Medir', enun='Mide: «la mañana de San Juan».',
             sol='<p>la-ma-ña-na-de-San-Juan = 7; Juan es aguda: +1.</p><p class="sol-ok">8 sílabas: octosílabo, arte menor.</p>'),
        dict(t='Rima', enun='¿Qué rima tienen «camino / destino» y «playa / casa»?',
             sol='<p>Compara desde la última vocal tónica.</p><p class="sol-ok">camino/destino: consonante (-ino). playa/casa: asonante (a-a).</p>'),
        dict(t='Recurso', enun='Identifica: «El sol se despereza sobre el Mar Menor».',
             sol='<p>El sol hace algo humano.</p><p class="sol-ok">Personificación.</p>'),
    ],
    test=[
        dict(q='Un verso de 8 sílabas es…', o=[
            ('octosílabo, de arte menor', True, 'Hasta 8: arte menor.'),
            ('octosílabo, de arte mayor', False, 'Arte mayor empieza en 9.'),
            ('endecasílabo', False, 'Tiene 11.'),
            ('alejandrino', False, 'Tiene 14.')]),
        dict(q='Si el verso acaba en palabra aguda…', o=[
            ('se suma una sílaba', True, 'Ley del acento final.'),
            ('se resta una', False, 'Eso es con esdrújula.'),
            ('no cambia', False, 'Eso es con llana.'),
            ('se duplica', False, 'No.')]),
        dict(q='«Tus dientes son perlas» es…', o=[
            ('una metáfora', True, 'Identifica sin «como».'),
            ('una comparación', False, 'No hay «como».'),
            ('una hipérbole', False, 'No exagera.'),
            ('una anáfora', False, 'No repite.')]),
        dict(q='El soneto tiene…', o=[
            ('14 endecasílabos: dos cuartetos y dos tercetos', True, 'Estrofa clásica.'),
            ('8 octosílabos', False, 'No.'),
            ('versos libres', False, 'No.'),
            ('dos pareados', False, 'No.')]),
    ],
    trucos=['Vocal + vocal entre palabras = sinalefa.', 'Aguda +1, llana 0, esdrújula −1.', 'Romance: 8 sílabas, rima asonante en los pares.'],
    errores=['Olvidar la sinalefa.', 'Contar letras en vez de sílabas.', 'Confundir metáfora y comparación.'],
    videos=[('-zX1wElrRrQ', 'La rima asonante y consonante, verso y estrofa', 'SmartFun')],
    mas=r'''<p>Escribe una redondilla (cuatro octosílabos, rima abba) sobre tu lugar favorito de la Región y mide los versos con el simulador.</p>''',
)
