from svgs import *
import math


def figs():
    b = arrow_defs()
    for i in range(6):
        for j in range(4):
            b += txt(40 + i * 60, 40 + j * 55, '×', MU, 18)
    b += f'<circle cx="200" cy="125" r="80" fill="none" stroke="{C4}" stroke-width="2.5" stroke-dasharray="6 4"/>'
    b += f'<circle cx="200" cy="45" r="8" fill="{AC}"/>' + line(200, 45, 260, 45, AC, 3, arrow=True) + txt(272, 50, 'v', AC, 15, bold=True, anchor='start')
    b += line(200, 53, 200, 100, C6, 3, arrow=True) + txt(212, 90, 'F', C6, 15, bold=True, anchor='start')
    b += txt(200, 245, 'B entra en el papel (×) · carga positiva', FG, 13, bold=True)
    f1 = svg(410, 260, b, 'Una carga positiva que entra perpendicular a un campo magnético describe una circunferencia')
    b = arrow_defs() + line(205, 30, 205, 230, C4, 4, arrow=True) + txt(220, 45, 'I', C4, 16, bold=True, anchor='start')
    for r in (35, 70, 105):
        b += f'<ellipse cx="205" cy="130" rx="{r}" ry="{r * .35:.1f}" fill="none" stroke="{AC}" stroke-width="2"/>'
    b += line(240, 130 + 12, 238, 130 + 12.5, AC, 2, arrow=True) + txt(330, 215, 'B = μ₀I / 2πd', AC, 14, bold=True)
    f2 = svg(410, 250, b, 'Líneas de campo magnético circulares alrededor de un hilo con corriente')
    return [('Fuerza de Lorentz', f1, 'La fuerza es perpendicular a la velocidad: no cambia el módulo de la velocidad, solo su dirección. Resultado: movimiento circular.'),
            ('Campo de un hilo', f2, 'Las líneas son circunferencias alrededor del hilo. Su sentido se da con la regla de la mano derecha.')]


