from svgs import *
from ._fig import rejilla, tabla


def figs():
    f1 = rejilla(['Cómo suena', 'Ejemplos'], [('Cuerda', ['vibra una cuerda', 'violín, guitarra, laúd, piano']), ('Viento madera', ['bisel o lengüeta', 'flauta, clarinete, saxofón']),
                                            ('Viento metal', ['vibran los labios', 'trompeta, trombón, tuba']), ('Percusión', ['golpe o sacudida', 'timbales, caja, castañuelas']),
                                            ('Electrófonos', ['electricidad', 'sintetizador, guitarra eléctrica'])],
                 w0=110, cw=170, rh=26, size=12, label='Familias de instrumentos')
    rows = [('Orquesta sinfónica', 'cuerda, madera, metal y percusión', AC), ('Banda', 'viento y percusión (bandas municipales)', C2), ('Grupo de rock o pop', 'voz, guitarras, bajo, batería, teclados', C3),
            ('Big band de jazz', 'saxos, trompetas, trombones y sección rítmica', C4), ('Rondalla / cuadrilla', 'guitarras, laúdes, bandurrias (Región de Murcia)', C5), ('Coro', 'soprano, contralto, tenor, bajo', C6)]
    f2 = tabla(rows, x2=165, size=12, label='Agrupaciones')
    return [('Instrumentos', f1, 'Clasificación tradicional por la forma de producir el sonido.'),
            ('Agrupaciones', f2, 'Cada estilo tiene sus agrupaciones típicas.')]


T = dict(
    n=5, id='timbre', titulo='Timbre, instrumentos y agrupaciones', bloque='Escucha y análisis', saberes=['A3', 'A1'],
    objetivo='Explicar el timbre a partir de los armónicos, clasificar instrumentos por la forma de producir sonido, reconocer voces y agrupaciones habituales.',
    flash=[
        'Cualidades del sonido: altura, duración, intensidad y timbre.',
        'Timbre: la «voz» propia de cada instrumento, debida a sus armónicos.',
        'Familias: cuerda, viento madera, viento metal, percusión y electrófonos.',
        'Voces: soprano, contralto (mujeres); tenor, bajo (hombres).',
        'Agrupaciones: orquesta, banda, coro, grupo de rock, big band, rondalla.',
    ],
    cero=[
        'Reconoces la voz de un amigo sin verlo: eso es el timbre.',
        'Cada instrumento produce el sonido de una manera.',
        'Juntos forman orquestas, bandas y grupos.',
    ],
    fondo=[
        ('¿Qué es el timbre?', r'''<p>Cuando un instrumento toca una nota no produce una sola frecuencia: suena la <b>fundamental</b> (que marca la altura) y una serie de <b>armónicos</b> (múltiplos de ella) con distinta intensidad. Esa mezcla es el <b>timbre</b>. La flauta tiene pocos armónicos y suena dulce; la trompeta, muchos, y suena brillante.</p>'''),
        ('Instrumentos y voces', r'''<p>Por la forma de producir el sonido: <b>cordófonos</b> (cuerda frotada, pulsada o percutida), <b>aerófonos</b> (viento madera y metal), <b>membranófonos</b> e <b>idiófonos</b> (percusión) y <b>electrófonos</b>. Las voces se clasifican por su registro: soprano, mezzosoprano y contralto; tenor, barítono y bajo.</p>'''),
        ('Agrupaciones', r'''<p>La <b>orquesta sinfónica</b> reúne cuerda, maderas, metales y percusión. La <b>banda</b>, muy arraigada en los pueblos de la Región, prescinde de la cuerda frotada. En la música popular hay <b>grupos</b> con voz, guitarras, bajo y batería; en el jazz, la <b>big band</b>; y en el folclore murciano, las <b>rondallas</b> y <b>cuadrillas</b> con guitarras, laúdes y bandurrias.</p>
<div class="box trap"><b>Cuidado</b> El saxofón es de metal pero pertenece al viento madera: suena con una lengüeta de caña.</div>'''),
    ],
    reel='mu2-t5-timbre', sim=('armonicos', 'Laboratorio de timbre', 'Elige un timbre y una nota: verás sus armónicos y su forma de onda, y podrás escuchar la diferencia.'),
    ejemplos=[
        dict(t='Clasificar', enun='Clasifica: laúd, clarinete, timbal, trombón, sintetizador.',
             sol='<p>Laúd: cuerda pulsada. Clarinete: viento madera. Timbal: percusión (membranófono). Trombón: viento metal. Sintetizador: electrófono.</p><p class="sol-ok">Cinco familias.</p>'),
        dict(t='Armónicos', enun='Una nota de 220 Hz: ¿cuáles son sus tres primeros armónicos por encima de la fundamental?',
             sol='<p>440, 660 y 880 Hz (2, 3 y 4 veces la fundamental).</p><p class="sol-ok">Múltiplos.</p>'),
        dict(t='Agrupación', enun='¿Qué diferencia una banda de una orquesta?',
             sol='<p>La orquesta tiene sección de cuerda frotada (violines, violas, violonchelos, contrabajos); la banda se basa en viento y percusión.</p><p class="sol-ok">La cuerda.</p>'),
    ],
    test=[
        dict(q='El timbre depende de…', o=[
            ('los armónicos', True, 'Su mezcla e intensidad.'),
            ('solo de la intensidad', False, 'Eso es el volumen.'),
            ('la duración', False, 'No.'),
            ('el compás', False, 'No.')]),
        dict(q='El saxofón es de…', o=[
            ('viento madera', True, 'Lengüeta de caña.'),
            ('viento metal', False, 'Aunque sea de metal.'),
            ('cuerda', False, 'No.'),
            ('percusión', False, 'No.')]),
        dict(q='La voz masculina más grave es…', o=[
            ('bajo', True, 'Registro grave.'),
            ('tenor', False, 'Aguda masculina.'),
            ('soprano', False, 'Femenina aguda.'),
            ('contralto', False, 'Femenina grave.')]),
        dict(q='Una agrupación típica del folclore murciano es…', o=[
            ('la cuadrilla', True, 'Guitarras, laúdes, violín, platillos…'),
            ('la big band', False, 'Jazz.'),
            ('el cuarteto de cuerda', False, 'Música clásica.'),
            ('la orquesta sinfónica', False, 'No.')]),
    ],
    trucos=['Altura = fundamental; timbre = armónicos.', 'Madera o metal: mira cómo se produce el sonido.', 'SATB: soprano, alto, tenor, bajo.'],
    errores=['Clasificar el saxofón como metal.', 'Confundir timbre con intensidad.', 'Pensar que la banda lleva violines.'],
    videos=[('Ieuxuvo3wF0', 'Los instrumentos de cuerda (episodio 1)', 'Smile and Learn - Español')],
    mas=r'''<p>Asiste a un concierto de la banda municipal de tu localidad o de un conservatorio de la Región y anota qué instrumentos reconoces.</p>''',
)
