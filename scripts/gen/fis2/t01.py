from svgs import *
import math


def figs():
    b = arrow_defs()
    b += f'<circle cx="80" cy="130" r="42" fill="{AC}" opacity=".25" stroke="{AC}"/>' + txt(80, 135, 'Tierra', FG, 14, bold=True)
    b += f'<circle cx="355" cy="130" r="14" fill="{C3}" opacity=".35" stroke="{C3}"/>' + txt(355, 165, 'Luna', FG, 13, bold=True)
    x0 = 80 + 0.9 * (355 - 80)
    b += f'<circle cx="{x0:.1f}" cy="130" r="5" fill="{C6}"/>' + txt(x0, 105, 'g = 0', C6, 14, bold=True)
    for x in (170, 240):
        b += line(x, 130, x - 40 + (x - 170) * .2, 130, C4, 3, arrow=True)
    b += line(80, 205, x0, 205, MU, 1.5, '4 3') + txt((80 + x0) / 2, 225, 'x ≈ 0,9 d', MU, 13)
    b += txt(205, 30, 'Entre dos masas hay un punto donde los campos se anulan', FG, 14, bold=True)
    f1 = svg(410, 240, b, 'Campo gravitatorio entre la Tierra y la Luna con el punto de campo nulo cerca de la Luna')
    P = Plot(400, 260, (0, 6), (0, 11), 34).axes([1, 2, 3, 4, 5], [2, 4, 6, 8, 10], 'r / R_T', 'g (m/s²)')
    P.curve(lambda r: 9.77 / r ** 2 if r >= 1 else 9.77 * r, 0, 6, AC, 3)
    P.dot(1, 9.77, C4, 5, 'superficie: 9,8', 8, -8).dot(400 / 6400 + 1, 9.77 / (1 + 400 / 6400) ** 2, C6, 5, 'EEI: 8,7', 8, 14)
    f2 = P.render('Intensidad del campo gravitatorio terrestre en función de la distancia al centro')
    return [('Punto de campo nulo', f1, 'Como la Tierra tiene 81 veces más masa, el punto donde se anulan los campos está muy cerca de la Luna.'),
            ('g disminuye con la distancia', f2, 'Fuera de la Tierra, \\(g\\) cae con el cuadrado de la distancia al centro; a la altura de la Estación Espacial sigue siendo casi el 90 %.')]


