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
    n=10, id='naturaleza', titulo='Actividades en la naturaleza', bloque='Interacción eficiente y sostenible con el entorno', saberes=['F1'],
    objetivo='Disfrutar de actividades en el medio natural como el senderismo y los juegos de orientación, preparando la salida con seguridad y cuidando el entorno.',
    flash=[
        'Senderismo: caminar por senderos.',
        'Mochila: agua, gorra, crema y almuerzo.',
        'Ir siempre por el sendero y en grupo.',
        'La basura vuelve contigo.',
        'Orientarse: mapa, brújula y el Sol.',
    ],
    cero=[
        'En Sierra Espuña hay muchos senderos señalizados.',
        'La aguja roja de la brújula señala el norte.',
        'El Sol sale más o menos por el este.',
    ],
    fondo=[
        ('Salir a la naturaleza', '<p>Caminar por el monte o la costa, jugar en un parque natural o montar en bici son <b>actividades en la naturaleza</b>. En la Región tenemos Sierra Espuña, Calblanque, El Valle y muchos senderos.</p>'),
        ('Prepararse', '<p>Antes de salir: elegir una ruta adecuada, mirar el tiempo y avisar en casa. En la mochila: <b>agua</b>, <b>gorra</b>, <b>crema solar</b>, almuerzo y una bolsa para la basura. Ir siempre con adultos y por el <b>sendero</b>.</p>'),
        ('Orientarse', '<p>Un <b>plano</b> o un <b>mapa</b> nos dice dónde están las cosas. La <b>brújula</b> señala el norte. En los juegos de orientación buscamos balizas siguiendo un plano.</p>\n<div class="box tip"><b>Juego</b> Haz un plano de tu casa o del patio y esconde una «baliza» para que tu familia la encuentre.</div>'),
    ],
    reel='e4p-t10-naturaleza', sim=('excursion', 'De excursión', 'Responde qué harías en cada situación de una excursión a la naturaleza.'),
    ejemplos=[
        dict(t='Mochila', enun='Di cuatro cosas para una excursión de verano.',
             sol='<p>Calor y sol.</p><p class="sol-ok">Agua, gorra, crema solar y almuerzo.</p>'),
        dict(t='Basura', enun='Al terminar el almuerzo, ¿qué haces con los envoltorios?',
             sol='<p>No dejar rastro.</p><p class="sol-ok">Los guardo en mi bolsa y los tiro en casa o en un contenedor.</p>'),
        dict(t='Brújula', enun='¿Qué señala la aguja roja de la brújula?',
             sol='<p>Un punto cardinal.</p><p class="sol-ok">El norte.</p>'),
    ],
    test=[
        dict(q='En el monte vamos…', o=[
            ('por el sendero y en grupo', True, 'Para no perderse ni dañar plantas.'),
            ('campo a través solos', False, 'Peligroso.'),
            ('sin avisar en casa', False, 'Hay que avisar.'),
            ('sin agua', False, 'No.')]),
        dict(q='La basura de la excursión…', o=[
            ('vuelve con nosotros', True, 'No se deja nada.'),
            ('se entierra', False, 'No.'),
            ('se deja bajo una piedra', False, 'No.'),
            ('se quema', False, 'Peligroso.')]),
        dict(q='La brújula sirve para…', o=[
            ('saber dónde está el norte', True, 'Orientarse.'),
            ('medir la temperatura', False, 'No.'),
            ('saber la hora', False, 'No.'),
            ('hacer fuego', False, 'No.')]),
        dict(q='En verano en la mochila no puede faltar…', o=[
            ('agua', True, 'Y gorra y crema.'),
            ('un abrigo grueso', False, 'No.'),
            ('una tableta', False, 'No hace falta.'),
            ('golosinas', False, 'No es lo esencial.')]),
    ],
    trucos=['Agua, gorra, crema y bolsa de basura.', 'Por el sendero, siempre en grupo.'],
    errores=['Salir en las horas de más calor.', 'Arrancar plantas o molestar animales.', 'Dejar basura.'],
    videos=[('490Yu-0c7oU', 'Formas de orientarse: puntos cardinales, mapas, el sol y la brújula', 'Smile and Learn - Español')],
    mas='<p>Elige con tu familia un sendero corto de la Región y hacedlo un fin de semana.</p>',
)
