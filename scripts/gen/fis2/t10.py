from svgs import *
import math


def figs():
    P = Plot(400, 260, (0, 1), (0, 8), 34).axes([0.2, 0.4, 0.6, 0.8, 1], [1, 2, 4, 6, 8], 'v / c', 'γ')
    P.curve(lambda b: 1 / math.sqrt(1 - b * b) if b < .992 else 8, 0, 0.992, AC, 3)
    P.dot(0.6, 1.25, C4, 5, 'γ(0,6c) = 1,25', -110, -10).dot(0.99, 7.09, C6, 5, 'γ(0,99c) ≈ 7,1', -112, 0)
    f1 = P.render('El factor de Lorentz gamma crece sin límite al acercarse la velocidad a la de la luz')
    b = arrow_defs()
    b += f'<rect x="20" y="40" width="370" height="40" rx="8" fill="{AC}" opacity=".18" stroke="{AC}"/>' + txt(205, 66, 'nave en reposo: 100 m', FG, 14, bold=True)
    b += f'<rect x="20" y="130" width="222" height="40" rx="8" fill="{C4}" opacity=".22" stroke="{C4}"/>' + txt(131, 156, 'a 0,8c: 60 m', FG, 14, bold=True)
    b += line(260, 150, 330, 150, C4, 3, arrow=True) + txt(205, 215, 'Solo se contrae la longitud en la dirección del movimiento', MU, 13)
    f2 = svg(410, 230, b, 'Contracción de la longitud de una nave a 0,8 veces la velocidad de la luz')
    return [('Factor de Lorentz', f1, 'A velocidades cotidianas \\(\\gamma\\approx1\\) y la física de Newton funciona. Cerca de \\(c\\), \\(\\gamma\\) se dispara.'),
            ('Contracción de la longitud', f2, 'Para un observador que ve pasar la nave, mide \\(L=L_0/\\gamma\\).')]


