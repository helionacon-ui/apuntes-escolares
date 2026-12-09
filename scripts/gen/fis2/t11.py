from svgs import *
import math


def figs():
    h, e = 6.63e-34, 1.6e-19
    W = 2.3
    P = Plot(400, 260, (0, 1.6), (-2.6, 4.2), 34).axes([0.5, 1, 1.5], [-2, 2, 4], 'f (10¹⁵ Hz)', 'Ec (eV)')
    f0 = W * e / h / 1e15
    P.curve(lambda f: h * f * 1e15 / e - W, f0, 1.6, AC, 3).curve(lambda f: h * f * 1e15 / e - W, 0, f0, AC, 1.5, dash='5 4')
    P.dot(f0, 0, C4, 5, 'f₀ (umbral)', 6, -10).label(0.2, -2.25, '−W₀', C4, 13, bold=True)
    P.label(1.15, 3.4, 'pendiente = h', AC, 13, bold=True)
    f1 = P.render('Energía cinética máxima de los fotoelectrones frente a la frecuencia: recta de pendiente h')
    b = ''
    for k, (nm, lam, c) in enumerate((('pelota de tenis a 50 m/s', '1,4·10⁻³⁴ m', MU), ('electrón a 10⁶ m/s', '7,3·10⁻¹⁰ m', AC), ('protón a 0,79c', '≈10⁻¹⁵ m', C4))):
        y = 45 + k * 60
        b += f'<rect x="10" y="{y - 25}" width="390" height="48" rx="8" fill="{c}" opacity=".12"/>' + txt(22, y + 4, nm, FG, 14, anchor='start', bold=True) + txt(390, y + 4, 'λ = ' + lam, c, 14, anchor='end', bold=True)
    f2 = svg(410, 210, b, 'Longitudes de onda de De Broglie de objetos distintos')
    return [('Efecto fotoeléctrico', f1, 'Por debajo de la frecuencia umbral no sale ningún electrón, por intensa que sea la luz. Por encima, la energía crece linealmente con la frecuencia.'),
            ('Longitud de onda de De Broglie', f2, 'La onda asociada a un objeto cotidiano es ridículamente pequeña; la de un electrón es del tamaño de un átomo y se nota en la difracción.')]


