from svgs import *
from ._fig import caja


def figs():
    P = Plot(440, 280, (0, 4.6), (0, 11.5), pad=40)
    P.axes(xt=[1, 2, 3, 4], yt=[2, 4, 6, 8, 10], xl='V', yl='p')
    k1, k2 = 10.0, 7.58
    a1, a2 = 10.0, 5 * 2 ** 1.4
    P.curve(lambda v: k1 / v, 1, 2, c=C4)
    P.curve(lambda v: a2 / v ** 1.4, 2, 4, c=AC)
    P.curve(lambda v: k2 / v, 2, 4, c=C2)
    P.curve(lambda v: a1 / v ** 1.4, 1, 2, c=AC)
    P.dot(1, 10, FG, 4, label='1', dx=-14, dy=0)
    P.dot(2, 5, FG, 4, label='2', dx=6, dy=-6)
    P.dot(4, k2 / 4, FG, 4, label='3', dx=6, dy=-6)
    P.dot(2, k2 / 2, FG, 4, label='4', dx=-16, dy=12)
    P.label(1.9, 8.2, 'isoterma T₁ (absorbe Q₁)', C4, 12, 'start')
    P.label(2.6, 0.9, 'isoterma T₂ (cede Q₂)', C2, 12, 'start')
    f1 = P.render('Ciclo de Carnot en el diagrama p-V')
    b = arrow_defs()
    b += caja(150, 6, 220, 40, 'Foco caliente T₁', [], C4)
    b += caja(170, 96, 180, 44, 'Máquina térmica', [], AC)
    b += caja(150, 190, 220, 40, 'Foco frío T₂', [], C2)
    b += line(260, 46, 260, 94, C4, 3, arrow=True) + txt(268, 76, 'Q₁', C4, 14, 'start', True)
    b += line(260, 140, 260, 188, C2, 3, arrow=True) + txt(268, 170, 'Q₂', C2, 14, 'start', True)
    b += line(350, 118, 440, 118, C6, 3, arrow=True) + txt(400, 110, 'W = Q₁ − Q₂', C6, 13, 'middle', True)
    f2 = svg(520, 240, b, 'Balance de energía de una máquina térmica')
    return [('El ciclo de Carnot', f1, 'Dos isotermas y dos adiabáticas: es el ciclo de mayor rendimiento posible entre dos temperaturas.'),
            ('Balance de energía', f2, 'η = W/Q₁ = 1 − Q₂/Q₁. Para Carnot, η = 1 − T₂/T₁ con temperaturas en kelvin.')]