T = dict(
    n=10, id='relatividad', titulo='Relatividad especial', bloque='Física moderna', saberes=['D1'],
    objetivo='Enunciar los postulados de Einstein, calcular dilataciones del tiempo y contracciones de longitud, y usar la equivalencia masa-energía y la energía cinética relativista.',
    flash=[
        'Postulados: las leyes son iguales en todos los sistemas inerciales; \\(c\\) es igual para todos.',
        '\\(\\gamma=\\frac{1}{\\sqrt{1-v^2/c^2}}\\ge1\\).',
        'Tiempo: \\(\\Delta t=\\gamma\\Delta t_0\\) (\\(t_0\\): tiempo propio). Longitud: \\(L=L_0/\\gamma\\).',
        'Energía: \\(E=\\gamma mc^2\\); en reposo \\(E_0=mc^2\\); cinética \\(E_c=(\\gamma-1)mc^2\\).',
        'Nada con masa alcanza \\(c\\).',
    ],
    cero=[
        'Einstein se preguntó qué vería si viajara junto a un rayo de luz. Su respuesta: la luz siempre va a la misma velocidad, te muevas como te muevas. Para que eso sea posible, el tiempo y el espacio no pueden ser iguales para todos.',
        'Un reloj que se mueve muy deprisa marca el tiempo más despacio, y una regla en movimiento se acorta. No es una ilusión: se mide en partículas de los aceleradores y en los satélites GPS.',
        'La famosa \\(E=mc^2\\) dice que la masa es una forma de energía, muchísima energía: un gramo de materia equivale a la energía de una gran central eléctrica durante un día entero.',
    ],
    fondo=[
        ('Postulados y factor de Lorentz', r'''<p>1) Las leyes de la física son las mismas en todos los sistemas inerciales. 2) La velocidad de la luz en el vacío es la misma para todos los observadores.</p>
<div class="eqd">\[\gamma=\frac{1}{\sqrt{1-\frac{v^2}{c^2}}}\]</div>'''),
        ('Dilatación del tiempo y contracción de la longitud', r'''<div class="eqd">\[\Delta t=\gamma\,\Delta t_0\qquad L=\frac{L_0}{\gamma}\]</div><p>\(\Delta t_0\) es el <b>tiempo propio</b>, medido por un reloj en reposo respecto al suceso; \(L_0\) es la <b>longitud propia</b>, medida en reposo respecto al objeto.</p>
<div class="box trap"><b>Cuidado</b> Identifica bien quién mide el tiempo propio: es el que ve los dos sucesos en el mismo lugar.</div>'''),
        ('Masa y energía', r'''<div class="eqd">\[E=\gamma mc^2\qquad E_0=mc^2\qquad E_c=(\gamma-1)mc^2\qquad p=\gamma mv\]</div><p>Para \(v\ll c\), \(E_c\approx\frac12mv^2\). En las reacciones nucleares, la masa que «desaparece» se convierte en energía: \(\Delta E=\Delta m\,c^2\).</p>
<div class="box key"><b>Idea clave</b> Si \(v&gt;0{,}1c\), usa las fórmulas relativistas; la clásica da errores de más del 1 %.</div>'''),
    ],
    reel='f-t10-relatividad', sim=('relatividad', 'Viaje a velocidades relativistas', 'Elige la velocidad de la nave: verás γ, cuánto tiempo pasa dentro y fuera, cuánto se acorta y su energía.'),
    ejemplos=[
        dict(t='Muones', enun=r'Los muones creados en la alta atmósfera viven \(2{,}2\ \mu\)s en reposo y viajan a \(0{,}99c\). ¿Cuánto viven medidos desde el suelo y qué distancia recorren?',
             sol=r'''<p>\(\gamma=\frac1{\sqrt{1-0{,}99^2}}\approx7{,}09\). \(\Delta t=7{,}09\cdot2{,}2\approx15{,}6\ \mu\)s. \(d=0{,}99\cdot3\cdot10^8\cdot15{,}6\cdot10^{-6}\approx4{,}63\) km.</p><p class="sol-ok">15,6 μs y unos 4,6 km: por eso llegan al suelo (sin relatividad recorrerían solo 650 m).</p>'''),
        dict(t='Nave que se acorta', enun=r'Una nave de 100 m pasa ante nosotros a \(0{,}8c\). ¿Cuánto mide para nosotros?',
             sol=r'''<p>\(\gamma=\frac1{\sqrt{1-0{,}64}}=\frac1{0{,}6}\). \(L=100\cdot0{,}6\).</p><p class="sol-ok">60 m.</p>'''),
        dict(t='Energía de un protón', enun=r'Calcula la energía cinética de un protón a \(0{,}6c\) (\(m_p=1{,}67\cdot10^{-27}\) kg) y compárala con la fórmula clásica.',
             sol=r'''<p>\(\gamma=1{,}25\). \(E_c=0{,}25\cdot1{,}67\cdot10^{-27}\cdot9\cdot10^{16}\approx3{,}76\cdot10^{-11}\) J. Clásica: \(\frac12mv^2=\frac12\cdot1{,}67\cdot10^{-27}\cdot(1{,}8\cdot10^8)^2\approx2{,}71\cdot10^{-11}\) J.</p><p class="sol-ok">\(3{,}76\cdot10^{-11}\) J; la clásica se queda un 28 % corta.</p>'''),
    ],
    test=[
        dict(q='Un astronauta a gran velocidad nota que su reloj…', o=[
            ('Funciona normal', True, 'En su sistema nada cambia; es el observador externo quien lo ve lento.'),
            ('Va más lento', False, 'Él no nota nada raro.'),
            ('Va más rápido', False, 'No.'),
            ('Se para', False, 'No.')]),
        dict(q='El factor γ para v = 0,6c vale…', o=[
            ('1,25', True, '\\(1/\\sqrt{1-0{,}36}=1/0{,}8\\).'),
            ('0,8', False, 'Es 1/γ.'),
            ('1,6', False, 'Revisa la raíz.'),
            ('0,6', False, 'Es v/c.')]),
        dict(q='¿Qué magnitud no cambia entre observadores inerciales?', o=[
            ('La velocidad de la luz en el vacío', True, 'Segundo postulado.'),
            ('El tiempo entre dos sucesos', False, 'Se dilata.'),
            ('La longitud de una regla', False, 'Se contrae.'),
            ('La energía de una partícula', False, 'Depende de la velocidad.')]),
        dict(q='La energía en reposo de 1 g de materia es…', o=[
            ('\\(9\\cdot10^{13}\\) J', True, '\\(10^{-3}\\cdot(3\\cdot10^8)^2\\).'),
            ('\\(9\\cdot10^{16}\\) J', False, 'Eso sería 1 kg.'),
            ('\\(3\\cdot10^5\\) J', False, 'Falta elevar c al cuadrado.'),
            ('0', False, 'La masa es energía.')]),
    ],
    trucos=['Trabaja con \\(\\beta=v/c\\): \\(\\gamma=1/\\sqrt{1-\\beta^2}\\).', 'Comprueba que \\(\\gamma\\ge1\\): si te sale menor, has invertido algo.', 'Ten a mano: \\(\\beta=0{,}6\\to\\gamma=1{,}25\\); \\(\\beta=0{,}8\\to\\gamma=5/3\\).'],
    errores=['Aplicar la dilatación al revés (dividir en vez de multiplicar).', 'Usar \\(\\frac12mv^2\\) a velocidades relativistas.', 'Contraer longitudes perpendiculares al movimiento.'],
    videos=[('Wv-7cJRuWMM', 'Relatividad especial para Bachillerato (II): dilatación temporal', 'CUENTOS CUÁNTICOS'),
            ('jjp3cx1rClE', 'Relatividad especial: ejercicios de contracción de la longitud y dilatación temporal', 'física fit')],
    mas=r'''<p>Los satélites GPS deben corregir dos efectos: por su velocidad sus relojes atrasan unos 7 μs al día (relatividad especial), y por estar más lejos de la Tierra adelantan unos 45 μs (relatividad general). Sin corregirlo, el GPS se equivocaría unos 10 km al día.</p>''',
)
