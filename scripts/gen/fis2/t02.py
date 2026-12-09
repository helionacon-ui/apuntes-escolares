from svgs import *
import math


def figs():
    P = Plot(400, 270, (0, 8), (-1.1, 0.6), 34).axes([1, 2, 4, 6, 8], [-1, -0.5, 0.5], 'r / R', 'energía')
    P.curve(lambda r: -1 / r, 1, 8, AC, 3).curve(lambda r: -1 / (2 * r), 1, 8, C6, 2.5).curve(lambda r: 1 / (2 * r), 1, 8, C4, 2.5, dash='6 4')
    P.label(2.3, 0.36, 'Ec = GMm/2r', C4, 13, 'start', True).label(1.6, -0.2, 'E = −GMm/2r', C6, 13, 'start', True).label(1.35, -0.85, 'Ep = −GMm/r', AC, 13, 'start', True)
    f1 = P.render('Energías de un satélite en órbita circular en función del radio')
    b = arrow_defs() + f'<circle cx="150" cy="130" r="40" fill="{AC}" opacity=".25" stroke="{AC}"/>' + txt(150, 135, 'Tierra', FG, 13, bold=True)
    b += f'<circle cx="150" cy="130" r="80" fill="none" stroke="{C6}" stroke-width="2"/><ellipse cx="200" cy="130" rx="130" ry="95" fill="none" stroke="{C4}" stroke-width="2" stroke-dasharray="6 4"/>'
    b += line(230, 130, 230, 75, C6, 3, arrow=True) + txt(245, 95, 'v₀', C6, 14, bold=True, anchor='start')
    b += txt(340, 40, 'v > v₀: elipse', C4, 13, bold=True) + txt(340, 60, 'v ≥ √2·v₀: escapa', C3, 13, bold=True)
    b += line(330, 130, 400, 110, C3, 2.5, '5 4', True)
    f2 = svg(410, 260, b, 'Órbita circular, elíptica y trayectoria de escape según la velocidad')
    return [('Energías de una órbita', f1, 'En una órbita circular \\(E_c=-\\frac12E_p\\) y la energía total es negativa: el satélite está «ligado».'),
            ('Circular, elíptica o escape', f2, 'Con la velocidad orbital la órbita es circular; con algo más, elíptica; con \\(\\sqrt2\\) veces, el satélite escapa.')]


