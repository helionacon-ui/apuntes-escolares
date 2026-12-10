from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += f'<circle cx="100" cy="100" r="70" fill="none" stroke="{FG}" stroke-width="2"/>'
    for ang, t in ((0, 'N'), (90, 'E'), (180, 'S'), (270, 'O')):
        import math
        a = math.radians(ang - 90)
        b += txt(100 + 85 * math.cos(a), 100 + 85 * math.sin(a) + 5, t, C4 if t == 'N' else FG, 15, 'middle', True)
    b += f'<polygon points="100,38 92,100 108,100" fill="{C4}"/><polygon points="100,162 92,100 108,100" fill="{MU}"/>'
    b += txt(290, 60, 'La aguja roja', FG, 14) + txt(290, 80, 'señala el norte', FG, 14)
    b += txt(290, 120, 'Orienta el mapa:', MU, 13) + txt(290, 140, 'su norte con el', MU, 13) + txt(290, 160, 'de la brújula', MU, 13)
    f1 = svg(380, 200, b, 'La brújula')
    rows = [('Antes', 'ruta, tiempo y avisar a casa', C3), ('Mochila', 'agua, gorra, crema, almuerzo', AC), ('En la ruta', 'ir por el sendero, en grupo', C6), ('Basura', 'te la llevas contigo', C5), ('Respeto', 'sin ruidos ni coger plantas', C2)]
    f2 = tabla(rows, x2=130, size=15, label='Excursión segura y sostenible')
    return [('Orientarse', f1, 'Sin brújula, el Sol sale aproximadamente por el este y se pone por el oeste.'),
            ('En la naturaleza', f2, 'Sierra Espuña, Calblanque o el Valle son espacios protegidos de la Región.')]


T = dict(
    n=10, id='naturaleza', titulo='Actividades en la naturaleza y orientación', bloque='Interacción eficiente y sostenible con el entorno', saberes=['F1'],
    objetivo='Orientarse con un plano y una brújula sencilla, calcular distancias con la escala y planificar una salida a la naturaleza segura y respetuosa con el medio ambiente.',
    flash=[
        'Plano o mapa: dibujo del terreno visto desde arriba.',
        'La escala dice cuántas veces se ha reducido.',
        'La brújula señala el norte.',
        'Senderismo: ruta, agua, gorra y avisar a casa.',
        'No dejar rastro: la basura vuelve contigo.',
    ],
    cero=[
        'En una gymkhana por el patio sigues un plano para encontrar balizas.',
        'Si el mapa es 1:10 000, 1 cm del mapa son 100 m reales.',
        'En la montaña se va siempre por el sendero marcado.',
    ],
    fondo=[
        ('Planos y escala', r'''<p>Un <b>plano</b> o <b>mapa</b> representa el terreno visto desde arriba. Tiene una <b>leyenda</b> con los símbolos y una <b>escala</b>: en 1:10 000, 1 cm del mapa son 10 000 cm reales, es decir, 100 m.</p>
<p>En las carreras de <b>orientación</b> se busca una serie de <b>balizas</b> en orden con ayuda del mapa.</p>'''),
        ('La brújula', r'''<p>La aguja de la <b>brújula</b> está imantada y señala el <b>norte</b>. Para <b>orientar el mapa</b>, gíralo hasta que su norte coincida con el de la brújula: así lo que ves delante está también delante en el mapa.</p>'''),
        ('Salir a la naturaleza', r'''<p>Antes de salir, elige una ruta adecuada, mira el tiempo y avisa de adónde vas. Lleva agua, gorra, crema solar y algo de comer. En la ruta, ve por el <b>sendero</b>, en grupo y sin gritar. Llévate tu basura y no arranques plantas.</p>
<p>La Región tiene espacios naturales como <b>Sierra Espuña</b>, el <b>Parque Regional de Calblanque</b> o el <b>Valle</b> de Murcia, con rutas para ir en familia.</p>
<div class="box trap"><b>Cuidado</b> En verano evita las horas de más calor y no hagas fuego en el monte.</div>'''),
    ],
    reel='e5p-t10-naturaleza', sim=('escala', 'Mapa y tiempo de ruta', 'Elige la escala, mide en el mapa y añade el desnivel. Calcula la distancia real y el tiempo aproximado de la ruta.'),
    ejemplos=[
        dict(t='Escala', enun='En un mapa 1:25 000 mides 4 cm. ¿Qué distancia real es?',
             sol='<p>1 cm = 25 000 cm = 250 m; 4 × 250.</p><p class="sol-ok">1000 m, es decir, 1 km.</p>'),
        dict(t='Orientar', enun='El camino del mapa va hacia el norte, pero tú tienes el mapa al revés. ¿Qué haces?',
             sol='<p>El norte del mapa debe coincidir con el de la brújula.</p><p class="sol-ok">Gira el mapa hasta que coincidan.</p>'),
        dict(t='Mochila', enun='Preparas una ruta de 3 horas en mayo. ¿Qué llevas?',
             sol='<p>Calor y esfuerzo.</p><p class="sol-ok">Agua suficiente, gorra, crema, almuerzo, una bolsa para la basura y el teléfono de un adulto.</p>'),
    ],
    test=[
        dict(q='La aguja de la brújula señala el…', o=[
            ('norte', True, 'Está imantada.'),
            ('sur', False, 'No.'),
            ('este', False, 'No.'),
            ('cielo', False, 'No.')]),
        dict(q='En una escala 1:10 000, 1 cm son…', o=[
            ('100 m', True, '10 000 cm = 100 m.'),
            ('10 m', False, 'No.'),
            ('1 km', False, 'No.'),
            ('1 m', False, 'No.')]),
        dict(q='La basura en el monte…', o=[
            ('me la llevo', True, 'No dejar rastro.'),
            ('la escondo bajo una piedra', False, 'No.'),
            ('la quemo', False, '¡Nunca fuego!'),
            ('la tiro', False, 'No.')]),
        dict(q='Antes de una excursión hay que…', o=[
            ('avisar de adónde vamos', True, 'Seguridad.'),
            ('ir solo sin decir nada', False, 'No.'),
            ('salir a mediodía en agosto', False, 'Mucho calor.'),
            ('no llevar agua', False, 'No.')]),
    ],
    trucos=['Mapa orientado: norte con norte.', '1:10 000 → 1 cm = 100 m (quita dos ceros y son metros).'],
    errores=['Salirse del sendero.', 'Mirar el mapa sin orientarlo.', 'Ir sin agua suficiente.'],
    videos=[('490Yu-0c7oU', 'Formas de orientarse: puntos cardinales, mapas, el sol y la brújula', 'Smile and Learn - Español')],
    mas=r'''<p>Haz con tu familia una ruta corta señalizada de la Región. Dibuja después un plano sencillo del recorrido con su leyenda.</p>''',
)
