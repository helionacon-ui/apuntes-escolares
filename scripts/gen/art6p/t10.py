from svgs import *
from ._fig import tabla


def figs():
    rows = [('Cuerda', 'violín, guitarra, laúd, arpa', C4), ('Viento madera', 'flauta, clarinete, oboe', C6), ('Viento metal', 'trompeta, trombón, tuba', C3),
            ('Percusión', 'tambor, timbales, xilófono', C5), ('Teclado', 'piano, órgano', C2)]
    f1 = tabla(rows, x2=160, size=15, label='Familias de instrumentos')
    rows2 = [('Soprano', 'mujer o niño, aguda', C4), ('Contralto', 'mujer, grave', C3), ('Tenor', 'hombre, aguda', AC), ('Bajo', 'hombre, grave', C2)]
    f2 = tabla(rows2, x2=130, size=15, label='Tipos de voz')
    return [('Cómo suenan', f1, 'Se clasifican por lo que vibra: una cuerda, el aire de un tubo o una superficie que se golpea.'),
            ('La voz humana', f2, 'Antes de cambiar la voz en la pubertad, niños y niñas cantan como sopranos o contraltos.')]


T = dict(
    n=10, id='instrumentos', titulo='La voz y los instrumentos', bloque='Creación e interpretación', saberes=['B6'],
    objetivo='Clasificar los instrumentos por familias, reconocer los tipos de voz, conocer las agrupaciones musicales y cuidar la voz al cantar.',
    flash=[
        'Cuerda: vibra una cuerda (frotada, pulsada o percutida).',
        'Viento: vibra el aire dentro de un tubo (madera o metal).',
        'Percusión: se golpea, se sacude o se raspa.',
        'Voces: soprano, contralto, tenor y bajo.',
        'Agrupaciones: coro, banda, orquesta, rondalla, cuadrilla.',
    ],
    cero=[
        'La flauta dulce del cole es un instrumento de viento madera, aunque sea de plástico.',
        'La guitarra es de cuerda pulsada; el violín, de cuerda frotada.',
        'Un coro canta a varias voces, unas agudas y otras graves.',
    ],
    fondo=[
        ('Familias de instrumentos', r'''<p>En la <b>cuerda</b>, el sonido sale de una cuerda tensa que se <b>frota</b> con un arco (violín), se <b>pulsa</b> con los dedos (guitarra, laúd, bandurria) o se <b>golpea</b> (piano). En el <b>viento</b>, vibra el aire de un tubo: los de <b>madera</b> (flauta, clarinete) y los de <b>metal</b> (trompeta, tuba), que suenan más potentes. En la <b>percusión</b>, se golpea, se sacude o se raspa: unos dan notas (xilófono, timbales) y otros no (caja, platillos, castañuelas).</p>'''),
        ('La voz', r'''<p>La voz es el instrumento que siempre llevamos encima. Se produce al vibrar las <b>cuerdas vocales</b>. Las voces de mujer son <b>soprano</b> (aguda) y <b>contralto</b> (grave); las de hombre, <b>tenor</b> (aguda) y <b>bajo</b> (grave).</p>
<div class="box tip"><b>Cuida tu voz</b> Bebe agua, no grites y respira con el abdomen antes de cantar.</div>'''),
        ('Agrupaciones', r'''<p>Un <b>coro</b> reúne voces; una <b>orquesta</b>, cuerda, viento y percusión; una <b>banda</b>, sobre todo viento y percusión. En la Región de Murcia casi cada municipio tiene su banda de música, y las <b>rondallas</b> y <b>cuadrillas</b> tocan guitarras, laúdes y bandurrias.</p>'''),
    ],
    reel='a6p-t10-instrumentos', sim=('orquesta', 'Instrumentos de la orquesta', 'Elige un instrumento, lee a qué familia pertenece y escucha una nota de ejemplo.'),
    ejemplos=[
        dict(t='Clasificar', enun='Clasifica: laúd, tuba, castañuelas, clarinete.',
             sol='<p>Mira qué vibra en cada uno.</p><p class="sol-ok">Laúd: cuerda pulsada. Tuba: viento metal. Castañuelas: percusión. Clarinete: viento madera.</p>'),
        dict(t='Voz', enun='Un hombre canta notas muy graves en el coro. ¿Qué voz tiene?',
             sol='<p>Voz de hombre y grave.</p><p class="sol-ok">Bajo.</p>'),
        dict(t='Agrupación', enun='Una agrupación toca en la procesión con trompetas, clarinetes, tambores y bombo. ¿Qué es?',
             sol='<p>Viento y percusión, sin cuerda.</p><p class="sol-ok">Una banda de música.</p>'),
    ],
    test=[
        dict(q='El violín es de cuerda…', o=[
            ('frotada', True, 'Con arco.'),
            ('pulsada', False, 'Esa es la guitarra.'),
            ('percutida', False, 'Ese es el piano.'),
            ('soplada', False, 'No.')]),
        dict(q='¿Qué instrumento es de viento metal?', o=[
            ('la trompeta', True, 'Se sopla en una boquilla de metal.'),
            ('la flauta', False, 'Es viento madera.'),
            ('el tambor', False, 'Es percusión.'),
            ('la guitarra', False, 'Es cuerda.')]),
        dict(q='La voz de mujer más aguda es…', o=[
            ('soprano', True, 'La más aguda.'),
            ('contralto', False, 'Es grave.'),
            ('tenor', False, 'Es de hombre.'),
            ('bajo', False, 'Es de hombre.')]),
        dict(q='Una orquesta tiene…', o=[
            ('cuerda, viento y percusión', True, 'Las tres familias.'),
            ('solo voces', False, 'Eso es un coro.'),
            ('solo guitarras', False, 'No.'),
            ('solo tambores', False, 'No.')]),
    ],
    trucos=['¿Qué vibra? Cuerda, aire o superficie: así sabes la familia.', 'Mujer: soprano y contralto. Hombre: tenor y bajo.'],
    errores=['Pensar que la flauta dulce de plástico no es de madera: la familia depende de cómo se toca.', 'Gritar al cantar.', 'Confundir banda y orquesta.'],
    videos=[('Ieuxuvo3wF0', 'Los instrumentos de cuerda para niños (episodio 1)', 'Smile and Learn - Español')],
    mas=r'''<p>Ve con tu familia a un concierto gratuito de la banda de tu pueblo y apunta los instrumentos que reconozcas. ¿Te animas a fabricar uno con material reciclado?</p>''',
)
