from svgs import *
from ._fig import tabla


def figs():
    W, H = 420, 230
    b = f'<circle cx="120" cy="115" r="80" fill="none" stroke="{FG}" stroke-width="2"/>'
    for ang, t in [(0, 'N'), (90, 'E'), (180, 'S'), (270, 'O')]:
        import math
        a = math.radians(ang)
        b += txt(120 + 95 * math.sin(a), 120 - 95 * math.cos(a), t, AC if t == 'N' else FG, 15, 'middle', True)
    b += f'<polygon points="120,45 128,115 112,115" fill="{C4}"/><polygon points="120,185 128,115 112,115" fill="{MU}"/>'
    b += txt(310, 60, 'Escala 1:25 000', AC, 13, 'middle', True) + txt(310, 80, '1 cm del mapa = 250 m', FG, 12)
    b += txt(310, 120, 'Escala 1:50 000', C3, 13, 'middle', True) + txt(310, 140, '1 cm del mapa = 500 m', FG, 12)
    b += txt(310, 180, 'Curvas de nivel juntas', C5, 13, 'middle', True) + txt(310, 200, '= pendiente fuerte', FG, 12)
    f1 = svg(W, H, b, 'Brújula y escala')
    rows = [('Sierra Espuña', 'Parque Regional: senderos, pinares, pozos de la nieve', C6), ('Calblanque', 'Parque Regional en Cartagena: dunas, calas y senderos', AC),
            ('El Valle y Carrascoy', 'Parque Regional junto a Murcia: rutas y miradores', C3), ('Vía Verde del Noroeste', 'antiguo trazado ferroviario hacia Caravaca', C2),
            ('Antes de salir', 'ruta, previsión del tiempo, agua, horario y avisar a alguien', C5), ('Respeta', 'senderos marcados, sin basura ni ruido, sin fuego', C4)]
    f2 = tabla(rows, x2=190, size=12, label='Naturaleza en la Región de Murcia')
    return [('Orientarse', f1, 'Con la escala conviertes distancias del mapa en distancias reales; con la brújula, sigues un rumbo.'),
            ('Espacios naturales cercanos', f2, 'La Región tiene parques regionales y vías verdes ideales para la actividad física en la naturaleza.')]