T = dict(
    n=11, id='cuantica', titulo='Física cuántica', bloque='Física moderna', saberes=['D2'],
    objetivo='Explicar la cuantización de la energía, resolver problemas de efecto fotoeléctrico, calcular longitudes de onda de De Broglie y entender el principio de incertidumbre.',
    flash=[
        'Fotón: \\(E=hf=\\frac{hc}{\\lambda}\\), \\(h=6{,}63\\cdot10^{-34}\\) J·s.',
        'Fotoeléctrico: \\(hf=W_0+E_{c,max}\\); \\(E_{c,max}=eV_0\\); umbral \\(f_0=W_0/h\\).',
        'De Broglie: \\(\\lambda=\\frac hp=\\frac h{mv}\\).',
        'Heisenberg: \\(\\Delta x\\,\\Delta p\\ge\\frac{h}{4\\pi}\\).',
        '1 eV = \\(1{,}6\\cdot10^{-19}\\) J.',
    ],
    cero=[
        'A principios del siglo XX, algunos experimentos no cuadraban con la física de siempre. Planck y Einstein propusieron que la luz se intercambia en paquetes de energía, los fotones, cada uno con energía proporcional a su frecuencia.',
        'En el efecto fotoeléctrico, la luz arranca electrones de un metal. Lo raro es que la luz roja intensa no arranca ninguno, y la ultravioleta débil sí: lo que cuenta es la energía de cada fotón, no cuántos hay.',
        'De Broglie dio la vuelta a la idea: si la luz tiene comportamiento de partícula, las partículas tienen comportamiento de onda. Los microscopios electrónicos lo aprovechan para ver virus y átomos.',
    ],
    fondo=[
        ('Cuantización y fotones', r'''<p>Planck (1900) explicó la radiación del cuerpo negro suponiendo que la energía se emite en cuantos \(E=hf\). Einstein (1905) aplicó la idea a la propia luz: los fotones.</p>'''),
        ('Efecto fotoeléctrico', r'''<div class="eqd">\[hf=W_0+E_{c,max}\qquad E_{c,max}=\frac12mv_{max}^2=e\,V_0\qquad f_0=\frac{W_0}{h}\]</div>
<p>La intensidad de la luz cambia el número de electrones (la corriente), pero no su energía máxima. \(V_0\) es el potencial de frenado.</p>
<div class="box key"><b>Idea clave</b> Pasa \(W_0\) de eV a julios multiplicando por \(1{,}6\cdot10^{-19}\) antes de mezclarlo con \(hf\).</div>'''),
        ('Dualidad onda-corpúsculo e incertidumbre', r'''<div class="eqd">\[\lambda=\frac hp\qquad\Delta x\,\Delta p\ge\frac h{4\pi}\]</div><p>Davisson y Germer comprobaron en 1927 que los electrones se difractan en un cristal. La incertidumbre no es un fallo de los aparatos: no se puede conocer a la vez con precisión total la posición y el momento.</p>
<div class="box trap"><b>Cuidado</b> Si la partícula va a más de \(0{,}1c\), usa \(p=\gamma mv\).</div>'''),
    ],
    reel='f-t11-fotoelectrico', sim=('fotoelectrico', 'Laboratorio de efecto fotoeléctrico', 'Elige el metal, la longitud de onda y la intensidad: verás si salen electrones, con qué energía y el potencial de frenado.'),
    ejemplos=[
        dict(t='Energía de un fotón', enun=r'¿Qué energía tiene un fotón de luz verde de 500 nm? Exprésala en J y en eV.',
             sol=r'''<p>\(E=\frac{6{,}63\cdot10^{-34}\cdot3\cdot10^8}{5\cdot10^{-7}}\approx3{,}98\cdot10^{-19}\) J \(=\frac{3{,}98\cdot10^{-19}}{1{,}6\cdot10^{-19}}\approx2{,}49\) eV.</p><p class="sol-ok">\(3{,}98\cdot10^{-19}\) J ≈ 2,49 eV.</p>'''),
        dict(t='Fotoeléctrico en sodio', enun=r'Sobre sodio (\(W_0=2{,}3\) eV) incide luz de 400 nm. Calcula la energía cinética máxima, la velocidad máxima, el potencial de frenado y la longitud de onda umbral.',
             sol=r'''<p>\(hf=\frac{hc}\lambda\approx4{,}97\cdot10^{-19}\) J = 3,11 eV. \(E_c=3{,}11-2{,}3\approx0{,}81\) eV \(\approx1{,}29\cdot10^{-19}\) J.</p><p>\(v=\sqrt{2E_c/m_e}\approx5{,}33\cdot10^5\) m/s; \(V_0\approx0{,}81\) V; \(\lambda_0=\frac{hc}{W_0}\approx540\) nm.</p><p class="sol-ok">0,81 eV · \(5{,}3\cdot10^5\) m/s · 0,81 V · 540 nm.</p>'''),
        dict(t='Electrón como onda', enun=r'Calcula la longitud de onda de un electrón a \(10^6\) m/s (\(m_e=9{,}1\cdot10^{-31}\) kg).',
             sol=r'''<p>\(\lambda=\frac{6{,}63\cdot10^{-34}}{9{,}1\cdot10^{-31}\cdot10^6}\).</p><p class="sol-ok">\(\lambda\approx7{,}29\cdot10^{-10}\) m, del tamaño de un átomo.</p>'''),
    ],
    test=[
        dict(q='Al aumentar la intensidad de una luz por encima del umbral…', o=[
            ('Salen más electrones con la misma energía máxima', True, 'Más fotones, cada uno igual.'),
            ('Salen electrones más rápidos', False, 'La energía depende de f.'),
            ('Cambia el umbral', False, 'Es propio del metal.'),
            ('No cambia nada', False, 'Aumenta la corriente.')]),
        dict(q='Si se duplica la velocidad de un electrón (no relativista), su λ de De Broglie…', o=[
            ('Se reduce a la mitad', True, '\\(\\lambda=h/mv\\).'),
            ('Se duplica', False, 'Es inversa.'),
            ('Se divide entre 4', False, 'Es lineal en v.'),
            ('No cambia', False, 'Depende de v.')]),
        dict(q='¿Qué afirmación es cierta?', o=[
            ('Los fotones de UV tienen más energía que los de luz roja', True, 'Mayor frecuencia.'),
            ('Todos los fotones tienen la misma energía', False, 'Depende de f.'),
            ('La luz roja intensa arranca electrones de cualquier metal', False, 'Solo si \\(hf&gt;W_0\\).'),
            ('Los fotones tienen masa en reposo', False, 'No la tienen.')]),
        dict(q='El principio de incertidumbre dice que…', o=[
            ('No se pueden conocer a la vez con precisión total posición y momento', True, '\\(\\Delta x\\Delta p\\ge h/4\\pi\\).'),
            ('Los aparatos siempre tienen errores', False, 'Es una propiedad de la naturaleza.'),
            ('La energía no se conserva', False, 'Sí se conserva.'),
            ('Los electrones no existen', False, 'No.')]),
    ],
    trucos=['Recuerda \\(hc\\approx1240\\) eV·nm: \\(E(\\mathrm{eV})=1240/\\lambda(\\mathrm{nm})\\).', 'Comprueba primero si \\(hf&gt;W_0\\): si no, no hay efecto.', 'Para \\(V_0\\) en voltios, basta con \\(E_c\\) en eV.'],
    errores=['Mezclar eV y J.', 'Pensar que más intensidad da más energía por electrón.', 'Usar la masa del protón para un electrón (o al revés).'],
    videos=[('d5JO4qfHAOY', 'Física cuántica 2 · Efecto fotoeléctrico', 'AntonioProfe'),
            ('jPygQmhzsgQ', 'Resumen de efecto fotoeléctrico y De Broglie en 10 minutos', 'Estudia con Eleni')],
    mas=r'''<p>Las placas solares, los sensores de las cámaras del móvil y las puertas automáticas con célula fotoeléctrica se basan en el efecto que le valió a Einstein el Premio Nobel en 1921 (no por la relatividad).</p>''',
)
