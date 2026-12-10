from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 290, (0, 22), (0, 6), pad=38)
    P.axes(xt=[5, 10, 15, 20], yt=[1, 2, 3, 4, 5], xl='V (L)', yl='p (atm)')
    for T, c in [(200, C2), (300, AC), (400, C4)]:
        P.curve(lambda V, T=T: 1 * 0.082 * T / V, 2.8, 21.5, c=c)
        P.label({200: 3.2, 300: 5.2, 400: 7.6}[T], 0.082 * T / {200: 3.2, 300: 5.2, 400: 7.6}[T] + 0.25, f'{T} K', c, 12.5, 'start')
    f1 = P.render('Isotermas de 1 mol de gas ideal a 200, 300 y 400 K')
    rows = [('Boyle', 'T cte: p₁V₁ = p₂V₂', AC), ('Charles', 'p cte: V₁/T₁ = V₂/T₂', C2), ('Gay-Lussac', 'V cte: p₁/T₁ = p₂/T₂', C3), ('Gases ideales', 'pV = nRT ; R = 0,082 atm·L/(mol·K)', C4),
            ('Dalton', 'pᵢ = xᵢ·p_total', C5), ('Molaridad', 'M = moles de soluto / L de disolución', C6)]
    f2 = tabla(rows, x2=120, size=13, label='Leyes de los gases y concentración')
    return [('Isotermas', f1, 'A temperatura constante, p y V son inversamente proporcionales (ley de Boyle).'),
            ('Fórmulas', f2, 'La temperatura siempre en kelvin.')]


