from svgs import *
import math


def figs():
    P = Plot(400, 260, (-6, 0), (-10, -4), 40).axes([-5, -4, -3, -2, -1], [-9, -8, -7, -6, -5], '', '')
    Ks = 1.8e-10
    P.curve(lambda L: math.log10((-10 ** L + math.sqrt(10 ** (2 * L) + 4 * Ks)) / 2), -6, 0, AC, 3)
    P.dot(-1, math.log10(1.8e-9), C4, 5, 's = 1,8·10⁻⁹ M', -120, -10).label(-5.8, -4.6, 'agua pura: s = 1,34·10⁻⁵ M', C6, 12, 'start', True).label(-3, -9.75, 'log [Cl⁻] añadido →', MU, 12).label(-0.3, -4.2, 'log s', MU, 12, 'end')
    f1 = P.render('Solubilidad del cloruro de plata frente a la concentración de cloruro añadido')
    b = arrow_defs()
    b += f'<rect x="30" y="20" width="100" height="200" rx="8" fill="{LN}" opacity=".25"/>'
    b += line(30, 120, 130, 120, C3, 3) + txt(140, 124, 'Q = Ks: saturada', C3, 14, 'start', True)
    b += txt(140, 60, 'Q > Ks: precipita', C4, 14, 'start', True) + txt(140, 186, 'Q < Ks: no precipita', C6, 14, 'start', True)
    b += line(80, 100, 80, 40, C4, 2.5, arrow=True) + line(80, 140, 80, 200, C6, 2.5, arrow=True)
    f2 = svg(410, 240, b, 'Criterio de precipitación comparando el producto iónico con el producto de solubilidad')
    return [('Efecto del ion común', f1, 'Añadir cloruro hace que el AgCl sea mucho menos soluble: con 0,1 M de Cl⁻ la solubilidad baja unas 7000 veces.'),
            ('¿Precipita?', f2, 'Calcula Q con las concentraciones justo después de mezclar y compáralo con Ks.')]


