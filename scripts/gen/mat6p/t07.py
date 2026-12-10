from svgs import *
from ._fig import tabla


def figs():
    U = ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm']
    b = arrow_defs()
    for i, u in enumerate(U):
        x, y = 10 + i * 58, 10 + i * 22
        b += f'<rect x="{x}" y="{y}" width="56" height="28" rx="5" fill="{AC if u == "m" else C2}" opacity=".18"/>' + txt(x + 28, y + 19, u, AC if u == 'm' else FG, 15, 'middle', True)
    b += line(60, 190, 400, 190, C6, 2, arrow=True) + txt(230, 182, 'bajar: × 10 en cada escalón', C6, 13)
    b += line(400, 215, 60, 215, C4, 2, arrow=True) + txt(230, 235, 'subir: : 10 en cada escalón', C4, 13)
    f1 = svg(420, 245, b, 'Escalera de unidades de longitud')
    rows = [('Longitud', 'metro (m): 1 km = 1 000 m', AC), ('Masa', 'gramo (g): 1 kg = 1 000 g', C2), ('Capacidad', 'litro (L): 1 L = 1 000 mL', C3),
            ('Superficie', 'm²: 1 m² = 100 dm² (de 100 en 100)', C4), ('Hectárea', '1 ha = 10 000 m²', C5)]
    f2 = tabla(rows, x2=110, size=13.5, label='Unidades principales')
    return [('La escalera de las unidades', f1, 'Para pasar de m a cm bajas dos escalones: × 100. De m a km subes tres: : 1 000.'),
            ('Lo que mide cada unidad', f2, 'En superficie, cada escalón vale 100, no 10.')]


T = dict(
    n=7, id='medida', titulo='Longitud, masa, capacidad y superficie', bloque='Medida', saberes=['B1'],
    objetivo='Elegir la unidad adecuada para medir longitudes, masas, capacidades y superficies, estimar medidas y pasar de unas unidades a otras del Sistema Métrico Decimal.',
    flash=[
        'Longitud: km, hm, dam, m, dm, cm, mm.',
        'Masa: kg, hg, dag, g, dg, cg, mg.',
        'Capacidad: kL, hL, daL, L, dL, cL, mL.',
        'Cada escalón: × 10 hacia abajo y : 10 hacia arriba.',
        'Superficie: cada escalón × 100. 1 ha = 10 000 m².',
    ],
    cero=[
        'La distancia de Cartagena a Murcia se mide en kilómetros; un lápiz, en centímetros.',
        'Un brik de leche tiene 1 litro.',
        'Una hectárea es más o menos un campo de fútbol grande.',
    ],
    fondo=[
        ('El Sistema Métrico Decimal', r'''<p>Para medir usamos unidades que van de 10 en 10. Los prefijos son los mismos para todas:</p>
<ul><li><b>kilo</b> = 1 000, <b>hecto</b> = 100, <b>deca</b> = 10.</li><li><b>deci</b> = una décima, <b>centi</b> = una centésima, <b>mili</b> = una milésima.</li></ul>
<p>Así, 1 kg = 1 000 g y 1 cL = 0,01 L.</p>'''),
        ('Cambiar de unidad', r'''<ol><li>Escribe la escalera de unidades.</li><li>Cuenta los escalones entre una unidad y otra.</li><li>Si bajas, multiplica por 10 en cada escalón. Si subes, divide.</li></ol>
<p>Ejemplos: 3,5 km = 3 500 m (bajas 3). 750 g = 0,75 kg (subes 3). 2 L = 200 cL (bajas 2).</p>
<div class="box key"><b>Idea clave</b> Pasar a una unidad más pequeña da un número más grande.</div>'''),
        ('Superficie', r'''<p>La <b>superficie</b> mide lo que ocupa algo plano. Su unidad es el <b>metro cuadrado</b> (m²): un cuadrado de 1 m de lado.</p>
<p>En la escalera de superficie cada escalón vale <b>100</b>: 1 m² = 100 dm² = 10 000 cm². Para el campo se usa la <b>hectárea</b>: 1 ha = 10 000 m².</p>
<div class="box trap"><b>Cuidado</b> 1 m² no son 100 cm², son 10 000 cm².</div>'''),
        ('Estimar medidas', r'''<p>Antes de medir, intenta adivinar. Usa referencias: un paso de adulto mide unos 70 cm, una botella pequeña de agua tiene 0,5 L y un paquete de azúcar pesa 1 kg.</p>'''),
    ],
    reel='m6p-t7-medida', sim=('unidades', 'Cambia de unidad', 'Elige la magnitud, escribe una cantidad y las unidades de origen y destino. Verás cuántos escalones subes o bajas.'),
    ejemplos=[
        dict(t='Longitud', enun='La Manga mide unos 21 km. ¿Cuántos metros son?',
             sol='<p>De km a m bajas 3 escalones: × 1 000.</p><p class="sol-ok">21 000 m.</p>'),
        dict(t='Capacidad', enun='¿Cuántos vasos de 25 cL se llenan con una botella de 1,5 L?',
             sol='<p>1,5 L = 150 cL. 150 : 25.</p><p class="sol-ok">6 vasos.</p>'),
        dict(t='Masa', enun='Compras 750 g de queso y 1,2 kg de fruta. ¿Cuántos kilos llevas?',
             sol='<p>750 g = 0,75 kg. 0,75 + 1,2.</p><p class="sol-ok">1,95 kg.</p>'),
    ],
    test=[
        dict(q='2,5 m son…', o=[
            ('250 cm', True, 'Bajas dos escalones: × 100.'),
            ('25 cm', False, 'Solo has bajado uno.'),
            ('2 500 cm', False, 'Has bajado tres.'),
            ('0,25 cm', False, 'Has dividido.')]),
        dict(q='¿Qué unidad usarías para medir el agua de una piscina?', o=[
            ('kilolitro', True, 'Es mucha agua: miles de litros.'),
            ('mililitro', False, 'Es demasiado pequeña.'),
            ('gramo', False, 'Es de masa.'),
            ('metro', False, 'Es de longitud.')]),
        dict(q='3 000 g son…', o=[
            ('3 kg', True, '3 000 : 1 000.'),
            ('30 kg', False, 'No.'),
            ('300 kg', False, 'No.'),
            ('0,3 kg', False, 'No.')]),
        dict(q='1 m² es igual a…', o=[
            ('100 dm²', True, 'En superficie, cada escalón vale 100.'),
            ('10 dm²', False, 'Eso sería en longitud.'),
            ('1 000 dm²', False, 'No.'),
            ('1 dm²', False, 'No.')]),
    ],
    trucos=['Dibuja la escalera en el margen del examen.', 'Si el resultado no tiene sentido (un lápiz de 15 km), revisa los escalones.'],
    errores=['Multiplicar cuando hay que dividir.', 'Usar saltos de 10 en superficie.', 'Mezclar unidades distintas en la misma suma.'],
    videos=[('D-Txj8PaB_I', 'Unidades de medida: el centímetro y el metro', 'Peques Aprenden Jugando')],
    mas=r'''<p>Mide tu habitación con pasos y luego con cinta métrica. ¿Cuánto te has equivocado? En ESO usarás el metro cúbico y verás que 1 dm³ = 1 L.</p>''',
)