T = dict(
    n=11, id='naturaleza', titulo='Actividades en el medio natural y orientación', bloque='Entorno', saberes=['F1', 'B2'],
    objetivo='Interpretar mapas topográficos y usar la brújula para orientarse, planificar con seguridad una ruta de senderismo y practicar actividades en el medio natural de forma sostenible, conociendo los espacios naturales de la Región de Murcia.',
    flash=[
        'Escala: 1:25 000 → 1 cm = 250 m; 1:50 000 → 1 cm = 500 m.',
        'Curvas de nivel: unen puntos de igual altitud; juntas = pendiente fuerte.',
        'Brújula: la aguja apunta al norte magnético; orienta el mapa antes de leerlo.',
        'Seguridad: planificar, consultar el tiempo, llevar agua, avisar a alguien.',
        'Sostenibilidad: no dejar rastro, respetar fauna, flora y senderos.',
    ],
    cero=[
        'Salir a la naturaleza es una forma estupenda de hacer actividad física.',
        'Saber leer un mapa te da autonomía y seguridad.',
        'La Región de Murcia tiene montañas, costa y vías verdes muy cerca.',
    ],
    fondo=[
        ('El mapa', r'''<p>Un <b>mapa topográfico</b> representa el relieve con <b>curvas de nivel</b>, líneas que unen puntos de igual altitud: cuanto más juntas, más pendiente. La <b>escala</b> indica la relación entre el mapa y la realidad: en 1:25 000, 1 cm del mapa son 25 000 cm reales, es decir, <b>250 m</b>. La <b>leyenda</b> explica los símbolos (caminos, fuentes, edificios, vegetación). En las carreras de orientación se usan mapas especiales con colores propios y balizas de control.</p>'''),
        ('La brújula y el rumbo', r'''<p>La aguja de la <b>brújula</b> señala el <b>norte magnético</b>. Para <b>orientar el mapa</b>, gíralo hasta que su norte coincida con la aguja: así lo que ves a tu derecha estará a la derecha en el mapa. Para seguir un <b>rumbo</b>, coloca el borde de la brújula entre tu posición y tu destino en el mapa, gira el limbo hasta alinear sus líneas con el norte del mapa y, ya con la brújula en la mano, gira tú hasta que la aguja coincida con la flecha del limbo: la flecha de dirección marca el camino. Sin brújula, el Sol sale aproximadamente por el este y se pone por el oeste.</p>
<div class="box trap"><b>Cuidado</b> Los objetos metálicos y los móviles cerca de la brújula pueden desviar la aguja.</div>'''),
        ('Planificar con seguridad', r'''<p>Antes de salir: elige una ruta adecuada al <b>nivel</b> del grupo (distancia y desnivel), consulta la <b>previsión meteorológica</b> (en verano, el calor es el mayor riesgo en Murcia: sal temprano), lleva <b>agua</b> suficiente, comida, protección solar, gorra, calzado adecuado, un pequeño botiquín y el móvil cargado, y <b>avisa</b> a alguien de tu ruta y tu hora de vuelta. Una referencia para estimar el tiempo: unos 4 km/h en llano y añadir alrededor de una hora por cada 400 m de subida. Ante una emergencia, el <b>112</b>.</p>'''),
        ('Espacios naturales y sostenibilidad', r'''<p>La Región de Murcia ofrece espacios como el <b>Parque Regional de Sierra Espuña</b>, el <b>Parque Regional de Calblanque, Monte de las Cenizas y Peña del Águila</b> (Cartagena), el <b>Parque Regional El Valle y Carrascoy</b> y la <b>Vía Verde del Noroeste</b>, ideal para caminar o ir en bici. Practica con la filosofía de <b>no dejar rastro</b>: sigue los senderos marcados, llévate tu basura, no hagas fuego, no molestes a los animales ni arranques plantas, y respeta las normas de cada espacio protegido.</p>'''),
    ],
    reel='ef1e-t11-naturaleza', sim=('escala', 'Mapa y escala', 'Elige la escala del mapa y mide en centímetros: el simulador te da la distancia real y una estimación del tiempo de marcha según el desnivel.'),
    ejemplos=[
        dict(t='Escala', enun=r'''<p>En un mapa 1:25 000 mides 7,2 cm entre dos puntos. ¿Qué distancia real hay?</p>''',
             sol=r'''<p>7,2 cm × 25 000 = 180 000 cm = <b>1,8 km</b>.</p>'''),
        dict(t='Tiempo de marcha', enun=r'''<p>Una ruta de 10 km con 600 m de subida. Estima el tiempo con 4 km/h en llano y 1 h por cada 400 m de subida.</p>''',
             sol=r'''<p>Llano: 10 / 4 = 2,5 h. Subida: 600 / 400 = 1,5 h. Total aproximado: <b>4 h</b>, sin contar paradas. Es una estimación: el grupo, el calor y el terreno la cambian.</p>'''),
        dict(t='Planificar', enun=r'''<p>Vais a hacer una ruta por Calblanque en junio. Haz una lista de comprobación.</p>''',
             sol=r'''<p>Salir <b>temprano</b>; 1,5-2 L de <b>agua</b> por persona; gorra, protección solar y ropa ligera; calzado adecuado; algo de comida; botiquín; móvil cargado; ruta impresa; avisar del recorrido y hora de vuelta; respetar las zonas protegidas de dunas y no dejar basura.</p>'''),
    ],
    test=[
        dict(q='En un mapa 1:50 000, 2 cm son…', o=[
            ('1 km', True, '2 × 500 m.'),
            ('100 m', False, 'No.'),
            ('50 km', False, 'No.'),
            ('500 m', False, 'Eso es 1 cm.')]),
        dict(q='Curvas de nivel muy juntas indican…', o=[
            ('Pendiente fuerte', True, 'Mucho desnivel en poca distancia.'),
            ('Terreno llano', False, 'Al contrario.'),
            ('Un río', False, 'No.'),
            ('Una carretera', False, 'No.')]),
        dict(q='Antes de una ruta en verano en Murcia lo más importante es…', o=[
            ('Salir temprano y llevar agua suficiente', True, 'El calor es el mayor riesgo.'),
            ('Ir a mediodía para aprovechar la luz', False, 'Peligroso.'),
            ('No avisar a nadie', False, 'Siempre hay que avisar.'),
            ('Llevar solo refrescos', False, 'Mejor agua.')]),
        dict(q='«No dejar rastro» significa…', o=[
            ('Llevarse la basura y respetar el entorno', True, 'Sostenibilidad.'),
            ('Borrar las huellas de los pies', False, 'No.'),
            ('No usar mapa', False, 'No.'),
            ('Ir campo a través', False, 'Mejor por los senderos.')]),
    ],
    trucos=['Escala 1:25 000: multiplica los cm por 250 para tener metros.', 'Orienta siempre el mapa antes de decidir.', 'Agua, gorra, aviso: las tres claves del verano.'],
    errores=['Calcular el tiempo sin contar el desnivel.', 'Salir en las horas de más calor.', 'Llevar el móvil pegado a la brújula.'],
    videos=[('490Yu-0c7oU', 'Formas de orientarse: puntos cardinales, mapas, el sol y la brújula', 'Smile and Learn - Español')],
    mas=r'''<p>Planifica con tu grupo una ruta por un espacio natural cercano: mapa, distancia, desnivel, tiempo estimado, material y plan de seguridad. Si podéis, hacedla acompañados de un adulto.</p>''',
)