T = dict(
    n=5, id='termica', titulo='Termodinámica y máquinas térmicas', bloque='Sistemas mecánicos', saberes=['C2'],
    objetivo='Aplicar el primer principio a procesos de gases, calcular trabajo y calor en transformaciones sencillas, enunciar el segundo principio y calcular rendimientos reales e ideales (Carnot), potencias y consumos de combustible.',
    flash=[
        'Primer principio: Q = ΔU + W (Q absorbido > 0; W realizado por el gas > 0).',
        'Isobárico: W = p·ΔV. Isotérmico: W = n·R·T·ln(V₂/V₁). Adiabático: Q = 0, p·V^γ = cte.',
        'Rendimiento: η = W/Q₁ = 1 − Q₂/Q₁. Carnot: η = 1 − T₂/T₁ (en K).',
        'Potencia útil = η · potencia aportada; potencia aportada = consumo (kg/s) · poder calorífico (J/kg).',
        'Ninguna máquina real supera el rendimiento de Carnot entre los mismos focos.',
    ],
    cero=[
        'Una máquina térmica convierte calor en trabajo: motores de coche, turbinas de una central.',
        'Siempre necesita un foco caliente y uno frío, y siempre pierde parte del calor.',
        'El rendimiento dice qué parte del calor se convierte en trabajo útil.',
    ],
    fondo=[
        ('Primer principio', r'''<p>La energía se conserva: el calor Q que recibe un sistema se invierte en aumentar su energía interna ΔU y en realizar trabajo W: <b>Q = ΔU + W</b>. En un gas ideal, la energía interna solo depende de la temperatura. Trabajo en procesos sencillos: <b>isocórico</b> (V constante): W = 0, Q = ΔU; <b>isobárico</b> (p constante): W = p·(V₂ − V₁); <b>isotérmico</b> (T constante): ΔU = 0, Q = W = nRT·ln(V₂/V₁); <b>adiabático</b> (sin intercambio de calor): Q = 0, W = −ΔU y p·V^γ = constante (γ ≈ 1,4 para el aire). En un diagrama p-V el trabajo es el área bajo la curva; en un ciclo, el área encerrada.</p>'''),
        ('Segundo principio y Carnot', r'''<p>Es imposible construir una máquina que transforme íntegramente en trabajo el calor de un único foco (Kelvin-Planck): siempre hay que ceder calor Q₂ a un foco frío. El <b>rendimiento</b> es η = W/Q₁ = (Q₁ − Q₂)/Q₁. El <b>ciclo de Carnot</b> (expansión isotérmica, expansión adiabática, compresión isotérmica, compresión adiabática) es reversible e ideal y tiene el máximo rendimiento posible: <b>η = 1 − T₂/T₁</b>, con T en kelvin. Para aumentarlo hay que subir T₁ o bajar T₂. La central de ciclo combinado de Escombreras (Cartagena) encadena una turbina de gas y una de vapor para aprovechar mejor el calor.</p>'''),
        ('Potencia y consumo', r'''<p>Si un motor consume combustible con un caudal másico ṁ (kg/s) y poder calorífico Pc (J/kg), la potencia aportada es P₁ = ṁ·Pc y la útil P = η·ṁ·Pc. Con caudal volumétrico se usa la densidad: ṁ = ρ·Q<sub>v</sub>. Unidades frecuentes: 1 kWh = 3,6·10⁶ J; 1 kcal = 4,18 kJ; 1 CV = 736 W. El calor que no se aprovecha (Q₂) se disipa por el escape y la refrigeración.</p>'''),
        ('Tipos de máquinas térmicas', r'''<p>De <b>combustión externa</b> (el fluido de trabajo no es el combustible): máquina de vapor, turbina de vapor, motor Stirling. De <b>combustión interna</b>: motores alternativos de gasolina y diésel (tema 6) y turbinas de gas (aviones, centrales). Las <b>máquinas frigoríficas</b> y las <b>bombas de calor</b> funcionan al revés: consumen trabajo para llevar calor del foco frío al caliente (tema 7).</p>
<div class="box trap"><b>Cuidado</b> El rendimiento de Carnot se calcula con temperaturas absolutas: 27 °C = 300 K. Con grados Celsius el resultado es falso.</div>'''),
    ],
    reel='t-t5-termica', sim=('carnot', 'Máquina térmica de Carnot', 'Cambia las temperaturas de los focos y el calor absorbido: calcula el rendimiento máximo, el trabajo y el calor cedido.'),
    ejemplos=[
        dict(t='Carnot', enun=r'''<p>Una máquina de Carnot trabaja entre 500 °C y 27 °C. Calcula su rendimiento. Si absorbe 5000 J por ciclo, ¿qué trabajo hace?</p>''',
             sol=r'''<p>T₁ = 773 K, T₂ = 300 K. η = 1 − 300/773 = <b>0,612 (61,2 %)</b>. W = 0,612·5000 = <b>3060 J</b>; Q₂ = 5000 − 3060 = 1940 J.</p>'''),
        dict(t='Máquina real', enun=r'''<p>Una máquina absorbe 2000 J del foco caliente y produce 600 J de trabajo por ciclo. Calcula η y el calor cedido. ¿Podría funcionar entre 400 K y 300 K?</p>''',
             sol=r'''<p>η = 600/2000 = <b>0,30</b>; Q₂ = 2000 − 600 = <b>1400 J</b>. η Carnot entre 400 y 300 K = 1 − 300/400 = 0,25 &lt; 0,30: <b>imposible</b>, superaría el máximo teórico.</p>'''),
        dict(t='Consumo', enun=r'''<p>Un motor de 100 kW útiles tiene un rendimiento del 35 % y usa gasóleo de poder calorífico 42 000 kJ/kg. Calcula el consumo en kg/h.</p>''',
             sol=r'''<p>Potencia aportada = 100/0,35 = 285,7 kW. ṁ = 285,7/42 000 = 6,80·10⁻³ kg/s = <b>24,5 kg/h</b>.</p>'''),
    ],
    test=[
        dict(q='En un proceso isotérmico de un gas ideal…', o=[
            ('ΔU = 0 y Q = W', True, 'U depende solo de T.'),
            ('W = 0', False, 'Isocórico.'),
            ('Q = 0', False, 'Adiabático.'),
            ('p es constante', False, 'Isobárico.')]),
        dict(q='El rendimiento de Carnot entre 600 K y 300 K es…', o=[
            ('50 %', True, '1 − 300/600.'),
            ('100 %', False, 'Imposible.'),
            ('200 %', False, 'No.'),
            ('25 %', False, 'No.')]),
        dict(q='Para aumentar el rendimiento de Carnot hay que…', o=[
            ('Subir T₁ o bajar T₂', True, 'η = 1 − T₂/T₁.'),
            ('Bajar T₁', False, 'Lo reduce.'),
            ('Aumentar el tamaño', False, 'No influye.'),
            ('Usar más combustible', False, 'No cambia η.')]),
        dict(q='1 kWh equivale a…', o=[
            ('3,6·10⁶ J', True, '1000 W · 3600 s.'),
            ('1000 J', False, 'No.'),
            ('3600 J', False, 'Eso es 1 Wh.'),
            ('4,18 kJ', False, 'Una kcal.')]),
    ],
    trucos=['Pasa siempre a kelvin: T(K) = T(°C) + 273.', 'Comprueba que η real < η Carnot.', 'Consumo = potencia útil / (η · Pc).'],
    errores=['Usar °C en Carnot.', 'Olvidar que Q₂ = Q₁ − W.', 'Confundir potencia útil y aportada.'],
    videos=[('5YLAuJf6Ag8', 'Máquina térmica, rendimiento y ciclo de Carnot', 'Enrique Jemio')],
    mas=r'''<p>Visita el <a href="https://phet.colorado.edu/es/simulations/gas-properties" rel="noopener" target="_blank">simulador «Propiedades de los gases» de PhET</a> para ver cómo cambian presión, volumen y temperatura.</p>''',
)
