from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i in range(8):
        for j in range(8):
            on = (i - 3.5) ** 2 + (j - 3.5) ** 2 < 10
            b += f'<rect x="{20 + i * 18}" y="{30 + j * 18}" width="18" height="18" fill="{AC if on else "#fff"}" fill-opacity="{.8 if on else 1}" stroke="{MU}" stroke-width=".5"/>'
    b += txt(92, 20, 'Mapa de bits (píxeles)', FG, 12, 'middle', True)
    b += f'<circle cx="300" cy="102" r="64" fill="{AC}" fill-opacity=".8"/>' + txt(300, 20, 'Vectorial (formas)', FG, 12, 'middle', True)
    b += txt(92, 196, 'al ampliar: se ven los píxeles', MU, 11, 'middle') + txt(300, 196, 'al ampliar: sigue nítido', MU, 11, 'middle')
    f1 = svg(400, 206, b, 'Mapa de bits y vectorial')
    rows = [('JPG', 'fotos; comprime con pérdida', AC), ('PNG', 'sin pérdida, admite transparencia', C2), ('SVG', 'vectorial: logotipos, iconos', C3),
            ('Resolución', 'píxeles por pulgada (ppp): 300 para imprimir', C4), ('Tipografía', 'con remate (serif) o sin remate (sans)', C5), ('Diseño gráfico', 'comunicar con imagen y texto: cartel, logotipo', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Imagen digital y diseño')
    return [('Tipos de imagen', f1, 'Las fotos son mapas de bits; los logotipos suelen ser vectoriales.'),
            ('Formatos y diseño', f2, 'Elegir bien el formato evita imágenes pixeladas o pesadas.')]


T = dict(
    n=9, id='digital', titulo='Imagen digital y diseño gráfico', bloque='Imagen, fotografía y audiovisual', saberes=['D2'],
    objetivo='Diferenciar imagen de mapa de bits y vectorial, calcular resolución y tamaño de impresión, elegir formatos, y diseñar carteles y logotipos aplicando principios de diseño gráfico y tipografía.',
    flash=[
        'Mapa de bits: píxeles. Vectorial: formas matemáticas que se escalan sin perder calidad.',
        'Megapíxeles = ancho × alto / 1 000 000.',
        'Impresión de calidad: 300 ppp.',
        'JPG con pérdida; PNG sin pérdida y con transparencia; SVG vectorial.',
        'Diseño: jerarquía, contraste, alineación, tipografía legible.',
    ],
    cero=[
        'Las fotos del móvil están hechas de millones de cuadritos de color.',
        'Los logotipos se dibujan con formas para poder ampliarlos sin límite.',
        'Un buen cartel se entiende en tres segundos.',
    ],
    fondo=[
        ('Píxeles y vectores', r'''<p>Una imagen de <b>mapa de bits</b> es una cuadrícula de <b>píxeles</b>; si se amplía demasiado, aparecen los cuadros. Su calidad depende de la <b>resolución</b>: para imprimir con calidad se necesitan unos 300 píxeles por pulgada (ppp). Una imagen <b>vectorial</b> guarda formas (líneas, curvas, rellenos) y se puede ampliar sin perder nitidez: es ideal para logotipos e iconos.</p>'''),
        ('Formatos', r'''<p><b>JPG</b>: fotos, comprime mucho con pérdida. <b>PNG</b>: sin pérdida, admite fondos transparentes, bueno para capturas y gráficos. <b>SVG</b>: vectorial para la web. <b>GIF</b>: pocas tonalidades y animaciones sencillas. Guarda siempre una copia del archivo original de trabajo.</p>'''),
        ('Diseño gráfico', r'''<p>Diseñar es comunicar. Un cartel necesita <b>jerarquía</b> (lo más importante, más grande), <b>contraste</b>, <b>alineación</b> y espacio en blanco. La <b>tipografía</b> puede ser con remates (serif), más clásica, o sin remates (sans serif), más limpia en pantalla. Un <b>logotipo</b> debe ser simple, reconocible y funcionar en blanco y negro y en tamaño pequeño.</p>
<div class="box trap"><b>Cuidado</b> Aumentar la resolución de una foto pequeña en el ordenador no crea detalle nuevo: solo inventa píxeles.</div>'''),
    ],
    reel='pl4-t9-digital', sim=('resolucion', 'Resolución y tamaño de impresión', 'Introduce el tamaño en píxeles de una imagen y su uso: calcula los megapíxeles, el tamaño de impresión y cuánto ocupa.'),
    ejemplos=[
        dict(t='Imprimir', enun='Una foto de 3000 × 2000 píxeles, ¿a qué tamaño se imprime a 300 ppp?',
             sol='<p>3000 / 300 = 10 pulgadas = 25,4 cm; 2000 / 300 = 6,67 pulgadas ≈ 16,9 cm.</p><p class="sol-ok">25,4 × 16,9 cm.</p>'),
        dict(t='Formato', enun='Diseñas el logotipo del club de ajedrez del instituto. ¿En qué formato lo guardas?',
             sol='<p>Vectorial (SVG) como original, y PNG con fondo transparente para usarlo en documentos.</p><p class="sol-ok">SVG + PNG.</p>'),
        dict(t='Cartel', enun='¿Qué tres datos deben verse primero en el cartel de una fiesta del instituto?',
             sol='<p>Qué es (título), cuándo (fecha y hora) y dónde (lugar), con tamaño y contraste suficientes.</p><p class="sol-ok">Jerarquía.</p>'),
    ],
    test=[
        dict(q='Una imagen vectorial…', o=[
            ('se amplía sin perder calidad', True, 'Formas matemáticas.'),
            ('está formada por píxeles', False, 'Eso mapa de bits.'),
            ('solo sirve para fotos', False, 'No.'),
            ('siempre pesa más', False, 'No.')]),
        dict(q='Para imprimir con calidad se recomiendan…', o=[
            ('300 ppp', True, 'Píxeles por pulgada.'),
            ('72 ppp', False, 'Pantalla.'),
            ('10 ppp', False, 'No.'),
            ('3000 ppp', False, 'Excesivo.')]),
        dict(q='El formato que admite transparencia sin pérdida es…', o=[
            ('PNG', True, 'Gráficos y capturas.'),
            ('JPG', False, 'Sin transparencia, con pérdida.'),
            ('MP3', False, 'Audio.'),
            ('DOCX', False, 'Texto.')]),
        dict(q='Jerarquía en diseño significa…', o=[
            ('ordenar la información por importancia', True, 'Lo principal destaca.'),
            ('usar muchos colores', False, 'No.'),
            ('poner todo igual de grande', False, 'Al revés.'),
            ('usar solo mayúsculas', False, 'No.')]),
    ],
    trucos=['Logotipo: vectorial.', 'Foto para imprimir: 300 ppp.', 'Cartel: qué, cuándo, dónde.'],
    errores=['Ampliar fotos pequeñas para imprimir grandes.', 'Usar cinco tipografías en un cartel.', 'Guardar logotipos solo en JPG.'],
    videos=[('iWLAHQUvWnE', 'Diseño gráfico: concepto y fundamentos', 'PRO GLOBAL EDUCATION')],
    mas=r'''<p>Diseña con un programa vectorial libre el logotipo de una asociación imaginaria de tu barrio y pruébalo en tamaño grande y pequeño.</p>''',
)
