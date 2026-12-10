from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Unidad', 'Equivale a'], [('bit', ['0 o 1', 'unidad mínima']), ('byte', ['8 bits', 'un carácter']), ('KB', ['1000 bytes', 'texto corto']), ('MB', ['1000 KB', 'foto, canción']),
                                            ('GB', ['1000 MB', 'película']), ('TB', ['1000 GB', 'disco duro'])], w0=60, cw=150, rh=26, size=12.5, label='Unidades de información')
    rows = [('Router', 'une tu red con internet y reparte direcciones', AC), ('Dirección IP', 'número que identifica cada dispositivo', C2), ('DNS', 'traduce nombres (web) a direcciones IP', C3),
            ('Wifi / cable', 'medios de conexión inalámbrica o con fibra', C4), ('Nube', 'servidores remotos que guardan datos y programas', C5)]
    f2 = tabla(rows, x2=110, size=12, label='Redes e internet')
    return [('Información digital', f1, 'Todo se guarda como ceros y unos. En informática también se usan múltiplos de 1024 (KiB, MiB).'),
            ('Internet', f2, 'Internet es una red de redes que se comunican con los mismos protocolos.')]


T = dict(
    n=10, id='redes', titulo='Dispositivos, datos y redes', bloque='Digitalización del entorno personal', saberes=['E1'],
    objetivo='Explicar cómo se representa la información en binario, usar las unidades de almacenamiento y velocidad, describir los componentes de un ordenador y el funcionamiento básico de una red e internet.',
    flash=[
        'Hardware: componentes físicos. Software: programas.',
        'Binario: todo se codifica con 0 y 1. 1 byte = 8 bits.',
        'Archivos en bytes (MB); conexiones en bits por segundo (Mb/s).',
        'Red: dispositivos conectados; router, IP, DNS.',
        'Internet: red de redes con protocolos comunes (TCP/IP).',
    ],
    cero=[
        'El móvil, el ordenador y la consola son ordenadores.',
        'Por dentro, todo son ceros y unos.',
        'Al conectarnos, nuestros datos viajan por cables y antenas de todo el mundo.',
    ],
    fondo=[
        ('El ordenador por dentro', r'''<p>El <b>procesador</b> (CPU) ejecuta las instrucciones; la <b>memoria RAM</b> guarda lo que se usa en ese momento y se borra al apagar; el <b>almacenamiento</b> (SSD, disco duro) conserva los datos. Los <b>periféricos</b> son de entrada (teclado, micrófono), de salida (pantalla, altavoz) o de ambas (pantalla táctil). El <b>sistema operativo</b> gestiona todo.</p>'''),
        ('Binario', r'''<p>Cada <b>bit</b> es un 0 o un 1. Con 8 bits (un <b>byte</b>) se representan 256 valores: del 0 al 255. Para pasar de binario a decimal se suman las potencias de 2 donde hay un 1: 01001101 = 64 + 8 + 4 + 1 = 77. Las letras, colores y sonidos también se codifican con números.</p>'''),
        ('Redes e internet', r'''<p>En casa, el <b>router</b> conecta tus dispositivos entre sí (red local) y con internet, y da a cada uno una <b>dirección IP</b>. Cuando escribes el nombre de una web, un servidor <b>DNS</b> lo traduce a la IP del servidor. Los datos viajan en <b>paquetes</b>. La velocidad de la conexión se mide en <b>megabits por segundo</b>: con 100 Mb/s, un archivo de 100 MB tarda unos 8 segundos.</p>
<div class="box trap"><b>Cuidado</b> Mb (megabit) no es MB (megabyte): un MB son 8 Mb.</div>'''),
    ],
    reel='te3-t10-redes', sim=('binario', 'Bits, bytes y velocidad', 'Mueve el número para verlo en binario y calcula cuánto tarda en descargarse un archivo según la velocidad de tu conexión.'),
    ejemplos=[
        dict(t='Binario', enun='Pasa 00101010 a decimal.',
             sol='<p>32 + 8 + 2 = 42.</p><p class="sol-ok">42.</p>'),
        dict(t='Decimal', enun='Pasa 13 a binario.',
             sol='<p>13 = 8 + 4 + 1 → 1101 (en un byte: 00001101).</p><p class="sol-ok">1101.</p>'),
        dict(t='Descarga', enun='Una película de 4 GB con una conexión de 200 Mb/s. ¿Cuánto tarda?',
             sol='<p>4 GB = 4000 MB = 32 000 Mb. 32 000 / 200 = 160 s ≈ 2,7 min.</p><p class="sol-ok">Unos 2,7 minutos.</p>'),
    ],
    test=[
        dict(q='Un byte tiene…', o=[
            ('8 bits', True, 'Siempre.'),
            ('10 bits', False, 'No.'),
            ('2 bits', False, 'No.'),
            ('1024 bits', False, 'No.')]),
        dict(q='La memoria que se borra al apagar el ordenador es…', o=[
            ('la RAM', True, 'Memoria volátil.'),
            ('el SSD', False, 'Conserva los datos.'),
            ('el disco duro', False, 'Conserva.'),
            ('el pendrive', False, 'Conserva.')]),
        dict(q='El DNS sirve para…', o=[
            ('traducir nombres de web a direcciones IP', True, 'Como una agenda.'),
            ('cargar el móvil', False, 'No.'),
            ('cifrar el wifi', False, 'No.'),
            ('imprimir', False, 'No.')]),
        dict(q='11111111 en decimal es…', o=[
            ('255', True, 'El máximo de un byte.'),
            ('256', False, 'Hay 256 valores, del 0 al 255.'),
            ('8', False, 'Número de bits.'),
            ('128', False, 'Solo el primer bit.')]),
    ],
    trucos=['Potencias de 2: 128, 64, 32, 16, 8, 4, 2, 1.', 'MB × 8 = Mb.', 'RAM se borra; almacenamiento no.'],
    errores=['Confundir MB con Mb.', 'Pensar que la nube no es un ordenador de alguien.', 'Contar mal la posición de los bits.'],
    videos=[('UVRfI16jf8k', 'Cómo funciona Internet en casa: router, switch y wifi', 'Pedro Lino Cáceres')],
    mas=r'''<p>Averigua (sin instalar nada) qué velocidad tiene la conexión del instituto según la ficha del operador y calcula cuánto tardaría en descargarse un vídeo de clase.</p>''',
)
