from svgs import *
from ._fig import tabla
import math


def figs():
    P = Plot(420, 200, (0, 4), (-1.3, 1.3), 30)
    P.axes([1, 2, 3, 4], [-1, 1])
    P.curve(lambda x: math.sin(2 * math.pi * x), 0, 4, AC)
    P.curve(lambda x: 0.5 * math.sin(2 * math.pi * 2 * x), 0, 4, C4)
    P.label(3.3, 1.15, 'grave y fuerte', AC)
    P.label(3.3, -0.85, 'agudo y suave', C4)
    f1 = P.render('Dos sonidos')
    rows = [('Tono', 'frecuencia (Hz): agudo o grave', AC), ('Intensidad', 'amplitud, en decibelios (dB): fuerte o débil', C2), ('Timbre', 'forma de la onda: distingue una guitarra de una flauta', C3),
            ('Velocidad', 'unos 340 m/s en el aire; más en agua y sólidos', C5), ('Eco', 'el sonido rebota y vuelve', C6), ('Ruido', 'más de 85 dB de forma continuada daña el oído', C4)]
    f2 = tabla(rows, x2=110, size=12.5, label='Cualidades del sonido')
    return [('Onda sonora', f1, 'Más ondas por segundo = más agudo; más amplitud = más fuerte.'),
            ('Cómo lo describimos', f2, 'Nuestro oído percibe aproximadamente de 20 Hz a 20 000 Hz.')]


T = dict(
    n=10, id='sonido', titulo='El sonido', bloque='La energía', saberes=['C3', 'A1'],
    objetivo='Explicar qué es el sonido y cómo se propaga, describir sus cualidades (tono, intensidad y timbre), calcular distancias con el eco y valorar la contaminación acústica y el cuidado del oído.',
    flash=[
        'El sonido es una onda mecánica: necesita un medio (aire, agua, sólido).',
        'Velocidad en el aire ≈ 340 m/s; en el agua ≈ 1 500 m/s.',
        'Tono → frecuencia (Hz); intensidad → amplitud (dB); timbre → forma de la onda.',
        r'Eco: \(d=\frac{v\cdot t}2\) (ida y vuelta).',
        'Más de 85 dB de forma prolongada daña el oído.',
    ],
    cero=[
        'Si tocas una guitarra, las cuerdas vibran y empujan el aire.',
        'En el espacio no hay sonido: no hay aire.',
        'Primero ves el rayo y después oyes el trueno.',
    ],
    fondo=[
        ('Qué es el sonido', r'''<p>El sonido se produce cuando un cuerpo <b>vibra</b> y transmite esa vibración a las partículas del medio, que a su vez empujan a las de al lado: es una <b>onda mecánica</b>. Por eso no se propaga en el vacío. Viaja más rápido en los sólidos que en los líquidos, y en estos más que en los gases: unos 340 m/s en el aire y unos 1 500 m/s en el agua. La luz es muchísimo más rápida: en una tormenta vemos el rayo antes de oír el trueno; cada 3 segundos de retraso son aproximadamente 1 km.</p>'''),
        ('Cualidades', r'''<p>El <b>tono</b> depende de la <b>frecuencia</b> (vibraciones por segundo, en hercios): agudo si es alta, grave si es baja. La <b>intensidad</b> depende de la <b>amplitud</b> y se mide en <b>decibelios</b>: susurro 30 dB, conversación 60 dB, tráfico intenso 85 dB, concierto 110 dB. El <b>timbre</b> permite distinguir dos instrumentos que tocan la misma nota. Los murciélagos y los delfines usan <b>ultrasonidos</b> (más de 20 000 Hz), como las ecografías.</p>'''),
        ('Eco y contaminación acústica', r'''<p>El sonido se <b>refleja</b> en superficies duras: si el obstáculo está lejos oímos un <b>eco</b>; si está cerca, una <b>reverberación</b>. Los barcos usan el <b>sonar</b> para medir la profundidad. La <b>contaminación acústica</b> (tráfico, obras, música muy alta) causa estrés, problemas de sueño y pérdida de audición. Con auriculares, la regla 60-60 ayuda: no más del 60 % del volumen durante más de 60 minutos seguidos.</p>
<div class="box trap"><b>Cuidado</b> En el eco el sonido va y vuelve: la distancia al obstáculo es la mitad del recorrido total.</div>'''),
    ],
    reel='fq2-t10-sonido', sim=('eco', 'Eco y tormentas', 'Calcula la distancia a una pared con el eco o a una tormenta con el retraso del trueno, en el aire o en el agua.'),
    ejemplos=[
        dict(t='Eco', enun='Gritas frente a una pared rocosa en Sierra Espuña y oyes el eco 1,2 s después. ¿A qué distancia está la pared?',
             sol=r'<p>\(d=\frac{340\cdot1,2}{2}\).</p><p class="sol-ok">204 m.</p>'),
        dict(t='Tormenta', enun='Ves un rayo y oyes el trueno 6 s después. ¿A qué distancia está la tormenta?',
             sol=r'<p>La luz llega casi al instante: \(d=340\cdot6\).</p><p class="sol-ok">2 040 m, unos 2 km.</p>'),
        dict(t='Sonar', enun='Un barco emite un pulso de ultrasonidos que vuelve del fondo en 0,08 s. ¿Qué profundidad hay? (v = 1 500 m/s)',
             sol=r'<p>\(d=\frac{1\,500\cdot0,08}2\).</p><p class="sol-ok">60 m.</p>'),
    ],
    test=[
        dict(q='El sonido no se propaga en…', o=[
            ('el vacío', True, 'Necesita un medio.'),
            ('el agua', False, 'Sí se propaga.'),
            ('el acero', False, 'Sí, y muy rápido.'),
            ('el aire', False, 'Sí.')]),
        dict(q='El tono de un sonido depende de…', o=[
            ('la frecuencia', True, 'Agudo o grave.'),
            ('la amplitud', False, 'Eso es la intensidad.'),
            ('el timbre', False, 'Es otra cualidad.'),
            ('la velocidad', False, 'No.')]),
        dict(q='La intensidad se mide en…', o=[
            ('decibelios', True, 'dB.'),
            ('hercios', False, 'Eso es frecuencia.'),
            ('metros', False, 'No.'),
            ('vatios por hora', False, 'No.')]),
        dict(q='Si el eco tarda 2 s en volver, la pared está a…', o=[
            ('340 m', True, '340 · 2 / 2.'),
            ('680 m', False, 'Es el recorrido de ida y vuelta.'),
            ('170 m', False, 'No.'),
            ('2 m', False, 'No.')]),
    ],
    trucos=['Tono-frecuencia, intensidad-amplitud, timbre-forma.', 'Eco: divide entre 2.', 'Trueno: segundos ÷ 3 ≈ kilómetros.'],
    errores=['Olvidar dividir entre 2 en el eco.', 'Confundir tono con intensidad.', 'Pensar que el sonido viaja más rápido en el aire que en los sólidos.'],
    videos=[('vviXL9u_2V4', 'Cualidades del sonido explicadas paso a paso', 'Canal domisol - Música Fácil y Divertida')],
    mas=r'''<p>Con un sonómetro del laboratorio o una aplicación de móvil que no pida crear cuenta, mide los decibelios en tu clase, el patio y tu calle. Haz un mapa de ruido de tu entorno.</p>''',
)
