from svgs import *
from ._fig import tabla


def figs():
    b = ''
    import math
    secs = [('verduras y hortalizas', 37.5, C6), ('fruta', 12.5, C4), ('cereales integrales', 25, C2), ('proteínas', 25, C5)]
    a0 = -90
    cx, cy, r = 110, 110, 95
    for n, p, c in secs:
        a1 = a0 + 360 * p / 100
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        b += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if p > 50 else 0} 1 {x1:.1f},{y1:.1f} Z" fill="{c}" fill-opacity=".45" stroke="var(--bg,#fff)" stroke-width="2"/>'
        a0 = a1
    for i, (n, p, c) in enumerate(secs):
        b += f'<rect x="225" y="{40 + i * 32}" width="16" height="16" fill="{c}" opacity=".6"/>' + txt(248, 53 + i * 32, n, FG, 14, 'start')
    b += txt(225, 185, '+ agua para beber', AC, 14, 'start', True)
    f1 = svg(420, 215, b, 'Plato saludable')
    rows = [('Sentidos', 'vista, oído, olfato, gusto, tacto', AC), ('Sistema nervioso', 'cerebro, médula y nervios', C3), ('Locomotor', 'huesos, músculos y articulaciones', C4), ('Reproductor', 'permite tener descendencia', C5), ('Pubertad', 'cambios entre los 9 y los 16 años', C2)]
    f2 = tabla(rows, x2=150, size=14, label='Relación y reproducción')
    return [('El plato saludable', f1, 'La mitad del plato, verduras y fruta; un cuarto, cereales integrales; un cuarto, proteínas.'),
            ('Sentir, moverse y crecer', f2, 'Cada persona vive la pubertad a su ritmo: todos los cuerpos son diferentes y merecen respeto.')]


T = dict(
    n=4, id='relacion-salud', titulo='Relación, reproducción y salud', bloque='Cultura científica', saberes=['A3'],
    objetivo='Describir los sentidos, el sistema nervioso y el aparato locomotor, conocer el aparato reproductor y los cambios de la pubertad, y elegir hábitos saludables de alimentación, descanso y ejercicio.',
    flash=[
        'Órganos de los sentidos → nervios → cerebro → respuesta.',
        'Aparato locomotor: 206 huesos y más de 600 músculos.',
        'Pubertad: el cuerpo cambia para hacerse adulto.',
        'Plato saludable: mitad verduras y fruta.',
        'Dormir unas 9-11 horas a tu edad.',
    ],
    cero=[
        'Cuando tocas algo caliente, retiras la mano antes de pensarlo: es un acto reflejo.',
        'Los huesos sostienen; los músculos mueven.',
        'Un desayuno completo te da energía para la mañana.',
    ],
    fondo=[
        ('Los sentidos y el sistema nervioso', r'''<p>Los <b>órganos de los sentidos</b> (ojos, oídos, nariz, lengua y piel) recogen información. Los <b>nervios</b> la llevan al <b>cerebro</b>, que decide qué hacer y manda órdenes a los músculos.</p>
<p>La <b>médula espinal</b>, dentro de la columna, controla los <b>actos reflejos</b>, que son rapidísimos.</p>'''),
        ('El aparato locomotor y la reproducción', r'''<p>El <b>esqueleto</b> sostiene y protege (el cráneo protege el cerebro). Los <b>músculos</b> tiran de los huesos para movernos, y las <b>articulaciones</b> (rodilla, codo) permiten doblarlos.</p>
<p>El <b>aparato reproductor</b> permite tener hijos. En la <b>pubertad</b> crecen los caracteres sexuales, cambia la voz, sale vello y también cambian las emociones. Es normal tener dudas: pregunta a tu familia o a tu tutor.</p>'''),
        ('Hábitos saludables', r'''<ul><li>Come variado: usa el plato saludable y deja los dulces para días especiales.</li><li>Bebe agua; evita refrescos azucarados.</li><li>Muévete al menos una hora al día.</li><li>Duerme lo suficiente y limita las pantallas antes de dormir.</li><li>Lávate los dientes después de comer.</li></ul>
<div class="box trap"><b>Cuidado</b> El tabaco, el alcohol y otras drogas dañan el cuerpo, sobre todo mientras creces.</div>'''),
    ],
    reel='c6p-t4-salud', sim=('plato', 'Llena tu plato', 'Reparte el plato entre los grupos de alimentos y comprueba si se parece al plato saludable.'),
    ejemplos=[
        dict(t='Recorrido', enun='Ves una pelota que viene hacia ti y la paras. Ordena: cerebro, ojos, músculos, nervios.',
             sol='<p>Estímulo → nervio → cerebro → orden.</p><p class="sol-ok">Ojos → nervios → cerebro → nervios → músculos.</p>'),
        dict(t='Plato', enun='Un plato tiene solo macarrones y salchichas. ¿Qué le falta?',
             sol='<p>Compara con el plato saludable.</p><p class="sol-ok">Verduras y fruta (la mitad del plato) y agua.</p>'),
        dict(t='Locomotor', enun='¿Qué protegen las costillas?',
             sol='<p>Forman una caja en el tórax.</p><p class="sol-ok">El corazón y los pulmones.</p>'),
    ],
    test=[
        dict(q='¿Qué órgano recibe la información de los sentidos y decide?', o=[
            ('el cerebro', True, 'Es el centro de control.'),
            ('el corazón', False, 'Bombea sangre.'),
            ('el estómago', False, 'Digiere.'),
            ('los músculos', False, 'Ejecutan órdenes.')]),
        dict(q='Las articulaciones sirven para…', o=[
            ('unir huesos y permitir el movimiento', True, 'Como la rodilla.'),
            ('digerir', False, 'No.'),
            ('respirar', False, 'No.'),
            ('oír', False, 'No.')]),
        dict(q='En el plato saludable, la mitad debe ser…', o=[
            ('verduras, hortalizas y fruta', True, 'Es lo que más necesitas.'),
            ('dulces', False, 'Solo de vez en cuando.'),
            ('carne', False, 'Un cuarto, como mucho, para proteínas.'),
            ('pan blanco', False, 'Mejor cereales integrales y en un cuarto.')]),
        dict(q='La pubertad es…', o=[
            ('la etapa en que el cuerpo cambia para hacerse adulto', True, 'Cada persona a su ritmo.'),
            ('una enfermedad', False, 'Es algo natural.'),
            ('solo cosa de chicos', False, 'Les pasa a todos.'),
            ('la vejez', False, 'No.')]),
    ],
    trucos=['Sentido → nervio → cerebro → nervio → músculo.', 'Haz una foto mental de tu plato: ¿hay color verde?'],
    errores=['Pensar que el corazón «piensa».', 'Saltarse el desayuno.', 'Burlarse de los cambios del cuerpo de otros.'],
    videos=[('FGfIZXUBy7Q', 'Sistema reproductor femenino y masculino', 'Smile and Learn - Español')],
    mas=r'''<p>Apunta durante una semana lo que comes y compáralo con el plato saludable. En ESO estudiarás la nutrición, las enfermedades y la salud con más detalle.</p>''',
)
