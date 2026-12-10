from svgs import *
from ._fig import tabla


def figs():
    rows = [('Hidratos de carbono', 'energía: pan, arroz, legumbres, fruta · 4 kcal/g', AC), ('Grasas (lípidos)', 'reserva de energía: aceite de oliva, frutos secos · 9 kcal/g', C2),
            ('Proteínas', 'construyen y reparan: legumbres, huevo, pescado · 4 kcal/g', C3), ('Vitaminas', 'regulan: fruta y verdura', C4), ('Minerales', 'calcio, hierro, yodo…', C5), ('Agua y fibra', 'hidratación y tránsito intestinal', C6)]
    f1 = tabla(rows, x2=150, size=12.5, label='Nutrientes')
    w, b = 440, ''
    partes = [('Verduras y hortalizas', .5, C6), ('Cereales integrales', .25, C2), ('Proteínas saludables', .25, C3)]
    a0 = -90
    import math
    for t, f, c in partes:
        a1 = a0 + 360 * f
        x0, y0 = 110 + 90 * math.cos(math.radians(a0)), 110 + 90 * math.sin(math.radians(a0))
        x1, y1 = 110 + 90 * math.cos(math.radians(a1)), 110 + 90 * math.sin(math.radians(a1))
        b += f'<path d="M110,110 L{x0:.1f},{y0:.1f} A90,90 0 {1 if f > .5 else 0} 1 {x1:.1f},{y1:.1f} Z" fill="{c}" opacity=".35" stroke="{c}"/>'
        a0 = a1
    b += txt(160, 115, '½ verduras', FG, 12.5) + txt(70, 160, '¼ cereales', FG, 12.5) + txt(68, 70, '¼ proteínas', FG, 12.5)
    b += txt(230, 60, 'Agua como bebida', AC, 13, 'start', True) + txt(230, 90, 'Aceite de oliva', C2, 13, 'start', True) + txt(230, 120, 'Fruta de postre', C4, 13, 'start', True) + txt(230, 150, 'Menos azúcar y sal', C5, 13, 'start', True)
    f2 = svg(w, 220, b, 'El plato saludable')
    return [('Los nutrientes', f1, 'Ningún alimento tiene todos los nutrientes: por eso la dieta debe ser variada.'),
            ('El plato saludable', f2, 'La mitad, verduras y fruta; un cuarto, cereales integrales; un cuarto, proteínas.')]


