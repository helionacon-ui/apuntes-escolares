from svgs import *
from ._fig import tabla


def figs():
    rows = [('Longitud', 'km, m, cm, mm · regla, cinta métrica', AC), ('Masa', 'kg, g · báscula, balanza', C3), ('Capacidad', 'L, ml · jarra medidora', C2)]
    f1 = tabla(rows, x2=120, size=15, label='Qué medimos y con qué')
    rows2 = [('1 km', '1 000 m', AC), ('1 m', '100 cm', C2), ('1 cm', '10 mm', C3), ('1 kg', '1 000 g', C4), ('1 L', '1 000 ml', C5), ('½ L', '500 ml · ¼ kg = 250 g', C6)]
    f2 = tabla(rows2, x2=80, size=15, label='Equivalencias básicas')
    return [('Tres magnitudes', f1, 'Una magnitud es todo lo que se puede medir.'),
            ('Para cambiar de unidad', f2, 'De una unidad mayor a una menor, se multiplica.')]


T = dict(
    n=7, id='medida', titulo='Longitud, masa y capacidad', bloque='Medida', saberes=['B1'],
    objetivo='Medir y estimar longitudes, masas y capacidades con las unidades e instrumentos adecuados y hacer cambios sencillos de unidad.',
    flash=[
        'Longitud: metro (m). Masa: kilo (kg) y gramo (g). Capacidad: litro (L).',
        '1 km = 1 000 m; 1 m = 100 cm; 1 cm = 10 mm.',
        '1 kg = 1 000 g.',
        '1 L = 1 000 ml; medio litro = 500 ml.',
        'Estima antes de medir.',
    ],
    cero=[
        'Tu palmo mide unos 15 cm.',
        'Un brik de leche tiene 1 litro.',
        'Un paquete de azúcar pesa 1 kg.',
    ],
    fondo=[
        ('Longitud', r'''<p>La unidad principal de longitud es el <b>metro</b> (m). Para distancias largas usamos el <b>kilómetro</b> (km): de Murcia a Cartagena hay unos 50 km. Para cosas pequeñas, el <b>centímetro</b> (cm) y el <b>milímetro</b> (mm). Se mide con regla, metro de carpintero o cinta métrica.</p>'''),
        ('Masa y capacidad', r'''<p>La <b>masa</b> se mide en <b>kilos</b> (kg) y <b>gramos</b> (g) con una báscula o una balanza: 1 kg = 1 000 g. La <b>capacidad</b> (lo que cabe en un recipiente) se mide en <b>litros</b> (L) y <b>mililitros</b> (ml): 1 L = 1 000 ml.</p>'''),
        ('Cambiar de unidad', r'''<p>Para pasar de una unidad <b>mayor a una menor</b>, multiplicas: 3 m = 300 cm. De una <b>menor a una mayor</b>, divides: 2 000 g = 2 kg.</p>
<div class="box tip"><b>Truco</b> Estima primero: si te sale que una mesa mide 800 m, algo ha fallado.</div>'''),
    ],
    reel='m3p-t7-medida', sim=('unidades', 'Cambia de unidad', 'Elige la magnitud, escribe una cantidad y las unidades. Verás cuántos escalones subes o bajas.'),
    ejemplos=[
        dict(t='Cambio', enun='¿Cuántos centímetros son 2 m y 35 cm?',
             sol='<p>2 m = 200 cm; 200 + 35.</p><p class="sol-ok">235 cm.</p>'),
        dict(t='Masa', enun='Compras 750 g de fresas y 1 kg de naranjas. ¿Cuántos gramos en total?',
             sol='<p>1 kg = 1 000 g; 1 000 + 750.</p><p class="sol-ok">1 750 g, es decir, 1 kg y 750 g.</p>'),
        dict(t='Capacidad', enun='¿Cuántos vasos de 250 ml llenas con una botella de 1 L?',
             sol='<p>1 L = 1 000 ml; 1 000 : 250.</p><p class="sol-ok">4 vasos.</p>'),
    ],
    test=[
        dict(q='1 metro tiene…', o=[
            ('100 cm', True, 'Cien centímetros.'),
            ('10 cm', False, 'No.'),
            ('1 000 cm', False, 'No.'),
            ('1 000 mm', False, 'Es cierto, pero la pregunta es en cm.')]),
        dict(q='¿Qué se mide en litros?', o=[
            ('el agua de una botella', True, 'Capacidad.'),
            ('la altura de una puerta', False, 'Longitud.'),
            ('el peso de una manzana', False, 'Masa.'),
            ('la hora', False, 'Tiempo.')]),
        dict(q='3 kg =', o=[
            ('3 000 g', True, '× 1 000.'),
            ('300 g', False, 'No.'),
            ('30 g', False, 'No.'),
            ('3 g', False, 'No.')]),
        dict(q='¿Qué unidad usarías para medir un lápiz?', o=[
            ('centímetros', True, 'Mide unos 18 cm.'),
            ('kilómetros', False, 'Demasiado grande.'),
            ('litros', False, 'Es capacidad.'),
            ('kilos', False, 'Es masa.')]),
    ],
    trucos=['Mayor → menor: multiplica. Menor → mayor: divide.', '«Kilo» significa mil: kilómetro, kilogramo.'],
    errores=['Mezclar unidades al sumar.', 'Confundir masa y capacidad.', 'Empezar a medir desde el borde de la regla en vez de desde el 0.'],
    videos=[('D-Txj8PaB_I', 'Unidades de medida: el centímetro y el metro', 'Peques Aprenden Jugando')],
    mas=r'''<p>Mide con una cinta métrica la altura de tu familia y ordénala. Pesa con una báscula de cocina distintas frutas.</p>''',
)
