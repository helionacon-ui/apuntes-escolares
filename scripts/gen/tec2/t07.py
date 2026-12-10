from svgs import *
from ._fig import caja, tabla


def figs():
    b = arrow_defs()
    b += caja(40, 10, 160, 50, 'Condensador', ['cede Q₁ al exterior'], C4)
    b += caja(40, 190, 160, 50, 'Evaporador', ['absorbe Q₂ del interior'], C2)
    b += caja(250, 100, 120, 50, 'Compresor', ['consume W'], C5)
    b += caja(0, 100, 100, 50, 'Válvula', ['de expansión'], C3)
    b += line(250, 125, 200, 40, FG, 2, arrow=True) + line(40, 60, 40, 100, FG, 2, arrow=True)
    b += line(40, 150, 80, 190, FG, 2, arrow=True) + line(200, 215, 300, 150, FG, 2, arrow=True)
    b += txt(240, 70, 'gas caliente a alta p', MU, 11, 'start') + txt(220, 200, 'gas frío a baja p', MU, 11, 'start')
    b += txt(10, 175, 'líquido', MU, 11, 'start')
    f1 = svg(420, 250, b, 'Circuito de compresión de una máquina frigorífica')
    rows = [('Frigorífico', 'COP = Q₂/W; ideal Q₂/W = T₂/(T₁ − T₂)', C2), ('Bomba de calor', 'COP = Q₁/W; ideal T₁/(T₁ − T₂)', C4),
            ('Balance', 'Q₁ = Q₂ + W', AC), ('Relación', 'COP bomba = COP frigorífico + 1', C3), ('Refrigerantes', 'R-290 (propano), R-744 (CO₂), HFC de bajo potencial', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Eficiencia')
    return [('El ciclo de compresión', f1, 'El refrigerante se evapora dentro (absorbe calor) y se condensa fuera (lo cede); el compresor aporta el trabajo para subir la presión.'),
            ('Eficiencia', f2, 'La eficiencia se expresa con el COP (o EER en aire acondicionado) y puede ser mayor que 1: no es un rendimiento.')]


T = dict(
    n=7, id='frigorificas', titulo='Máquinas frigoríficas y bombas de calor', bloque='Sistemas mecánicos', saberes=['C2', 'G1'],
    objetivo='Explicar el ciclo de compresión de vapor, calcular la eficiencia (COP) de máquinas frigoríficas y bombas de calor reales e ideales, y resolver balances de calor, trabajo, potencia y energía consumida.',
    flash=[
        'Máquina frigorífica: extrae Q₂ del foco frío consumiendo W; cede Q₁ = Q₂ + W al foco caliente.',
        'COP frigorífico = Q₂/W; ideal (Carnot) = T₂/(T₁ − T₂).',
        'Bomba de calor: COP = Q₁/W; ideal = T₁/(T₁ − T₂). COP bomba = COP frigorífico + 1.',
        'Elementos: compresor, condensador, válvula de expansión, evaporador.',
        'Cuanto menor sea la diferencia de temperaturas, mayor el COP.',
    ],
    cero=[
        'Un frigorífico no «fabrica frío»: saca calor de dentro y lo echa fuera, por eso la rejilla de atrás está caliente.',
        'Para eso necesita energía eléctrica, que usa el compresor.',
        'Una bomba de calor hace lo mismo pero para calentar una casa.',
    ],
    fondo=[
        ('El ciclo de compresión de vapor', r'''<p>Un fluido <b>refrigerante</b> recorre un circuito cerrado. En el <b>evaporador</b> (dentro de la nevera o de la cámara) se evapora a baja presión y baja temperatura, absorbiendo el calor Q₂. El <b>compresor</b> aspira ese vapor y lo comprime, con lo que se calienta (consume el trabajo W). En el <b>condensador</b> (fuera) el vapor caliente cede el calor Q₁ y se condensa. La <b>válvula de expansión</b> baja la presión del líquido, que se enfría y vuelve al evaporador. Balance: <b>Q₁ = Q₂ + W</b>.</p>'''),
        ('COP de frigoríficos y bombas de calor', r'''<p>La eficiencia se mide con el <b>coeficiente de operación</b> (COP). Frigorífico: COP = Q₂/W (calor extraído por unidad de trabajo). Bomba de calor: COP = Q₁/W (calor entregado). Límites ideales de Carnot, con T en kelvin: COP<sub>f</sub> = T₂/(T₁ − T₂) y COP<sub>bc</sub> = T₁/(T₁ − T₂). Un COP de 4 significa que por cada kWh eléctrico se mueven 4 kWh de calor: no viola la conservación de la energía porque el calor no se crea, se transporta. Por eso las bombas de calor (aerotermia) son mucho más eficientes que las resistencias eléctricas para calentar agua o viviendas.</p>'''),
        ('Potencia y energía', r'''<p>Con potencias en lugar de energías: COP = P<sub>frigorífica</sub>/P<sub>eléctrica</sub>. La energía consumida en un tiempo t es E = P·t (en kWh si P en kW y t en h) y su coste, E · precio. En la Región de Murcia la industria agroalimentaria (cámaras frigoríficas para frutas y hortalizas del Campo de Cartagena, conserveras) depende del frío industrial, por lo que el COP de las instalaciones tiene un gran impacto en el consumo y en la factura.</p>'''),
        ('Refrigerantes y medio ambiente', r'''<p>Los antiguos CFC destruían la capa de ozono y se prohibieron (Protocolo de Montreal, 1987); sus sustitutos HFC tienen un alto potencial de calentamiento global y se están retirando en la Unión Europea. Hoy se usan refrigerantes naturales como el propano (R-290), el amoniaco (R-717) en industria o el CO₂ (R-744).</p>
<div class="box trap"><b>Cuidado</b> El COP ideal también usa kelvin. Y no confundas: en la bomba de calor el calor útil es Q₁ (el que entra en casa), no Q₂.</div>'''),
    ],
    reel='t-t7-frigorificas', sim=('cop', 'Frigorífico y bomba de calor', 'Ajusta las temperaturas interior y exterior y la potencia eléctrica: calcula el COP ideal y los calores intercambiados.'),
    ejemplos=[
        dict(t='COP ideal', enun=r'''<p>Un congelador mantiene −18 °C en una cocina a 30 °C. Calcula su COP máximo.</p>''',
             sol=r'''<p>T₂ = 255,15 K, T₁ = 303,15 K. COP<sub>f</sub> = 255,15/(303,15 − 255,15) = 255,15/48 = <b>5,32</b>.</p>'''),
        dict(t='Frigorífico real', enun=r'''<p>Un frigorífico extrae 300 W de su interior consumiendo 100 W. Calcula el COP y el calor cedido a la cocina por segundo. Si funciona 8 h al día, ¿cuánta energía consume al día?</p>''',
             sol=r'''<p>COP = 300/100 = <b>3</b>. Q₁ = 300 + 100 = <b>400 W</b> (400 J cada segundo). Energía = 0,1 kW · 8 h = <b>0,8 kWh</b> al día.</p>'''),
        dict(t='Bomba de calor', enun=r'''<p>Una bomba de calor calienta agua a 45 °C tomando calor del aire exterior a 5 °C. Calcula el COP ideal. Si la real tiene COP = 4 y entrega 8 kW, ¿qué potencia eléctrica consume?</p>''',
             sol=r'''<p>COP<sub>ideal</sub> = 318,15/(318,15 − 278,15) = 318,15/40 = <b>7,95</b>. P eléctrica = 8/4 = <b>2 kW</b>; toma del aire 8 − 2 = 6 kW.</p>'''),
    ],
    test=[
        dict(q='El COP de un frigorífico es…', o=[
            ('Q₂/W', True, 'Calor extraído entre trabajo.'),
            ('W/Q₂', False, 'Al revés.'),
            ('Q₁/W', False, 'Bomba de calor.'),
            ('1 − T₂/T₁', False, 'Rendimiento de Carnot.')]),
        dict(q='¿Puede el COP ser mayor que 1?', o=[
            ('Sí, porque el calor se transporta, no se crea', True, 'Lo habitual es 2-5.'),
            ('No, violaría la conservación de la energía', False, 'No la viola.'),
            ('Solo en bombas de calor', False, 'También en frigoríficos.'),
            ('Solo si T₂ > T₁', False, 'No.')]),
        dict(q='En el evaporador el refrigerante…', o=[
            ('Absorbe calor del foco frío', True, 'Se evapora.'),
            ('Cede calor al exterior', False, 'Condensador.'),
            ('Se comprime', False, 'Compresor.'),
            ('Pierde presión', False, 'Válvula de expansión.')]),
        dict(q='Si el COP frigorífico de una máquina es 3, como bomba de calor sería…', o=[
            ('4', True, 'COP_bc = COP_f + 1.'),
            ('3', False, 'No.'),
            ('2', False, 'No.'),
            ('1/3', False, 'No.')]),
    ],
    trucos=['Dibuja las flechas Q₁, Q₂ y W antes de calcular.', 'COP ideal: T del foco que interesa entre la diferencia de temperaturas.', 'Q₁ = Q₂ + W siempre.'],
    errores=['Usar °C en el COP ideal.', 'Tomar Q₂ como calor útil en una bomba de calor.', 'Llamar «rendimiento» al COP.'],
    videos=[('Ew5wAgfXlxg', 'Máquina frigorífica y bomba de calor: funcionamiento y rendimiento', 'Tecnonauta.3du')],
    mas=r'''<p>El IDAE explica la aerotermia y su eficiencia en su web: <a href="https://www.idae.es/" rel="noopener" target="_blank">idae.es</a>.</p>''',
)
