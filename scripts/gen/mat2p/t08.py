from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Longitud', 'metro (m) y centímetro (cm)', AC), ('Peso (masa)', 'kilo (kg)', C4), ('Capacidad', 'litro (L)', C2)]
    f1 = tabla(rows, w=400, x2=120, size=16, label='¿Qué medimos?')
    rows2 = [('1 m', '= 100 cm', AC), ('½ kg', 'medio kilo', C4), ('½ L', 'medio litro', C2)]
    f2 = tabla(rows2, w=300, x2=70, size=16, label='Equivalencias')
    return [('Unidades para medir', f1, 'Una regla mide centímetros; una cinta métrica, metros.'),
            ('Mitades', f2, 'Dos medios litros llenan una botella de un litro.')]


T = dict(
    n=8, id='medida', titulo='Medimos: longitud, peso y capacidad', bloque='Medida', saberes=['B1'],
    objetivo='Comparar y medir longitudes, pesos y capacidades, primero con el cuerpo y objetos y después con el metro, el centímetro, el kilo y el litro.',
    flash=[
        'Largo/corto, alto/bajo: longitud.',
        'Pesado/ligero: peso.',
        'Lleno/vacío: capacidad.',
        'Metro (m), centímetro (cm), kilo (kg), litro (L).',
        '1 m = 100 cm.',
    ],
    cero=[
        'Puedes medir la mesa con palmos.',
        'Una botella grande de agua suele tener 1,5 litros.',
        'Un paquete de arroz suele pesar 1 kilo.',
    ],
    fondo=[
        ('Comparar', '<p>Antes de medir, comparamos: más <b>largo</b> o más <b>corto</b>, más <b>pesado</b> o más <b>ligero</b>, cabe <b>más</b> o cabe <b>menos</b>. Podemos medir con <b>palmos</b>, <b>pies</b> o <b>pasos</b>, pero cada persona da un resultado distinto.</p>'),
        ('Unidades', '<p>Por eso usamos unidades iguales para todos: la <b>longitud</b> en <b>metros</b> y <b>centímetros</b> (1 m = 100 cm), el <b>peso</b> en <b>kilos</b> y la <b>capacidad</b> en <b>litros</b>.</p>'),
        ('Instrumentos', '<p>Usamos la <b>regla</b> y la <b>cinta métrica</b> para medir longitudes, la <b>báscula</b> o la <b>balanza</b> para pesar y jarras y botellas para la capacidad.</p>\n<div class="box tip"><b>Experimento</b> Mide la mesa con tus palmos y con los de un adulto: ¿sale lo mismo?</div>'),
    ],
    reel='m2p-t8-medida', sim=('unidades', '¿Qué unidad uso?', 'Elige la unidad adecuada para medir cada cosa.'),
    ejemplos=[
        dict(t='Unidad', enun='¿Con qué medirías el agua de un cubo?',
             sol='<p>Capacidad.</p><p class="sol-ok">En litros.</p>'),
        dict(t='Comparar', enun='¿Qué es más largo, 1 metro o 80 centímetros?',
             sol='<p>1 m = 100 cm.</p><p class="sol-ok">1 metro.</p>'),
        dict(t='Instrumento', enun='¿Con qué medirías cuánto pesas?',
             sol='<p>Peso.</p><p class="sol-ok">Con una báscula, en kilos.</p>'),
    ],
    test=[
        dict(q='Para medir un lápiz usamos…', o=[
            ('centímetros', True, 'Es corto.'),
            ('kilos', False, 'Es peso.'),
            ('litros', False, 'Es capacidad.'),
            ('metros', False, 'Es demasiado grande.')]),
        dict(q='1 metro son…', o=[
            ('100 centímetros', True, 'Siempre.'),
            ('10 centímetros', False, 'No.'),
            ('1000 centímetros', False, 'No.'),
            ('50 centímetros', False, 'Es medio metro.')]),
        dict(q='La leche se mide en…', o=[
            ('litros', True, 'Capacidad.'),
            ('kilos', False, 'No.'),
            ('metros', False, 'No.'),
            ('horas', False, 'No.')]),
        dict(q='Para pesar fruta usamos…', o=[
            ('una báscula', True, 'En kilos.'),
            ('una regla', False, 'Mide longitud.'),
            ('un reloj', False, 'Mide el tiempo.'),
            ('una jarra', False, 'Mide capacidad.')]),
    ],
    trucos=['Largo → metro. Pesado → kilo. Lleno → litro.', '1 m = 100 cm.'],
    errores=['Medir sin empezar en el 0 de la regla.', 'Confundir peso y tamaño.', 'Usar litros para medir longitudes.'],
    videos=[('D-Txj8PaB_I', 'Unidades de medida: el centímetro y el metro', 'Peques Aprenden Jugando')],
    mas='<p>Mide con una cinta métrica la altura de todas las personas de tu casa y ordénalas.</p>',
)
