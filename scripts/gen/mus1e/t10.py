from svgs import *
from ._fig import tabla


def figs():
    rows = [('Romanticismo', 's. XIX: emoción, libertad, virtuosismo', AC), ('Formas', 'lied, piezas para piano, poema sinfónico, gran ópera', C2), ('Nombres', 'Schubert, Chopin, Liszt, Verdi, Wagner', C3),
            ('Nacionalismos', 'música inspirada en el folclore propio', C4), ('España', 'Albéniz, Granados; zarzuela', C5), ('Siglo XX', 'impresionismo, vanguardias, cine', C6)]
    f1 = tabla(rows, x2=135, size=12.5, label='Del Romanticismo al siglo XX')
    rows2 = [('Edad Media', 's. V-XV', MU), ('Renacimiento', 's. XV-XVI', AC), ('Barroco', '1600-1750', C2), ('Clasicismo', '1750-1820', C3), ('Romanticismo', '1820-1900', C4), ('Siglo XX', '1900-2000', C5)]
    f2 = tabla(rows2, x2=135, size=13, label='Línea del tiempo de la música')
    return [('Siglo XIX y XX', f1, 'El Romanticismo pone los sentimientos del artista en el centro.'),
            ('Las épocas', f2, 'Las fechas son aproximadas: los estilos se solapan.')]


T = dict(
    n=10, id='romanticismo', titulo='Romanticismo, nacionalismos y siglo XX', bloque='Historia de la música', saberes=['A2', 'A4'],
    objetivo='Reconocer los rasgos de la música romántica, los nacionalismos (con atención a España) y las principales corrientes del siglo XX, y situar en una línea del tiempo todas las épocas estudiadas.',
    flash=[
        'Romanticismo (s. XIX): expresión de sentimientos, libertad formal.',
        'Lied (canción con piano), piano romántico, poema sinfónico.',
        'Ópera: Verdi (Italia) y Wagner (Alemania).',
        'Nacionalismos: Albéniz, Granados, Falla (España).',
        'Siglo XX: impresionismo, vanguardias, música de cine.',
    ],
    cero=[
        'En el siglo XIX la música quiere emocionar al máximo.',
        'Los compositores se inspiran en la naturaleza, la historia y el folclore.',
        'En el siglo XX todo se experimenta.',
    ],
    fondo=[
        ('El Romanticismo', r'''<p>La música romántica expresa <b>sentimientos intensos</b>: amor, nostalgia, lo misterioso, la naturaleza. Las formas son más libres, crece la orquesta y aparece el <b>virtuoso</b> (Paganini en el violín, Liszt en el piano). Géneros: el <b>lied</b> (canción para voz y piano, Schubert), las piezas breves para piano (nocturnos de <b>Chopin</b>), la <b>música programática</b> y el <b>poema sinfónico</b>, que cuentan una historia, y la <b>gran ópera</b> de <b>Verdi</b> y <b>Wagner</b>. En Murcia se inauguró en 1862 el Teatro Romea, donde se representaban óperas y zarzuelas.</p>'''),
        ('Nacionalismos', r'''<p>A finales del XIX muchos países buscan su propia voz en el <b>folclore</b>: Rusia (Grupo de los Cinco), Bohemia (Dvořák), Noruega (Grieg). En España, <b>Isaac Albéniz</b> (<i>Iberia</i>), <b>Enrique Granados</b> (<i>Goyescas</i>) y, ya en el siglo XX, <b>Manuel de Falla</b> (<i>El amor brujo</i>). La <b>zarzuela</b> vive su gran época.</p>'''),
        ('El siglo XX', r'''<p>El <b>impresionismo</b> de Debussy y Ravel busca colores sonoros. Después llegan las <b>vanguardias</b>: atonalidad, nuevos ritmos (Stravinski), música electrónica y aleatoria. A la vez nacen la música de <b>cine</b>, el jazz y la música popular urbana. Las obras con derechos de autor vigentes se escuchan legalmente en emisoras, bibliotecas y plataformas autorizadas.</p>
<div class="box trap"><b>Cuidado</b> Beethoven se sitúa entre el Clasicismo y el Romanticismo: sus últimas obras ya son románticas.</div>'''),
    ],
    reel='mu1-t10-romanticismo', sim=('epocas', '¿De qué época es?', 'Lee la descripción de una obra o un compositor y sitúalo en su época.'),
    ejemplos=[
        dict(t='Lied', enun='¿Qué es un lied y quién es su gran compositor?',
             sol='<p>Canción culta alemana.</p><p class="sol-ok">Una canción para voz y piano sobre un poema; Franz Schubert compuso más de 600.</p>'),
        dict(t='Nacionalismo', enun='¿Por qué Albéniz es un compositor nacionalista?',
             sol='<p>Fuentes de inspiración.</p><p class="sol-ok">Porque se inspira en ritmos y melodías de la música popular española, como en la suite <i>Iberia</i>.</p>'),
        dict(t='Ordenar', enun='Ordena: Romanticismo, Renacimiento, Clasicismo, Edad Media, Barroco.',
             sol='<p>Usa la línea del tiempo.</p><p class="sol-ok">Edad Media, Renacimiento, Barroco, Clasicismo, Romanticismo.</p>'),
    ],
    test=[
        dict(q='Chopin es conocido sobre todo por su música para…', o=[
            ('piano', True, 'Nocturnos, valses, polonesas.'),
            ('órgano', False, 'No.'),
            ('coro a capela', False, 'No.'),
            ('guitarra eléctrica', False, 'No.')]),
        dict(q='El poema sinfónico…', o=[
            ('cuenta una historia con la orquesta', True, 'Música programática.'),
            ('es una canción con piano', False, 'Eso es el lied.'),
            ('es religioso', False, 'No.'),
            ('es barroco', False, 'Es romántico.')]),
        dict(q='Compositor nacionalista español:', o=[
            ('Isaac Albéniz', True, 'Iberia.'),
            ('Antonio Vivaldi', False, 'Barroco italiano.'),
            ('Joseph Haydn', False, 'Clasicismo austriaco.'),
            ('Richard Wagner', False, 'Romántico alemán.')]),
        dict(q='El impresionismo musical se asocia a…', o=[
            ('Debussy', True, 'Colores sonoros.'),
            ('Bach', False, 'Barroco.'),
            ('Palestrina', False, 'Renacimiento.'),
            ('Alfonso X', False, 'Edad Media.')]),
    ],
    trucos=['Romántico = sentimiento.', 'Nacionalismo = folclore propio.', 'Orden: Medieval, Renacimiento, Barroco, Clasicismo, Romanticismo, s. XX.'],
    errores=['Confundir el lied con la ópera.', 'Pensar que Falla es del siglo XVIII.', 'Creer que «romántico» solo significa amoroso.'],
    videos=[('SVe0FbqWs0Q', 'El Romanticismo en la música y la danza', 'Matías Mayordomo Marín')],
    mas=r'''<p>Elige un compositor de cada época y prepara una ficha con una obra suya que hayas escuchado y tres palabras que la describan.</p>''',
)