T = dict(
    n=2, id='gases', titulo='Gases y disoluciones', bloque='Química', saberes=['A2'],
    objetivo='Aplicar las leyes de los gases y la ecuación de estado de los gases ideales, las presiones parciales, y calcular y preparar disoluciones de concentración conocida.',
    flash=[
        'pV = nRT con R = 0,082 atm·L·mol⁻¹·K⁻¹ (o 8,31 J·mol⁻¹·K⁻¹).',
        'T(K) = T(°C) + 273. En condiciones normales (0 °C, 1 atm) 1 mol ocupa 22,4 L.',
        'Dalton: pᵢ = xᵢ·p_total, con xᵢ = nᵢ/n_total.',
        'Molaridad M = n_soluto / V_disolución (L); % en masa = m_soluto/m_disolución · 100.',
        'Dilución: M₁V₁ = M₂V₂.',
    ],
    cero=[
        'Un gas llena todo el recipiente y su presión se debe a los choques de las partículas.',
        'Si calientas un gas en un recipiente cerrado, su presión sube: por eso explotan los aerosoles al fuego.',
        'Una disolución es una mezcla homogénea: la concentración dice cuánto soluto hay.',
    ],
    fondo=[
        ('Leyes de los gases', r'''<p>La teoría cinética explica que la presión de un gas se debe a los choques de las partículas y que la temperatura mide su energía cinética media. <b>Boyle</b>: a T constante, \(pV=\) cte. <b>Charles</b>: a p constante, \(V/T=\) cte. <b>Gay-Lussac</b>: a V constante, \(p/T=\) cte. Juntas: \(\frac{p_1V_1}{T_1}=\frac{p_2V_2}{T_2}\). Con la hipótesis de Avogadro se llega a la <b>ecuación de los gases ideales</b> \(pV=nRT\).</p>'''),
        ('Gases ideales y mezclas', r'''<p>2 mol de gas a 27 °C en un recipiente de 10 L ejercen \(p=\frac{2\cdot0{,}082\cdot300}{10}=4{,}92\) atm. La ecuación permite calcular la masa molar de un gas: \(M=\frac{mRT}{pV}\), o su densidad \(d=\frac{pM}{RT}\). En una <b>mezcla</b>, cada gas ejerce su presión parcial como si estuviera solo, y la total es la suma (ley de Dalton). El aire a nivel del mar tiene un 21 % de O₂: \(p_{\text{O}_2}\approx0{,}21\) atm.</p>'''),
        ('Disoluciones', r'''<p>Formas de expresar la concentración: g/L, % en masa, % en volumen, <b>molaridad</b> (mol/L) y fracción molar. 10 g de NaCl (58,44 g/mol) en 250 mL de disolución: \(\frac{10/58{,}44}{0{,}25}=0{,}68\) M. Para <b>diluir</b> se añade disolvente y los moles de soluto no cambian: \(M_1V_1=M_2V_2\). Para preparar 250 mL de HCl 0,5 M a partir de HCl 2 M se toman 62,5 mL y se enrasa en un matraz aforado.</p>'''),
        ('Propiedades coligativas', r'''<p>Algunas propiedades dependen solo del número de partículas de soluto: el agua salada hierve por encima de 100 °C y congela por debajo de 0 °C (por eso se echa sal en las carreteras heladas), y la ósmosis explica por qué una lechuga se arruga en vinagreta. En las salinas de San Pedro del Pinatar el agua de mar se concentra por evaporación hasta que cristaliza la sal.</p>
<div class="box trap"><b>Cuidado</b> En la molaridad el volumen es el de la <b>disolución</b>, no el del disolvente.</div>'''),
    ],
    reel='f1-t2-gases', sim=('gases', 'Gas ideal en un recipiente', 'Cambia moles, temperatura y volumen: verás la presión, el punto en el diagrama p-V y cómo se mueven más rápido las partículas al calentar.'),
    ejemplos=[
        dict(t='Ecuación de estado', enun='¿Qué presión ejercen 2 mol de un gas a 27 °C en un recipiente de 10 L?',
             sol=r'''<p>\(p=\frac{nRT}{V}=\frac{2\cdot0{,}082\cdot300}{10}\).</p><p class="sol-ok">4,92 atm.</p>'''),
        dict(t='Molaridad', enun='Se disuelven 10 g de NaCl en agua hasta 250 mL. Calcula la molaridad.',
             sol=r'''<p>\(n=10/58{,}44=0{,}171\) mol. \(M=0{,}171/0{,}250\).</p><p class="sol-ok">0,68 M.</p>'''),
        dict(t='Dilución', enun='¿Qué volumen de HCl 2 M se necesita para preparar 250 mL de HCl 0,5 M?',
             sol=r'''<p>\(V_1=\frac{0{,}5\cdot250}{2}\).</p><p class="sol-ok">62,5 mL, enrasando con agua hasta 250 mL.</p>'''),
    ],
    test=[
        dict(q='Si se duplica la temperatura absoluta de un gas a volumen constante, la presión…', o=[('se duplica', True, 'Gay-Lussac.'), ('se reduce a la mitad', False, 'Al revés.'), ('no cambia', False, 'No.'), ('se cuadruplica', False, 'No.')]),
        dict(q='25 °C en kelvin son…', o=[('298 K', True, '25 + 273.'), ('248 K', False, 'Se suma.'), ('25 K', False, 'No.'), ('273 K', False, 'Es 0 °C.')]),
        dict(q='En una mezcla con 3 mol de N₂ y 1 mol de O₂ a 2 atm, la presión parcial del O₂ es…', o=[('0,5 atm', True, 'x = 1/4.'), ('1 atm', False, 'No.'), ('2 atm', False, 'Es la total.'), ('1,5 atm', False, 'Es la del N₂.')]),
        dict(q='Al diluir una disolución, el número de moles de soluto…', o=[('no cambia', True, 'Solo se añade disolvente.'), ('aumenta', False, 'No.'), ('disminuye', False, 'No.'), ('se duplica', False, 'No.')]),
    ],
    trucos=['Pasa la temperatura a kelvin lo primero.', 'Con R = 0,082 usa atm y litros.', 'En diluciones, M₁V₁ = M₂V₂ con los volúmenes en la misma unidad.'],
    errores=['Usar °C en las leyes de los gases.', 'Mezclar mL y L.', 'Usar el volumen del disolvente en la molaridad.'],
    videos=[('V8LLXr_81Ak', 'Leyes de los gases', 'Antonio José González Pareja')],
    mas=r'''<p>El simulador «Propiedades de los gases» de PhET permite cambiar temperatura, volumen y número de partículas y medir la presión. Comprueba con él las leyes de Boyle y Gay-Lussac.</p>''',
)