T = dict(
    n=2, id='satelites', titulo='Energía gravitatoria, satélites y velocidad de escape', bloque='Campo gravitatorio', saberes=['A3', 'A4', 'A2'],
    objetivo='Usar el potencial y la energía potencial gravitatoria, aplicar la conservación de la energía mecánica y calcular velocidad orbital, periodo, energía de órbita y velocidad de escape.',
    flash=[
        'Energía potencial: \\(E_p=-G\\frac{Mm}{r}\\) (cero en el infinito). Potencial: \\(V=-G\\frac{M}{r}\\).',
        'Órbita circular: \\(v_o=\\sqrt{\\frac{GM}{r}}\\), \\(T=2\\pi\\sqrt{\\frac{r^3}{GM}}\\).',
        'Energía de la órbita: \\(E=-\\frac{GMm}{2r}\\).',
        'Escape: \\(v_e=\\sqrt{\\frac{2GM}{R}}\\) (11,2 km/s en la Tierra).',
        'El campo gravitatorio es conservativo: \\(W=-\\Delta E_p\\).',
    ],
    cero=[
        'Lanzar un objeto hacia arriba es «subir una cuesta de energía»: gana energía potencial y pierde cinética. Si lo lanzas suficientemente rápido, nunca vuelve: es la velocidad de escape.',
        'Un satélite está cayendo todo el rato hacia la Tierra, pero va tan deprisa en horizontal que la superficie «se curva» por debajo y nunca llega a tocarla. Esa velocidad depende solo de la distancia al centro de la Tierra, no de la masa del satélite.',
        'Los satélites de comunicaciones y de televisión están en órbita geoestacionaria: tardan justo un día en dar la vuelta y parecen quietos sobre el ecuador.',
    ],
    fondo=[
        ('Energía potencial y potencial', r'''<div class="eqd">\[E_p=-G\frac{Mm}{r}\qquad V=\frac{E_p}{m}=-G\frac{M}{r}\qquad W_{A\to B}=-\Delta E_p=m(V_A-V_B)\]</div><p>Es negativa porque se toma cero en el infinito: hace falta aportar energía para separar las masas. Cerca de la superficie se recupera \(\Delta E_p\approx mgh\).</p>'''),
        ('Satélites en órbita circular', r'''<p>La gravedad hace de fuerza centrípeta: \(G\frac{Mm}{r^2}=m\frac{v^2}{r}\Rightarrow v_o=\sqrt{\frac{GM}{r}}\).</p>
<div class="eqd">\[T=\frac{2\pi r}{v_o}=2\pi\sqrt{\frac{r^3}{GM}}\qquad E=E_c+E_p=\frac{GMm}{2r}-\frac{GMm}{r}=-\frac{GMm}{2r}\]</div>
<div class="box key"><b>Idea clave</b> Para subir un satélite de una órbita a otra más alta hay que <b>darle</b> energía, \(\Delta E=\frac{GMm}{2}\left(\frac1{r_1}-\frac1{r_2}\right)\), aunque en la nueva órbita vaya más despacio.</div>'''),
        ('Velocidad de escape y de lanzamiento', r'''<p>Para escapar, la energía total debe ser al menos cero: \(\frac12mv_e^2-\frac{GMm}{R}=0\Rightarrow v_e=\sqrt{\frac{2GM}{R}}\).</p>
<p>Para poner un satélite en órbita desde la superficie (sin rotación terrestre): \(\frac12mv^2-\frac{GMm}{R}=-\frac{GMm}{2r}\).</p>
<div class="box trap"><b>Cuidado</b> Ninguna de estas velocidades depende de la masa del objeto lanzado; la energía necesaria sí.</div>'''),
    ],
    reel='f-t2-satelites', sim=('orbita', 'Pon un satélite en órbita', 'Elige la altura y la masa del satélite: verás su velocidad, su periodo, su energía y si la órbita es geoestacionaria.'),
    ejemplos=[
        dict(t='Velocidad de escape', enun=r'Calcula la velocidad de escape desde la superficie terrestre (\(M_T=6\cdot10^{24}\) kg, \(R_T=6400\) km).',
             sol=r'''<p>\(v_e=\sqrt{\frac{2\cdot6{,}67\cdot10^{-11}\cdot6\cdot10^{24}}{6{,}4\cdot10^6}}\).</p><p class="sol-ok">\(v_e\approx1{,}12\cdot10^4\) m/s = 11,2 km/s.</p>'''),
        dict(t='Satélite a 400 km', enun=r'Un satélite de 1000 kg orbita a 400 km de altura. Calcula su velocidad, su periodo y su energía mecánica.',
             sol=r'''<p>\(r=6{,}8\cdot10^6\) m. \(v=\sqrt{\frac{GM}{r}}\approx7{,}67\cdot10^3\) m/s. \(T=\frac{2\pi r}{v}\approx5{,}57\cdot10^3\) s ≈ 93 min.</p><p>\(E=-\frac{GMm}{2r}\approx-2{,}94\cdot10^{10}\) J.</p><p class="sol-ok">7,67 km/s · 93 min · \(-2{,}94\cdot10^{10}\) J.</p>'''),
        dict(t='Órbita geoestacionaria', enun=r'¿A qué altura debe estar un satélite para dar una vuelta cada 24 h?',
             sol=r'''<p>\(r=\sqrt[3]{\frac{GMT^2}{4\pi^2}}=\sqrt[3]{\frac{6{,}67\cdot10^{-11}\cdot6\cdot10^{24}\cdot86400^2}{4\pi^2}}\approx4{,}23\cdot10^7\) m.</p><p class="sol-ok">\(h=r-R_T\approx3{,}59\cdot10^7\) m ≈ 35 900 km.</p>'''),
    ],
    test=[
        dict(q='Si un satélite pasa a una órbita más alta, su velocidad…', o=[
            ('Disminuye', True, '\\(v=\\sqrt{GM/r}\\).'),
            ('Aumenta', False, 'Al revés.'),
            ('No cambia', False, 'Depende de r.'),
            ('Depende de su masa', False, 'No depende de la masa del satélite.')]),
        dict(q='La energía mecánica de un satélite en órbita circular es…', o=[
            ('Negativa', True, '\\(-GMm/2r\\): está ligado.'),
            ('Positiva', False, 'Entonces escaparía.'),
            ('Cero', False, 'Ese es el caso límite de escape.'),
            ('Igual a su energía cinética', False, 'Es menos la cinética.')]),
        dict(q='La velocidad de escape de un planeta con el doble de masa e igual radio es…', o=[
            ('\\(\\sqrt2\\) veces mayor', True, '\\(v_e\\propto\\sqrt M\\).'),
            ('El doble', False, 'Va con la raíz.'),
            ('La mitad', False, 'Aumenta con la masa.'),
            ('Igual', False, 'Depende de M.')]),
        dict(q='El trabajo del campo gravitatorio cuando un cuerpo sube es…', o=[
            ('Negativo', True, 'El campo apunta hacia abajo y el desplazamiento hacia arriba.'),
            ('Positivo', False, 'Lo sería al bajar.'),
            ('Cero', False, 'Solo en una trayectoria cerrada o equipotencial.'),
            ('Depende del camino', False, 'El campo es conservativo.')]),
    ],
    trucos=['Escribe siempre «gravedad = fuerza centrípeta» como primer paso en satélites.', 'Usa \\(GM=g_0R^2\\) si te dan \\(g_0\\) en vez de la masa.', 'Comprueba el orden de magnitud: órbitas bajas, unos 7–8 km/s y 90 minutos.'],
    errores=['Usar \\(mgh\\) lejos de la superficie.', 'Olvidar el signo negativo de la energía potencial.', 'Confundir velocidad orbital y de escape (difieren en \\(\\sqrt2\\)).'],
    videos=[('Fp-36bNAxro', 'Campo gravitatorio 5 · Movimiento de planetas y satélites', 'AntonioProfe'),
            ('L5S6LkXgmTo', 'Velocidad de escape y órbitas elípticas, con ejercicios', 'SAME WAVE ACADEMY')],
    mas=r'''<p>El telescopio James Webb no orbita la Tierra sino el Sol, en el punto de Lagrange L2, a 1,5 millones de km: allí la atracción de la Tierra y el Sol juntas le permite girar al mismo ritmo que la Tierra. Este problema salió en la PAU de Murcia de 2025.</p>''',
)
