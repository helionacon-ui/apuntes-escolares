from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 250, (0, 0.22), (0, 45), pad=40)
    P.axes(xt=[0.05, 0.1, 0.15, 0.2], yt=[10, 20, 30, 40], xl='Δx (m)', yl='F (N)')
    P.curve(lambda x: 200 * x, 0, 0.2, c=AC)
    P.curve(lambda x: 100 * x, 0, 0.2, c=C2, dash=True)
    P.label(0.2, 42, 'k = 200 N/m', AC, 12.5, 'end'); P.label(0.2, 22, 'k = 100 N/m', C2, 12.5, 'end')
    P.dot(0.098, 19.6, C4, 4, '2 kg colgados', -96, -12)
    f1 = P.render('Ley de Hooke: la fuerza es proporcional al alargamiento')
    rows = [('Gravitación', 'F = G·M·m / r² ; G = 6,67·10⁻¹¹ N·m²/kg²', AC), ('g en un planeta', 'g = G·M / R² (Tierra 9,8; Marte 3,7 m/s²)', C2), ('Dinámica circular', 'ΣFₙ = m·v²/R', C3),
            ('Hooke', 'F = −k·Δx', C4), ('Momento de una fuerza', 'M = F·d', C5), ('Equilibrio', 'ΣF = 0 y ΣM = 0', C6)]
    f2 = tabla(rows, x2=170, size=12.5, label='Fuerzas a distancia, elásticas y equilibrio')
    return [('Ley de Hooke', f1, 'La pendiente es la constante elástica: el muelle rígido se estira menos.'),
            ('Fórmulas clave', f2, 'La fuerza centrípeta no es una fuerza nueva: es la resultante hacia el centro.')]