T = dict(
    n=8, id='solubilidad', titulo='Equilibrios de solubilidad y precipitación', bloque='Reacciones químicas', saberes=['B5'],
    objetivo='Relacionar solubilidad y producto de solubilidad, predecir si se forma un precipitado y explicar el efecto del ion común.',
    flash=[
        '\\(\\mathrm{A_mB_n(s)\\rightleftharpoons mA^{n+}+nB^{m-}}\\): \\(K_s=[A^{n+}]^m[B^{m-}]^n\\).',
        'AB: \\(K_s=s^2\\). AB₂: \\(K_s=4s^3\\). A₂B₃: \\(K_s=108s^5\\).',
        'Precipita si \\(Q&gt;K_s\\) (Q con las concentraciones tras mezclar).',
        'Ion común: añadir uno de los iones disminuye la solubilidad.',
        'Solubilidad en g/L = s (mol/L) × M (g/mol).',
    ],
    cero=[
        'El agua de Murcia es dura: lleva mucho calcio y magnesio disueltos, y al hervirla deja cal en el hervidor. Esa cal es un sólido que se forma porque ya no cabe más disuelto.',
        'Las sales poco solubles se disuelven solo un poco hasta que la disolución queda saturada. Entonces hay un equilibrio entre el sólido y sus iones, y su constante se llama producto de solubilidad, Ks.',
        'Comparando lo que hay disuelto con Ks sabemos si se formará un sólido (un precipitado) al mezclar dos disoluciones.',
    ],
    fondo=[
        ('Solubilidad y Ks', r'''<div class="eqd">\[\mathrm{CaF_2(s)\rightleftharpoons Ca^{2+}+2F^-}\qquad K_s=s(2s)^2=4s^3\]</div><p>Compara solubilidades calculando s; no compares directamente las Ks si las sales tienen distinta estequiometría.</p>'''),
        ('Precipitación', r'''<p>Al mezclar dos disoluciones, cada concentración se diluye: \(c'=c\,V/V_T\). Con ellas calcula \(Q=[A]^m[B]^n\).</p>
<div class="box trap"><b>Cuidado</b> No olvides la dilución al mezclar: es el fallo más común en la PAU.</div>'''),
        ('Ion común y disolución de precipitados', r'''<p>Añadir un ion del equilibrio lo desplaza hacia el sólido. Al revés, un precipitado se disuelve si se retira uno de sus iones: por ejemplo, un ácido disuelve los carbonatos (\(\mathrm{CO_3^{2-}+2H^+\to CO_2+H_2O}\)), que es lo que hace el vinagre con la cal.</p>'''),
    ],
    reel='q-t8-solubilidad', sim=('solubilidad', 'Producto de solubilidad', 'Elige la sal y las concentraciones que mezclas: el simulador calcula Q, lo compara con Ks y muestra si se forma precipitado.'),
    ejemplos=[
        dict(t='Solubilidad del AgCl', enun=r'\(K_s(\mathrm{AgCl})=1{,}8\cdot10^{-10}\). Calcula su solubilidad en mol/L y en g/L (M = 143,3 g/mol).',
             sol=r'''<p>\(s=\sqrt{1{,}8\cdot10^{-10}}=1{,}34\cdot10^{-5}\) mol/L; \(\times143{,}3=1{,}92\cdot10^{-3}\) g/L.</p><p class="sol-ok">1,34·10⁻⁵ M; 1,9 mg/L.</p>'''),
        dict(t='Fluoruro de calcio e ion común', enun=r'\(K_s(\mathrm{CaF_2})=3{,}9\cdot10^{-11}\). Calcula s en agua pura y la de AgCl en NaCl 0,1 M.',
             sol=r'''<p>\(4s^3=3{,}9\cdot10^{-11}\Rightarrow s=2{,}14\cdot10^{-4}\) M. Para AgCl con [Cl⁻] = 0,1: \(s=1{,}8\cdot10^{-10}/0{,}1=1{,}8\cdot10^{-9}\) M.</p><p class="sol-ok">CaF₂: 2,1·10⁻⁴ M. AgCl en NaCl 0,1 M: 1,8·10⁻⁹ M.</p>'''),
        dict(t='¿Precipita el PbI₂?', enun=r'Se mezclan 50 mL de Pb(NO₃)₂ 4·10⁻³ M con 50 mL de KI 8·10⁻³ M. \(K_s(\mathrm{PbI_2})=7{,}1\cdot10^{-9}\).',
             sol=r'''<p>Tras mezclar: [Pb²⁺] = 2·10⁻³, [I⁻] = 4·10⁻³. \(Q=2\cdot10^{-3}(4\cdot10^{-3})^2=3{,}2\cdot10^{-8}\).</p><p class="sol-ok">Q &gt; Ks: precipita PbI₂ (amarillo).</p>'''),
    ],
    test=[
        dict(q='Para Ag₂CrO₄, Ks en función de s es…', o=[
            ('4s³', True, '(2s)²·s.'),
            ('s²', False, 'Eso es una sal AB.'),
            ('2s²', False, 'El 2 va dentro del cuadrado.'),
            ('27s⁴', False, 'Eso es AB₃.')]),
        dict(q='Si Q &lt; Ks…', o=[
            ('No precipita', True, 'La disolución no está saturada.'),
            ('Precipita', False, 'Es al revés.'),
            ('Está saturada', False, 'Eso es Q = Ks.'),
            ('Cambia Ks', False, 'Ks solo depende de T.')]),
        dict(q='Al añadir NaCl a una disolución saturada de AgCl…', o=[
            ('Precipita más AgCl', True, 'Efecto del ion común.'),
            ('Se disuelve más AgCl', False, 'Disminuye la solubilidad.'),
            ('Aumenta Ks', False, 'Ks no cambia.'),
            ('No pasa nada', False, 'El equilibrio se desplaza.')]),
        dict(q='El vinagre disuelve la cal (CaCO₃) porque…', o=[
            ('El H⁺ retira el CO₃²⁻ como CO₂', True, 'Desplaza el equilibrio de solubilidad.'),
            ('Aumenta Ks', False, 'No.'),
            ('Es un catalizador', False, 'No.'),
            ('Aporta Ca²⁺', False, 'Eso lo haría precipitar más.')]),
    ],
    trucos=['Escribe el equilibrio antes de Ks: los coeficientes van de exponentes.', 'Al mezclar, divide por el volumen total.', 'Para comparar sales distintas, compara s, no Ks.'],
    errores=['Olvidar elevar el coeficiente: (2s)² = 4s², no 2s².', 'No diluir al mezclar.', 'Incluir el sólido en Ks.'],
    videos=[('oCxhiI9h6Js', 'Equilibrio de solubilidad y efecto del ion común', 'profesor10demates'),
            ('n0AW1wcaolE', '¿Precipitará? Equilibrios de solubilidad resueltos', 'profesor10demates')],
    mas=r'''<p>En la Sierra Minera de Cartagena-La Unión, las aguas ácidas de las minas disuelven sulfuros metálicos; al neutralizarse, los metales vuelven a precipitar como hidróxidos. Por eso la rambla del Beal arrastra lodos de colores.</p>''',
)
