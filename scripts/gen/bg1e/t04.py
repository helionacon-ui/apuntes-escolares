from svgs import *
from ._fig import tabla


def figs():
    capas = [('Troposfera', '0-12 km · tiempo atmosférico, nubes', AC), ('Estratosfera', '12-50 km · capa de ozono', C2), ('Mesosfera', '50-85 km · se queman los meteoros', C3), ('Termosfera', '85-600 km · auroras, satélites', C5), ('Exosfera', '> 600 km · se pierde en el espacio', MU)]
    f1 = tabla(capas[::-1], x2=130, size=12.5, label='Capas de la atmósfera')
    rows = [('Océanos y mares', '≈ 97 % (agua salada)', AC), ('Hielo y glaciares', '≈ 2 %', C2), ('Aguas subterráneas', '≈ 1 %', C3), ('Ríos, lagos, atmósfera', 'menos del 0,1 %', C4),
            ('Ciclo del agua', 'evaporación → condensación → precipitación → escorrentía e infiltración', C5)]
    f2 = tabla(rows, x2=150, size=12, label='La hidrosfera')
    return [('Atmósfera', f1, 'El aire es nitrógeno (78 %), oxígeno (21 %) y otros gases (1 %).'),
            ('Hidrosfera', f2, 'Solo una parte muy pequeña es agua dulce disponible.')]


T = dict(
    n=4, id='atmosfera-hidrosfera', titulo='La atmósfera y la hidrosfera', bloque='Geología', saberes=['B4', 'F2'],
    objetivo='Describir la composición y las capas de la atmósfera, explicar su papel en la vida (oxígeno, ozono, efecto invernadero), conocer la distribución del agua en la Tierra y el ciclo del agua, e identificar los problemas de contaminación y escasez de agua.',
    flash=[
        'Aire: 78 % nitrógeno, 21 % oxígeno, 1 % otros (CO₂, argón, vapor).',
        'Capas: troposfera, estratosfera (ozono), mesosfera, termosfera, exosfera.',
        'Efecto invernadero natural: mantiene la Tierra a unos 15 °C de media.',
        '97 % del agua es salada.',
        'Ciclo del agua: evaporación, condensación, precipitación, escorrentía, infiltración.',
    ],
    cero=[
        'Respiramos aire y bebemos agua: dos capas esenciales del planeta.',
        'En la Región el agua es escasa: hay que cuidarla.',
        'El tiempo atmosférico ocurre en la capa más baja.',
    ],
    fondo=[
        ('La atmósfera', r'''<p>Es la capa de gases que rodea la Tierra. Su composición: <b>nitrógeno</b> (78 %), <b>oxígeno</b> (21 %) y pequeñas cantidades de argón, <b>dióxido de carbono</b> y vapor de agua. Funciones: aporta el oxígeno para respirar y el CO₂ para la fotosíntesis, la <b>capa de ozono</b> (estratosfera) filtra los rayos ultravioleta, el <b>efecto invernadero natural</b> retiene calor y en la troposfera se forman las nubes y el tiempo.</p>'''),
        ('Contaminación del aire', r'''<p>El humo de los vehículos, las industrias y las quemas añade partículas y gases. Consecuencias: problemas respiratorios, <b>lluvia ácida</b> y aumento del efecto invernadero, que provoca el <b>cambio climático</b>. Soluciones: transporte público y bicicleta, energías renovables, eficiencia energética.</p>'''),
        ('La hidrosfera', r'''<p>Es el conjunto del agua de la Tierra. Casi toda es salada; el agua dulce está sobre todo en hielos y acuíferos. El <b>ciclo del agua</b>, movido por la energía del Sol, la mueve sin parar: evaporación, condensación en nubes, precipitación, escorrentía por ríos y ramblas e infiltración. En la Región de Murcia llueve poco (unos 300 mm al año en muchas zonas) y se usan trasvases, desaladoras y riego por goteo. La contaminación por nitratos de la agricultura ha dañado el Mar Menor.</p>
<div class="box trap"><b>Cuidado</b> El agujero de la capa de ozono y el efecto invernadero son problemas distintos.</div>'''),
    ],
    reel='bg1e-t4-atmosfera', sim=('altitud', 'Sube por la atmósfera', 'Mueve la altitud: verás en qué capa estás, la temperatura aproximada y cuánto aire queda por encima.'),
    ejemplos=[
        dict(t='Porcentajes', enun='En una habitación con 50 m³ de aire, ¿cuántos m³ son oxígeno?',
             sol=r'<p>\(0{,}21\cdot50\).</p><p class="sol-ok">Unos 10,5 m³.</p>'),
        dict(t='Ciclo', enun='Explica el recorrido de una gota de agua del Mar Menor hasta Sierra Espuña y de vuelta.',
             sol='<p>Sigue las fases.</p><p class="sol-ok">Se evapora con el sol, se condensa en una nube, el viento la lleva y cae como lluvia en la sierra; se infiltra o corre por una rambla hasta volver al mar.</p>'),
        dict(t='Ozono', enun='¿Por qué es importante la capa de ozono?',
             sol='<p>Rayos ultravioleta.</p><p class="sol-ok">Porque absorbe gran parte de la radiación ultravioleta del Sol, que daña la piel, los ojos y el ADN.</p>'),
    ],
    test=[
        dict(q='El gas más abundante del aire es…', o=[
            ('el nitrógeno', True, '78 %.'),
            ('el oxígeno', False, '21 %.'),
            ('el CO₂', False, 'Muy poco.'),
            ('el vapor de agua', False, 'Variable y escaso.')]),
        dict(q='La capa de ozono está en la…', o=[
            ('estratosfera', True, '12-50 km.'),
            ('troposfera', False, 'Ahí está el tiempo.'),
            ('exosfera', False, 'No.'),
            ('mesosfera', False, 'No.')]),
        dict(q='¿Qué porcentaje del agua de la Tierra es salada?', o=[
            ('alrededor del 97 %', True, 'Océanos y mares.'),
            ('el 50 %', False, 'No.'),
            ('el 10 %', False, 'No.'),
            ('el 70 %', False, 'Eso es lo que cubren los océanos.')]),
        dict(q='El paso de vapor a gotas de nube es la…', o=[
            ('condensación', True, 'Gas → líquido.'),
            ('evaporación', False, 'Líquido → gas.'),
            ('infiltración', False, 'Al suelo.'),
            ('escorrentía', False, 'Por la superficie.')]),
    ],
    trucos=['78-21-1: nitrógeno, oxígeno, resto.', 'Ozono = protector solar del planeta.', 'Evapora, condensa, llueve, corre, se infiltra.'],
    errores=['Decir que el aire es sobre todo oxígeno.', 'Confundir ozono y efecto invernadero.', 'Pensar que el agua dulce es abundante.'],
    videos=[],
    mas=r'''<p>Durante una semana, mide el agua que usa tu familia (mira el contador o estima duchas y lavados) y propone tres medidas de ahorro.</p>''',
)