T = dict(
    n=1, id='gravitacion', titulo='Gravitación universal y campo gravitatorio', bloque='Campo gravitatorio', saberes=['A1', 'A2'],
    objetivo='Calcular fuerzas y campos gravitatorios de una o varias masas usando vectores, aplicar las leyes de Kepler y explicar por qué el momento angular de un planeta se conserva.',
    flash=[
        'Newton: \\(F=G\\dfrac{Mm}{r^2}\\), siempre atractiva, \\(G=6{,}67\\cdot10^{-11}\\ \\mathrm{N\\,m^2/kg^2}\\).',
        'Campo: \\(\\vec g=-G\\dfrac{M}{r^2}\\vec u_r\\); \\(\\vec F=m\\vec g\\).',
        'Varias masas: suma <b>vectorial</b> de los campos (principio de superposición).',
        'Kepler: órbitas elípticas, áreas iguales en tiempos iguales, \\(T^2\\propto r^3\\).',
        'Fuerza central ⇒ \\(\\vec L=\\vec r\\times m\\vec v\\) constante ⇒ \\(r_Pv_P=r_Av_A\\).',
    ],
    cero=[
        'Todo lo que tiene masa atrae a todo lo demás. La fuerza es diminuta entre dos personas, pero enorme entre la Tierra y la Luna, porque depende del producto de las masas.',
        'En lugar de pensar en fuerzas entre parejas, la física usa el campo: la Tierra «modifica» el espacio a su alrededor y cualquier masa que llegue allí siente una fuerza. El campo \\(g\\) es la fuerza por cada kilogramo.',
        'Kepler descubrió, mirando datos de Marte, tres reglas de los planetas. Newton demostró que salen de su ley de gravitación. Con ellas se calcula el año de cualquier planeta sabiendo su distancia al Sol.',
    ],
    fondo=[
        ('Ley de gravitación universal', r'''<div class="eqd">\[\vec F_{12}=-G\frac{m_1m_2}{r^2}\vec u_r\]</div><p>\(\vec u_r\) va de la masa que atrae a la atraída; el signo menos indica atracción. Las fuerzas entre dos cuerpos son iguales y opuestas (acción y reacción).</p>'''),
        ('Intensidad del campo gravitatorio', r'''<div class="eqd">\[\vec g=\frac{\vec F}{m}=-G\frac{M}{r^2}\vec u_r\qquad g_0=G\frac{M_T}{R_T^2}\approx9{,}8\ \mathrm{m/s^2}\]</div>
<p>A una altura \(h\): \(g=g_0\left(\frac{R_T}{R_T+h}\right)^2\). Con varias masas se dibuja cada vector y se suman por componentes.</p>
<div class="box key"><b>Idea clave</b> El punto de campo nulo entre dos masas cumple \(\frac{M_1}{x^2}=\frac{M_2}{(d-x)^2}\Rightarrow x=\frac{d}{1+\sqrt{M_2/M_1}}\), medido desde \(M_1\).</div>'''),
        ('Leyes de Kepler y momento angular', r'''<ol><li>Los planetas describen elipses con el Sol en un foco.</li><li>El radio vector barre áreas iguales en tiempos iguales: el planeta va más rápido en el perihelio.</li><li>\(T^2=\frac{4\pi^2}{GM}r^3\): \(\frac{T^2}{r^3}\) es igual para todos los planetas del Sol.</li></ol>
<p>La fuerza gravitatoria es <b>central</b> (apunta al Sol), así que no produce momento y \(\vec L=\vec r\times m\vec v\) se conserva. En perihelio y afelio \(\vec r\perp\vec v\): \(r_Pv_P=r_Av_A\).</p>
<div class="box trap"><b>Cuidado</b> En \(T^2\propto r^3\), \(r\) es la distancia al <b>centro</b> del astro (o el semieje mayor), no la altura sobre la superficie.</div>'''),
    ],
    reel='f-t1-gravedad', sim=('gravcampo', 'Campo de dos masas', 'Mueve el punto entre la Tierra y la Luna (o cambia las masas): verás los dos campos, su suma y dónde se anula.'),
    ejemplos=[
        dict(t='Tierra y Luna', enun=r'Calcula la fuerza con que se atraen la Tierra (\(6\cdot10^{24}\) kg) y la Luna (\(7{,}35\cdot10^{22}\) kg), separadas \(3{,}84\cdot10^8\) m.',
             sol=r'''<p>\(F=6{,}67\cdot10^{-11}\cdot\frac{6\cdot10^{24}\cdot7{,}35\cdot10^{22}}{(3{,}84\cdot10^8)^2}\).</p><p class="sol-ok">\(F\approx1{,}99\cdot10^{20}\) N.</p>'''),
        dict(t='g en la Estación Espacial', enun=r'La Estación Espacial Internacional orbita a 400 km de altura. ¿Cuánto vale allí \(g\)? (\(M_T=6\cdot10^{24}\) kg, \(R_T=6400\) km)',
             sol=r'''<p>\(r=6{,}8\cdot10^6\) m. \(g=\frac{GM_T}{r^2}=\frac{6{,}67\cdot10^{-11}\cdot6\cdot10^{24}}{(6{,}8\cdot10^6)^2}\).</p><p class="sol-ok">\(g\approx8{,}65\ \mathrm{m/s^2}\): los astronautas «flotan» porque caen continuamente, no porque no haya gravedad.</p>'''),
        dict(t='Punto de campo nulo y Kepler', enun=r'a) ¿A qué distancia de la Tierra se anula el campo de la Tierra y la Luna? b) Marte está a 1,52 UA del Sol. ¿Cuánto dura su año?',
             sol=r'''<p>a) \(x=\frac{d}{1+\sqrt{M_L/M_T}}=\frac{3{,}84\cdot10^8}{1+\sqrt{0{,}01225}}=\frac{3{,}84\cdot10^8}{1{,}1107}\approx3{,}46\cdot10^8\) m (el 90 % del camino).</p>
<p>b) Comparando con la Tierra (1 UA, 1 año): \(T=1{,}52^{3/2}\approx1{,}87\) años.</p><p class="sol-ok">\(3{,}46\cdot10^8\) m · 1,87 años.</p>'''),
    ],
    test=[
        dict(q='Si se duplica la distancia entre dos masas, la fuerza…', o=[
            ('Se divide entre 4', True, 'Depende de \\(1/r^2\\).'),
            ('Se divide entre 2', False, 'La dependencia es con el cuadrado.'),
            ('Se duplica', False, 'Disminuye con la distancia.'),
            ('No cambia', False, 'Sí depende de la distancia.')]),
        dict(q='¿Por qué se conserva el momento angular de un planeta?', o=[
            ('Porque la fuerza gravitatoria es central', True, 'Una fuerza paralela a \\(\\vec r\\) no hace momento.'),
            ('Porque la órbita es circular', False, 'También se conserva en elipses.'),
            ('Porque la energía se conserva', False, 'Son leyes distintas.'),
            ('Porque la velocidad es constante', False, 'En una elipse la velocidad cambia.')]),
        dict(q='Un planeta está 4 veces más lejos del Sol que otro. Su periodo es…', o=[
            ('8 veces mayor', True, '\\(T\\propto r^{3/2}\\): \\(4^{3/2}=8\\).'),
            ('4 veces mayor', False, 'No es proporcional a r.'),
            ('16 veces mayor', False, 'Eso sería \\(r^2\\).'),
            ('64 veces mayor', False, 'Eso es \\(T^2\\).')]),
        dict(q='En el perihelio un planeta va…', o=[
            ('Más rápido que en el afelio', True, '\\(r_Pv_P=r_Av_A\\) con \\(r_P&lt;r_A\\).'),
            ('Más despacio', False, 'Al revés.'),
            ('Igual de rápido', False, 'Solo en una órbita circular.'),
            ('Parado', False, 'Nunca se para.')]),
    ],
    trucos=['Dibuja siempre los vectores antes de sumar campos: muchas veces la simetría anula componentes.', 'Trabaja en metros: los km son la fuente de errores n.º 1.', 'Para Kepler entre planetas del mismo sistema usa proporciones y no necesitas G ni M.'],
    errores=['Usar la altura en vez de la distancia al centro.', 'Sumar módulos de campos que no tienen la misma dirección.', 'Olvidar elevar al cuadrado la distancia.'],
    videos=[('CbqVhtj1Tz8', 'Campo gravitatorio 1 · Física 2.º Bachillerato', 'AntonioProfe'),
            ('C7euGXc55dc', 'Campo gravitatorio: lo que cae en Selectividad en 13 minutos', 'seletube')],
    mas=r'''<p>Henry Cavendish midió \(G\) en 1798 con una balanza de torsión en el sótano de su casa, y con ello «pesó la Tierra». Hoy los satélites GRACE miden variaciones diminutas de \(g\) para vigilar el agua de los acuíferos y el hielo de los polos.</p>''',
)