T = dict(
    n=4, id='campo-magnetico', titulo='Campo magnético y fuerza de Lorentz', bloque='Campo electromagnético', saberes=['B2', 'B4'],
    objetivo='Calcular el campo magnético de hilos, espiras y solenoides, y la fuerza sobre cargas en movimiento y sobre corrientes; describir el movimiento circular de una partícula cargada.',
    flash=[
        'Lorentz: \\(\\vec F=q\\,\\vec v\\times\\vec B\\); módulo \\(F=|q|vB\\sin\\alpha\\).',
        'Carga ⊥ B: circunferencia de radio \\(r=\\frac{mv}{|q|B}\\) y periodo \\(T=\\frac{2\\pi m}{|q|B}\\).',
        'Hilo: \\(B=\\frac{\\mu_0I}{2\\pi d}\\); espira (centro): \\(B=\\frac{\\mu_0I}{2R}\\); solenoide: \\(B=\\mu_0\\frac{N}{L}I\\).',
        'Sobre un conductor: \\(\\vec F=I\\,\\vec L\\times\\vec B\\). Hilos paralelos: \\(\\frac FL=\\frac{\\mu_0I_1I_2}{2\\pi d}\\).',
        '\\(\\mu_0=4\\pi\\cdot10^{-7}\\) T·m/A. El campo magnético no es conservativo.',
    ],
    cero=[
        'Los imanes y las corrientes eléctricas crean campos magnéticos. Oersted lo descubrió en 1820 al ver que una brújula se movía junto a un cable con corriente: electricidad y magnetismo son dos caras de lo mismo.',
        'El campo magnético solo empuja a las cargas que se mueven, y lo hace de lado, perpendicular a su velocidad. Por eso las partículas cargadas giran en círculos: así funcionan los aceleradores circulares y las auroras polares.',
        'Dos cables con corriente en el mismo sentido se atraen. Los motores eléctricos de un patinete aprovechan precisamente la fuerza entre corrientes e imanes.',
    ],
    fondo=[
        ('Fuerza de Lorentz', r'''<div class="eqd">\[\vec F=q(\vec E+\vec v\times\vec B)\]</div><p>La parte magnética es perpendicular a \(\vec v\) y a \(\vec B\): no hace trabajo. Si \(\vec v\perp\vec B\), la partícula describe una circunferencia:</p>
<div class="eqd">\[|q|vB=m\frac{v^2}{r}\Rightarrow r=\frac{mv}{|q|B}\qquad T=\frac{2\pi m}{|q|B}\]</div><p>Si \(\vec v\parallel\vec B\), no hay fuerza. En el selector de velocidades, \(qE=qvB\Rightarrow v=E/B\).</p>'''),
        ('Campos creados por corrientes', r'''<div class="eqd">\[B_{hilo}=\frac{\mu_0I}{2\pi d}\qquad B_{espira}=\frac{\mu_0I}{2R}\qquad B_{solenoide}=\mu_0\frac{N}{L}I\]</div><p>Sentido: regla de la mano derecha (pulgar en la corriente, los dedos dan el giro de \(B\)). La ley de Ampère dice que la circulación de \(\vec B\) en una línea cerrada es \(\mu_0I_{enc}\): el campo magnético <b>no es conservativo</b>.</p>'''),
        ('Fuerzas sobre corrientes', r'''<div class="eqd">\[\vec F=I\,\vec L\times\vec B\qquad\frac FL=\frac{\mu_0I_1I_2}{2\pi d}\]</div>
<div class="box key"><b>Idea clave</b> Corrientes paralelas en el mismo sentido se atraen; en sentido contrario, se repelen (¡al revés que las cargas!).</div>
<div class="box trap"><b>Cuidado</b> Para el electrón, la fuerza tiene el sentido opuesto al que da \(\vec v\times\vec B\).</div>'''),
    ],
    reel='f-t4-lorentz', sim=('lorentz', 'Partícula en un campo magnético', 'Elige partícula, velocidad y campo: verás la circunferencia que describe, su radio y su periodo.'),
    ejemplos=[
        dict(t='Campo de un hilo', enun=r'Por un cable recto pasa una corriente de 10 A. ¿Qué campo magnético crea a 5 cm?',
             sol=r'''<p>\(B=\frac{4\pi\cdot10^{-7}\cdot10}{2\pi\cdot0{,}05}\).</p><p class="sol-ok">\(B=4\cdot10^{-5}\) T, comparable al campo magnético terrestre.</p>'''),
        dict(t='Protón en un campo', enun=r'Un protón entra a \(10^6\) m/s perpendicular a un campo de 0,1 T. Calcula el radio y el periodo. (\(m_p=1{,}67\cdot10^{-27}\) kg)',
             sol=r'''<p>\(r=\frac{1{,}67\cdot10^{-27}\cdot10^6}{1{,}6\cdot10^{-19}\cdot0{,}1}\approx0{,}104\) m. \(T=\frac{2\pi m}{qB}\approx6{,}56\cdot10^{-7}\) s.</p><p class="sol-ok">\(r\approx10{,}4\) cm; \(T\approx0{,}66\ \mu\)s.</p>'''),
        dict(t='Dos hilos paralelos', enun=r'Dos hilos paralelos separados 10 cm llevan 10 A y 5 A en el mismo sentido. Calcula la fuerza por metro.',
             sol=r'''<p>\(\frac FL=\frac{4\pi\cdot10^{-7}\cdot10\cdot5}{2\pi\cdot0{,}1}\).</p><p class="sol-ok">\(10^{-4}\) N/m, atractiva.</p>'''),
    ],
    test=[
        dict(q='Una carga que se mueve paralela a B…', o=[
            ('No sufre fuerza magnética', True, '\\(\\sin0=0\\).'),
            ('Gira en círculos', False, 'Solo si hay componente perpendicular.'),
            ('Se frena', False, 'La fuerza magnética no hace trabajo.'),
            ('Se acelera', False, 'No hay fuerza.')]),
        dict(q='Si se duplica la velocidad de una partícula en un campo magnético, el radio…', o=[
            ('Se duplica', True, '\\(r=mv/qB\\).'),
            ('Se reduce a la mitad', False, 'Es proporcional a v.'),
            ('No cambia', False, 'Lo que no cambia es el periodo.'),
            ('Se cuadruplica', False, 'Es lineal.')]),
        dict(q='El trabajo de la fuerza magnética sobre una carga es…', o=[
            ('Cero', True, 'La fuerza es siempre perpendicular a la velocidad.'),
            ('Positivo', False, 'No cambia la energía cinética.'),
            ('Negativo', False, 'No la frena.'),
            ('qvB', False, 'Eso es la fuerza, no el trabajo.')]),
        dict(q='Dos corrientes paralelas en sentidos opuestos…', o=[
            ('Se repelen', True, 'Opuestas se repelen.'),
            ('Se atraen', False, 'Eso ocurre en el mismo sentido.'),
            ('No interaccionan', False, 'Sí hay fuerza.'),
            ('Giran', False, 'Son fuerzas de atracción o repulsión.')]),
    ],
    trucos=['Para \\(\\vec v\\times\\vec B\\) con vectores unitarios: \\(\\vec i\\times\\vec j=\\vec k\\), \\(\\vec j\\times\\vec k=\\vec i\\), \\(\\vec k\\times\\vec i=\\vec j\\).', 'El periodo no depende de la velocidad: base del ciclotrón.', 'Dibuja × (entra) o • (sale) para el campo perpendicular al papel.'],
    errores=['Olvidar invertir el sentido para cargas negativas.', 'Usar el diámetro como radio.', 'Poner \\(\\mu_0=4\\pi\\cdot10^{-7}\\) y luego volver a multiplicar por π.'],
    videos=[('fII0eibvKPg', 'Campo magnético 1 · Líneas de campo y ley de Lorentz', 'AntonioProfe'),
            ('IjzQw2Cw_0E', 'Campo magnético: ejercicios resueltos de la ley de Lorentz', 'profesor10demates')],
    mas=r'''<p>Las auroras se producen cuando partículas del viento solar quedan atrapadas por el campo magnético terrestre y giran en espiral hacia los polos. En el CERN, imanes superconductores de 8 T obligan a los protones a seguir un anillo de 27 km.</p>''',
)