T = dict(
    n=10, id='fuerzas', titulo='Dinámica circular, muelles, gravitación y equilibrio', bloque='Física', saberes=['E1', 'E2'],
    objetivo='Aplicar la dinámica al movimiento circular, usar la ley de Hooke, la ley de gravitación universal para calcular pesos y órbitas, y las condiciones de equilibrio de un sólido rígido.',
    flash=[
        'En una curva, la resultante hacia el centro es m·v²/R.',
        'Hooke: F = k·Δx (dentro del límite elástico).',
        'Gravitación: F = GMm/r²; g = GM/R².',
        'Satélite en órbita circular: v = √(GM/r).',
        'Equilibrio del sólido: ΣF = 0 y ΣM = 0 (palanca: F₁d₁ = F₂d₂).',
    ],
    cero=[
        'Para girar hace falta una fuerza hacia el centro: si se acaba, sales por la tangente.',
        'Un muelle se estira el doble si tiras con el doble de fuerza.',
        'La misma fuerza que hace caer una manzana mantiene la Luna en órbita.',
    ],
    fondo=[
        ('Dinámica del movimiento circular', r'''<p>Un cuerpo que gira necesita una resultante hacia el centro, \(\sum F_n=m\frac{v^2}{R}\). En una curva plana, la pone el rozamiento: \(\mu mg=m\frac{v^2}{R}\Rightarrow v_{\max}=\sqrt{\mu gR}\). En una curva de 50 m de radio con \(\mu=0{,}6\), \(v_{\max}=17{,}1\) m/s (62 km/h). Las curvas con peralte permiten ir más rápido. En una noria o un rizo, la normal cambia según la posición.</p>'''),
        ('Fuerzas elásticas', r'''<p>Un muelle ejerce \(F=-k\,\Delta x\), opuesta a la deformación (ley de Hooke). Si se cuelgan 2 kg de un muelle de \(k=200\) N/m, se alarga \(\Delta x=\frac{mg}{k}=0{,}098\) m. Los dinamómetros se basan en esta ley. Por encima del límite elástico, el material se deforma de forma permanente.</p>'''),
        ('Gravitación universal', r'''<p>Newton: dos masas se atraen con \(F=G\frac{Mm}{r^2}\). En la superficie de la Tierra (\(M=5{,}97\cdot10^{24}\) kg, \(R=6{,}37\cdot10^6\) m), \(g=\frac{GM}{R^2}=9{,}8\) m/s². En Marte, 3,7 m/s². Para una órbita circular, la gravedad hace de fuerza centrípeta: \(v=\sqrt{\frac{GM}{r}}\). La Estación Espacial, a unos 400 km, va a 7,7 km/s y da una vuelta en unos 92 minutos.</p>'''),
        ('Equilibrio y momento de una fuerza', r'''<p>El <b>momento</b> de una fuerza respecto a un punto mide su capacidad de hacer girar: \(M=F\cdot d\), con \(d\) la distancia perpendicular. Un sólido está en equilibrio si \(\sum\vec F=0\) y \(\sum M=0\). Así funcionan palancas, balancines y grúas, como las del puerto de Cartagena: el contrapeso equilibra el momento de la carga.</p>
<div class="box trap"><b>Cuidado</b> No dibujes una «fuerza centrífuga» en un diagrama desde fuera: la única fuerza neta es hacia el centro.</div>'''),
    ],
    reel='f1-t10-fuerzas', sim=('muelle', 'Muelle y gravedad', 'Cuelga masas de un muelle y cambia la constante k o el planeta: verás cuánto se alarga y la recta F-Δx.'),
    ejemplos=[
        dict(t='Curva plana', enun='¿A qué velocidad máxima puede tomar un coche una curva de 50 m de radio si μ = 0,6?',
             sol=r'''<p>\(v=\sqrt{0{,}6\cdot9{,}8\cdot50}\).</p><p class="sol-ok">17,1 m/s ≈ 62 km/h.</p>'''),
        dict(t='Gravedad en Marte', enun='Marte tiene M = 6,42·10²³ kg y R = 3390 km. Calcula g y el peso de una persona de 60 kg.',
             sol=r'''<p>\(g=\frac{6{,}67\cdot10^{-11}\cdot6{,}42\cdot10^{23}}{(3{,}39\cdot10^6)^2}=3{,}73\) m/s².</p><p class="sol-ok">g ≈ 3,7 m/s²; peso ≈ 224 N (en la Tierra, 588 N).</p>'''),
        dict(t='Palanca', enun='Un balancín de 4 m apoyado en su centro: un niño de 30 kg se sienta en un extremo. ¿Dónde debe sentarse su hermano de 40 kg?',
             sol=r'''<p>\(30\cdot2=40\cdot d\).</p><p class="sol-ok">A 1,5 m del centro, al otro lado.</p>'''),
    ],
    test=[
        dict(q='Si la distancia entre dos masas se duplica, la fuerza gravitatoria…', o=[('se divide entre 4', True, 'Inversa del cuadrado.'), ('se divide entre 2', False, 'No.'), ('se duplica', False, 'No.'), ('no cambia', False, 'No.')]),
        dict(q='Un muelle de k = 100 N/m se estira 0,05 m. La fuerza es…', o=[('5 N', True, '100·0,05.'), ('2000 N', False, 'No.'), ('0,5 N', False, 'No.'), ('50 N', False, 'No.')]),
        dict(q='En una curva plana, la fuerza centrípeta la proporciona…', o=[('el rozamiento de las ruedas', True, 'Sin él, sigue recto.'), ('la fuerza centrífuga', False, 'No es una fuerza real desde fuera.'), ('el peso', False, 'Es vertical.'), ('la normal', False, 'Es vertical en curva plana.')]),
        dict(q='Para que una barra esté en equilibrio hace falta…', o=[('ΣF = 0 y ΣM = 0', True, 'Ni traslación ni rotación.'), ('solo ΣF = 0', False, 'Podría girar.'), ('solo ΣM = 0', False, 'Podría desplazarse.'), ('masa pequeña', False, 'No.')]),
    ],
    trucos=['En circular, eje normal hacia el centro.', 'Para g en otra altura: g = g₀(R/r)².', 'En equilibrio, toma momentos respecto al punto donde hay más fuerzas desconocidas.'],
    errores=['Usar la altura en lugar de la distancia al centro de la Tierra.', 'Añadir una fuerza centrífuga.', 'Olvidar pasar km a m.'],
    videos=[('CbqVhtj1Tz8', 'Campo gravitatorio: introducción', 'AntonioProfe')],
    mas=r'''<p>Kepler describió las órbitas antes de Newton. Comprueba con \(v=\sqrt{GM/r}\) que \(T^2\) es proporcional a \(r^3\) (tercera ley de Kepler).</p>''',
)
