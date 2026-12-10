import math
from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i, (a, nom, c) in enumerate(((50, 'agudo', AC), (90, 'recto', C2), (130, 'obtuso', C4), (180, 'llano', C5))):
        cx, cy = 50 + i * 115, 90
        x2, y2 = cx + 46 * math.cos(math.radians(a)), cy - 46 * math.sin(math.radians(a))
        b += line(cx, cy, cx + 46, cy, FG, 2.5) + line(cx, cy, x2, y2, FG, 2.5)
        if a == 90:
            b += f'<rect x="{cx}" y="{cy - 14}" width="14" height="14" fill="none" stroke="{c}" stroke-width="2"/>'
        else:
            r = 18
            b += f'<path d="M{cx + r},{cy} A{r},{r} 0 0 0 {cx + r * math.cos(math.radians(a)):.1f},{cy - r * math.sin(math.radians(a)):.1f}" fill="none" stroke="{c}" stroke-width="2.5"/>'
        b += txt(cx + 5, cy + 30, nom, c, 17, 'middle', True) + txt(cx + 5, cy + 50, f'{a}°' if a != 50 and a != 130 else ('menos de 90°' if a == 50 else 'más de 90°'), MU, 14)
    f1 = svg(470, 160, b, 'Tipos de ángulos')
    rows = [('1 hora', '60 minutos', AC), ('1 minuto', '60 segundos', C2), ('1 día', '24 horas', C3), ('1 siglo', '100 años', C4), ('1 grado', '60 minutos (60′)', C5), ('Vuelta', '360°', C6)]
    f2 = tabla(rows, x2=110, size=14, label='Tiempo y ángulos')
    return [('Cuatro ángulos', f1, 'Un ángulo recto es una esquina de folio: 90°. El llano es una línea recta: 180°.'),
            ('Contar de 60 en 60', f2, 'El tiempo y los ángulos usan el sistema sexagesimal: 60 de una unidad forman la siguiente.')]


T = dict(
    n=8, id='tiempo-angulos', titulo='El tiempo y los ángulos', bloque='Medida', saberes=['B2'],
    objetivo='Medir y calcular con el tiempo (horas, minutos y segundos), leer horarios, medir ángulos con el transportador y clasificarlos.',
    flash=[
        '1 h = 60 min · 1 min = 60 s · 1 h = 3 600 s.',
        'Para sumar tiempos: si pasas de 60 minutos, sube 1 hora.',
        'Ángulo agudo < 90° · recto = 90° · obtuso > 90° · llano = 180°.',
        'Una vuelta completa = 360°.',
        'El transportador mide ángulos en grados.',
    ],
    cero=[
        'Un partido de fútbol dura 90 minutos: hora y media.',
        'Las agujas del reloj forman ángulos: a las 3 en punto forman un ángulo recto.',
        'El año tiene 365 días, y 366 si es bisiesto.',
    ],
    fondo=[
        ('Unidades de tiempo', r'''<p>El tiempo se cuenta de 60 en 60: <b>1 hora = 60 minutos</b> y <b>1 minuto = 60 segundos</b>. Por eso se llama sistema <b>sexagesimal</b>.</p>
<p>Para pasar 2 h 15 min a minutos: 2 × 60 + 15 = <b>135 min</b>. Para pasar 200 min a horas: 200 : 60 = 3, resto 20 → <b>3 h 20 min</b>.</p>'''),
        ('Calcular con horarios', r'''<p>El tren sale de Cartagena a las 9:45 y tarda 55 minutos en llegar a Murcia. ¿A qué hora llega?</p>
<ol><li>9:45 + 15 min = 10:00.</li><li>Quedan 55 − 15 = 40 min.</li><li>10:00 + 40 min = <b>10:40</b>.</li></ol>
<div class="box trap"><b>Cuidado</b> 9:45 + 55 no es 9:100: los minutos llegan solo hasta 59.</div>'''),
        ('Los ángulos', r'''<p>Un <b>ángulo</b> es la abertura entre dos semirrectas que salen del mismo punto, el <b>vértice</b>. Se mide en <b>grados</b> (°).</p>
<ul><li><b>Agudo</b>: menos de 90°.</li><li><b>Recto</b>: exactamente 90°.</li><li><b>Obtuso</b>: entre 90° y 180°.</li><li><b>Llano</b>: 180°.</li></ul>
<p>Para medir con el <b>transportador</b>, pon su centro en el vértice y el 0 sobre un lado. Lee el número por donde pasa el otro lado.</p>'''),
        ('Ángulos en la vida diaria', r'''<p>Los tres ángulos de un triángulo suman siempre <b>180°</b>. Los de un cuadrilátero suman 360°. Las agujas del reloj avanzan 30° cada hora (360 : 12).</p>'''),
    ],
    reel='m5p-t8-tiempo', sim=('angulos', 'Abre el ángulo', 'Mueve el deslizador para abrir el ángulo. Verás su medida, su tipo y a qué hora del reloj se parece.'),
    ejemplos=[
        dict(t='Pasar a minutos', enun='¿Cuántos minutos son 3 h 25 min?',
             sol='<p>3 × 60 = 180; 180 + 25.</p><p class="sol-ok">205 minutos.</p>'),
        dict(t='Horario', enun='Una película empieza a las 17:50 y dura 1 h 35 min. ¿A qué hora termina?',
             sol='<p>17:50 + 1 h = 18:50. 18:50 + 10 min = 19:00. Faltan 25 min.</p><p class="sol-ok">19:25.</p>'),
        dict(t='Ángulos', enun='Un triángulo tiene dos ángulos de 70° y 50°. ¿Cuánto mide el tercero?',
             sol='<p>180 − 70 − 50.</p><p class="sol-ok">60°.</p>'),
    ],
    test=[
        dict(q='¿Cuántos segundos tiene una hora?', o=[
            ('3 600', True, '60 × 60.'),
            ('60', False, 'Eso tiene un minuto.'),
            ('600', False, 'No.'),
            ('360', False, 'Esos son los grados de una vuelta.')]),
        dict(q='Un ángulo de 120° es…', o=[
            ('obtuso', True, 'Está entre 90° y 180°.'),
            ('agudo', False, 'Es mayor que 90°.'),
            ('recto', False, 'El recto mide 90°.'),
            ('llano', False, 'El llano mide 180°.')]),
        dict(q='Si son las 11:40, dentro de 35 minutos serán las…', o=[
            ('12:15', True, '11:40 + 20 = 12:00, + 15.'),
            ('11:75', False, 'Los minutos no pasan de 59.'),
            ('12:05', False, 'No.'),
            ('12:25', False, 'No.')]),
        dict(q='A las 3 en punto las agujas forman un ángulo…', o=[
            ('recto', True, '3 horas × 30° = 90°.'),
            ('llano', False, 'Eso es a las 6.'),
            ('agudo', False, 'No.'),
            ('obtuso', False, 'No.')]),
    ],
    trucos=['Para sumar horas, completa primero hasta la hora en punto.', 'Compara el ángulo con la esquina de un folio: ¿más abierto o más cerrado?'],
    errores=['Pensar que 1,5 h son 1 h 50 min (son 1 h 30 min).', 'Leer la escala equivocada del transportador.', 'Sumar minutos como si fueran decimales.'],
    videos=[('Khvtvlqm6vc', 'Los ángulos', 'Aprende con Tía Viviana')],
    mas=r'''<p>Mira el horario de los autobuses de tu ciudad y calcula cuánto dura un trayecto. En ESO aprenderás a sumar y restar ángulos con grados, minutos y segundos.</p>''',
)
