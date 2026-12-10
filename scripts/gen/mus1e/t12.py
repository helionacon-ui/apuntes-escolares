from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Micrófono', ['convierte el sonido', 'en señal eléctrica'], C2), ('Interfaz', ['muestrea y', 'digitaliza'], AC), ('DAW', ['graba, edita,', 'mezcla'], C3),
                ('Masterización', ['ajuste final', 'del volumen'], C4), ('Archivo', ['WAV, FLAC,', 'MP3…'], C6)], label='Cadena de producción', bw=90)
    rows = [('Muestreo', 'muestras por segundo: 44 100 Hz (CD)', AC), ('Resolución', 'bits por muestra: 16 o 24', C2), ('MIDI', 'mensajes de notas, no sonido', C3),
            ('Pista', 'cada instrumento grabado por separado', C4), ('Efectos', 'ecualizador, reverberación, compresor', C5), ('Formatos', 'WAV (sin comprimir), FLAC (sin pérdida), MP3 (con pérdida)', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Audio digital')
    return [('Producción', f1, 'Con un ordenador y un programa de edición se puede grabar en casa o en el aula.'),
            ('Conceptos', f2, 'Un archivo MIDI dice qué notas tocar; un archivo de audio guarda el sonido.')]


T = dict(
    n=12, id='tecnologia', titulo='Música y tecnología: grabar y producir', bloque='Interpretación y creación', saberes=['B3'],
    objetivo='Explicar cómo se digitaliza el sonido, calcular el tamaño de archivos de audio, distinguir formatos y MIDI, y usar un programa de edición para grabar, cortar y mezclar pistas.',
    flash=[
        'Digitalizar: tomar muestras (Hz) y medirlas con bits.',
        'Calidad CD: 44 100 Hz, 16 bits, estéreo.',
        'MP3: comprimido con pérdida; FLAC: sin pérdida; WAV: sin comprimir.',
        'MIDI: instrucciones (nota, duración, intensidad), no sonido grabado.',
        'DAW: programa para grabar, editar y mezclar por pistas.',
    ],
    cero=[
        'Toda la música que escuchas en el móvil es digital.',
        'Se graba, se edita y se mezcla con el ordenador.',
        'Puedes producir una canción con herramientas gratuitas.',
    ],
    fondo=[
        ('Del sonido al número', r'''<p>El micrófono convierte la vibración en una señal eléctrica. La <b>interfaz de audio</b> la mide muchas veces por segundo (<b>frecuencia de muestreo</b>) y guarda cada medida con cierto número de <b>bits</b>. A más muestras y más bits, más fidelidad y archivos más grandes. Para grabar un sonido hace falta muestrear al menos al doble de su frecuencia: por eso el CD usa 44 100 Hz, por encima del doble de 20 000 Hz.</p>'''),
        ('Formatos y MIDI', r'''<p>El <b>WAV</b> guarda el audio sin comprimir. El <b>FLAC</b> lo comprime sin perder información. El <b>MP3</b> y otros formatos con pérdida eliminan lo que apenas oímos y ocupan unas diez veces menos. El <b>MIDI</b> no es sonido: son instrucciones (qué nota, cuándo, con qué fuerza) que un sintetizador o un programa convierte en sonido.</p>'''),
        ('Producir', r'''<p>En una <b>estación de trabajo de audio digital</b> (DAW) cada instrumento va en su <b>pista</b>. Se graba, se corta, se ajusta el volumen y la panorámica, y se añaden efectos: <b>ecualizador</b> (graves, medios, agudos), <b>reverberación</b> (espacio), <b>compresor</b> (iguala el volumen). Al final se mezcla y se masteriza.</p>
<div class="box trap"><b>Cuidado</b> Convertir un MP3 en WAV no recupera la calidad perdida.</div>'''),
    ],
    reel='mu1-t12-tecnologia', sim=('muestreo', 'Calculadora de audio digital', 'Elige frecuencia de muestreo, bits, canales y duración: calcula el tamaño en WAV y en MP3.'),
    ejemplos=[
        dict(t='Tamaño', enun='¿Cuánto ocupa 1 minuto en calidad CD sin comprimir?',
             sol='<p>44 100 × 16 × 2 = 1 411 200 bits/s. × 60 s = 84,7 Mb ≈ 10,6 MB.</p><p class="sol-ok">Unos 10,6 MB por minuto.</p>'),
        dict(t='MP3', enun='Una canción de 4 minutos en MP3 a 128 kb/s, ¿cuánto ocupa?',
             sol='<p>128 000 × 240 / 8 = 3,84 MB.</p><p class="sol-ok">Unos 3,8 MB.</p>'),
        dict(t='MIDI o audio', enun='Grabas tu voz y además escribes una melodía en un teclado conectado al ordenador. ¿Qué es cada cosa?',
             sol='<p>La voz es audio (sonido grabado); la melodía del teclado puede guardarse como MIDI (notas que se pueden cambiar de instrumento).</p><p class="sol-ok">Audio y MIDI.</p>'),
    ],
    test=[
        dict(q='La calidad CD usa una frecuencia de muestreo de…', o=[
            ('44 100 Hz', True, 'Y 16 bits.'),
            ('440 Hz', False, 'Es el La.'),
            ('8000 Hz', False, 'Calidad de teléfono.'),
            ('1 000 000 Hz', False, 'No.')]),
        dict(q='El MP3 es un formato…', o=[
            ('comprimido con pérdida', True, 'Elimina información.'),
            ('sin comprimir', False, 'Eso WAV.'),
            ('sin pérdida', False, 'Eso FLAC.'),
            ('de partituras', False, 'No.')]),
        dict(q='Un archivo MIDI contiene…', o=[
            ('instrucciones de notas', True, 'No sonido.'),
            ('sonido grabado', False, 'Eso audio.'),
            ('vídeo', False, 'No.'),
            ('letras', False, 'No.')]),
        dict(q='La reverberación sirve para…', o=[
            ('simular un espacio', True, 'Sala, iglesia, estadio.'),
            ('cambiar la nota', False, 'No.'),
            ('acelerar', False, 'No.'),
            ('borrar ruidos', False, 'No principalmente.')]),
    ],
    trucos=['Hz × bits × canales = bits por segundo.', 'Divide entre 8 para bytes.', 'MIDI = partitura digital.'],
    errores=['Confundir kb con kB.', 'Pensar que MIDI suena igual en todos los equipos.', 'Subir todos los volúmenes al máximo.'],
    videos=[('DMbgXgBcYDE', 'Cómo se graba una canción paso a paso: grabación y mezcla', 'arsestudios')],
    mas=r'''<p>Graba con un editor de audio libre una base de cuatro compases y añade tu voz en otra pista.</p>''',
)
