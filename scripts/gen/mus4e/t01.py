from svgs import *
from ._fig import rejilla, tabla


def figs():
    f1 = rejilla(['Duración (en negras)', 'Silencio'], [('Redonda', ['4', 'silencio de redonda']), ('Blanca', ['2', 'silencio de blanca']), ('Negra', ['1', 'silencio de negra']),
                                                      ('Corchea', ['1/2', 'silencio de corchea']), ('Semicorchea', ['1/4', 'silencio de semicorchea'])],
                 w0=100, cw=160, rh=26, size=12.5, label='Figuras y duraciones')
    rows = [('Largo, adagio', 'muy lento: menos de 70 ppm', C2), ('Andante', 'al paso: unos 76-108 ppm', AC), ('Allegro', 'rápido: unos 120-156 ppm', C3), ('Presto', 'muy rápido: más de 168 ppm', C4),
            ('Accelerando / ritardando', 'acelerar / frenar poco a poco', C5), ('Compás', '2/4, 3/4, 4/4 simples · 6/8 compuesto', C6)]
    f2 = tabla(rows, x2=185, size=12, label='Tempo y compás')
    return [('Figuras', f1, 'El puntillo añade la mitad de la duración: negra con puntillo = 1,5 negras.'),
            ('Tempo', f2, 'Los términos italianos son orientativos; el metrónomo da el valor exacto.')]


T = dict(
    n=1, id='ritmo', titulo='Ritmo, compás y tempo', bloque='Lenguaje musical', saberes=['B1', 'A1'],
    objetivo='Distinguir pulso, ritmo, compás y tempo, leer las figuras y sus silencios, reconocer compases simples y compuestos y relacionar el tempo con el carácter de una música.',
    flash=[
        'Pulso: latido regular de la música. Ritmo: combinación de duraciones.',
        'Compás: agrupación de pulsos con acentos (2/4, 3/4, 4/4, 6/8).',
        'Tempo: velocidad del pulso, en pulsos por minuto (ppm o BPM).',
        'Redonda 4, blanca 2, negra 1, corchea ½, semicorchea ¼.',
        'Compás simple: el pulso se divide en 2; compuesto: en 3 (6/8).',
    ],
    cero=[
        'Cuando das palmas siguiendo una canción, marcas el pulso.',
        'Las notas largas y cortas forman el ritmo.',
        'El tempo dice si la música va despacio o deprisa.',
    ],
    fondo=[
        ('Pulso y ritmo', r'''<p>El <b>pulso</b> es la unidad regular de tiempo, como el tic-tac de un reloj. El <b>ritmo</b> es la manera en que se combinan sonidos y silencios de distinta duración sobre ese pulso. Las <b>figuras</b> indican la duración: redonda, blanca, negra, corchea y semicorchea; cada una dura la mitad que la anterior. Cada figura tiene su <b>silencio</b>.</p>'''),
        ('El compás', r'''<p>Los pulsos se agrupan en <b>compases</b> con un primer tiempo fuerte. En 2/4 hay dos negras (marchas, pasodobles); en 3/4, tres (valses, muchas parrandas); en 4/4, cuatro (la mayoría del pop y el rock). En el <b>compás compuesto</b> 6/8, el pulso es una negra con puntillo que se divide en tres corcheas, como en muchas jotas.</p>'''),
        ('El tempo', r'''<p>Se mide en <b>pulsos por minuto</b>. Los términos italianos (adagio, andante, allegro, presto) dan una idea; el <b>metrónomo</b> la precisa. El tempo cambia el carácter: la misma melodía lenta suena melancólica y rápida suena alegre. También hay cambios graduales: <i>accelerando</i> y <i>ritardando</i>.</p>
<div class="box trap"><b>Cuidado</b> En 6/8 se cuentan dos pulsos por compás, no seis.</div>'''),
    ],
    reel='mu4-t1-ritmo', sim=('ritmo', 'Compás y metrónomo', 'Elige un compás y un tempo: verás los tiempos fuertes y débiles, cuánto dura cada figura y podrás escuchar el metrónomo.'),
    ejemplos=[
        dict(t='Duraciones', enun='¿Cuántas corcheas caben en una blanca con puntillo?',
             sol='<p>Blanca con puntillo = 3 negras = 6 corcheas.</p><p class="sol-ok">6 corcheas.</p>'),
        dict(t='Compás', enun='¿Qué figuras completan un compás de 3/4 si ya hay una blanca?',
             sol='<p>Falta una negra (o dos corcheas, o un silencio de negra).</p><p class="sol-ok">Un tiempo.</p>'),
        dict(t='Tempo', enun='A 120 ppm, ¿cuánto dura una negra? ¿Y un compás de 4/4?',
             sol='<p>60 / 120 = 0,5 s por negra; 4 × 0,5 = 2 s por compás.</p><p class="sol-ok">0,5 s y 2 s.</p>'),
    ],
    test=[
        dict(q='La figura que vale la mitad que una negra es…', o=[
            ('la corchea', True, '½ tiempo.'),
            ('la blanca', False, 'Vale el doble.'),
            ('la redonda', False, 'Vale 4.'),
            ('la semicorchea', False, 'Vale ¼.')]),
        dict(q='El compás de un vals es…', o=[
            ('3/4', True, 'Fuerte-débil-débil.'),
            ('2/4', False, 'Marcha.'),
            ('4/4', False, 'Pop, rock.'),
            ('6/8', False, 'Compuesto.')]),
        dict(q='«Allegro» indica un tempo…', o=[
            ('rápido', True, 'Alegre.'),
            ('muy lento', False, 'Largo.'),
            ('al paso', False, 'Andante.'),
            ('que frena', False, 'Ritardando.')]),
        dict(q='En un compás compuesto, el pulso se divide en…', o=[
            ('tres partes', True, 'Negra con puntillo = 3 corcheas.'),
            ('dos partes', False, 'Eso en el simple.'),
            ('cuatro partes', False, 'No.'),
            ('no se divide', False, 'No.')]),
    ],
    trucos=['Cada figura, la mitad de la anterior.', 'Puntillo = + la mitad.', 'Ppm: 60 / tempo = segundos por pulso.'],
    errores=['Contar seis pulsos en 6/8.', 'Confundir ritmo con tempo.', 'Olvidar los silencios al completar compases.'],
    videos=[('I0xyjGQ9sQY', 'El compás musical: 4/4, 3/4, 6/8...', 'Guitarrista Paso a Paso')],
    mas=r'''<p>Escucha una parranda murciana y una canción pop actual: marca el pulso con palmas y averigua cuál está en compás ternario.</p>''',
)