T = dict(
    n=3, id='alimentacion', titulo='Alimentación y nutrición', bloque='Hábitos saludables', saberes=['D1', 'C2'],
    objetivo='Distinguir alimentación y nutrición, conocer los nutrientes y su función, calcular la energía de un alimento y valorar la dieta mediterránea y la lectura crítica de etiquetas.',
    flash=[
        'Alimentación: acto voluntario de comer. Nutrición: proceso involuntario de aprovechar los nutrientes.',
        'Energía: hidratos y proteínas 4 kcal/g, grasas 9 kcal/g.',
        'Dieta equilibrada: hidratos 45-60 %, grasas 20-35 %, proteínas 10-15 % de la energía.',
        'Dieta mediterránea: aceite de oliva, verduras, legumbres, fruta, pescado, cereales.',
        'Etiquetas: mira azúcares, sal, grasas saturadas y tamaño de la ración.',
    ],
    cero=[
        'Los alimentos son lo que comemos; los nutrientes, las sustancias útiles que contienen.',
        'Necesitamos energía para movernos, pensar y hasta para dormir.',
        'Comer bien no es comer mucho: es comer variado y en cantidad adecuada.',
    ],
    fondo=[
        ('Nutrientes y su función', r'''<p>Función <b>energética</b>: hidratos de carbono y grasas. Función <b>estructural</b> (construir y reparar): proteínas, calcio. Función <b>reguladora</b>: vitaminas y minerales. El <b>agua</b> supone cerca del 60 % del cuerpo de un adulto, y la <b>fibra</b>, aunque no se digiere, ayuda al intestino. Las proteínas de origen vegetal (legumbres, cereales) combinadas aportan todos los aminoácidos necesarios.</p>'''),
        ('Calcular la energía', r'''<p>Un yogur con 5 g de proteínas, 6 g de hidratos y 3 g de grasas aporta \(5\cdot4+6\cdot4+3\cdot9=71\) kcal. Un adolescente necesita, como orientación, entre 2000 y 3000 kcal diarias según la edad, el sexo y la actividad física. La energía que sobra se guarda como grasa; la que falta se obtiene de las reservas.</p>'''),
        ('Dieta mediterránea y etiquetas', r'''<p>La huerta de Murcia da muchos de los alimentos de la <b>dieta mediterránea</b>: hortalizas, frutas, legumbres, aceite de oliva y pescado del Mediterráneo. Se asocia a menos enfermedades cardiovasculares. En las <b>etiquetas</b>, los ingredientes van de mayor a menor cantidad: si el azúcar es el primero, es el principal. Compara siempre por 100 g.</p>
<div class="box trap"><b>Cuidado</b> «Light» o «sin azúcares añadidos» no significa sano: mira la tabla nutricional completa.</div>'''),
    ],
    reel='bg3-t3-alimentacion', sim=('dieta', 'Calculadora de energía', 'Introduce los gramos de hidratos, proteínas y grasas de un alimento o una comida: verás las kilocalorías y el reparto respecto a las recomendaciones.'),
    ejemplos=[
        dict(t='Energía', enun='Un bocadillo tiene 45 g de hidratos, 15 g de proteínas y 10 g de grasas. ¿Cuántas kcal aporta?',
             sol=r'''<p>\(45\cdot4+15\cdot4+10\cdot9=180+60+90\).</p><p class="sol-ok">330 kcal.</p>'''),
        dict(t='Etiqueta', enun='Un cereal de desayuno indica 30 g de azúcares por cada 100 g. ¿Cuánto azúcar hay en una ración de 40 g?',
             sol=r'''<p>\(40\cdot\frac{30}{100}\).</p><p class="sol-ok">12 g, unos tres terrones.</p>'''),
        dict(t='Clasificar', enun='Clasifica según su nutriente principal: lentejas, aceite de oliva, naranja, arroz.',
             sol='<p>Piensa en qué aportan sobre todo.</p><p class="sol-ok">Lentejas: proteínas e hidratos (y fibra) · aceite: grasas · naranja: vitamina C y agua · arroz: hidratos.</p>'),
    ],
    test=[
        dict(q='¿Qué nutriente aporta más energía por gramo?', o=[
            ('Grasas', True, '9 kcal/g.'),
            ('Proteínas', False, '4 kcal/g.'),
            ('Hidratos', False, '4 kcal/g.'),
            ('Vitaminas', False, 'No aportan energía.')]),
        dict(q='La función principal de las proteínas es…', o=[
            ('estructural', True, 'Construyen y reparan tejidos.'),
            ('energética', False, 'Solo en segundo plano.'),
            ('reguladora', False, 'Esa es la de vitaminas y minerales.'),
            ('ninguna', False, 'No.')]),
        dict(q='En una etiqueta, los ingredientes se ordenan…', o=[
            ('de mayor a menor cantidad', True, 'El primero es el más abundante.'),
            ('por orden alfabético', False, 'No.'),
            ('de menor a mayor', False, 'Al revés.'),
            ('al azar', False, 'Está regulado.')]),
        dict(q='La nutrición es un proceso…', o=[
            ('involuntario', True, 'Lo hacen los aparatos sin que lo decidamos.'),
            ('voluntario', False, 'Eso es la alimentación.'),
            ('solo digestivo', False, 'Intervienen cuatro aparatos.'),
            ('opcional', False, 'Es una función vital.')]),
    ],
    trucos=['Recuerda 4-4-9.', 'Compara siempre por 100 g, no por ración.', 'Fruta entera mejor que zumo: conserva la fibra.'],
    errores=['Confundir alimentación y nutrición.', 'Pensar que toda grasa es mala: el aceite de oliva es saludable.', 'Saltarse el desayuno y compensar con ultraprocesados.'],
    videos=[('w3c8ThNa2Bo', 'Los nutrientes (3.º ESO)', 'Cuaderno de ciencias')],
    mas=r'''<p>Anota todo lo que comes durante tres días. Compáralo con el plato saludable y propón dos cambios realistas para mejorar tu dieta.</p>''',
)
