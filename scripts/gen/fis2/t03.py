from svgs import *
import math


def figs():
    b = arrow_defs()
    b += f'<circle cx="80" cy="120" r="16" fill="{C4}" opacity=".85"/>' + txt(80, 126, '+', '#fff', 20, bold=True) + txt(80, 160, 'q₁ = +2 μC', FG, 13)
    b += f'<circle cx="330" cy="120" r="16" fill="{AC}" opacity=".85"/>' + txt(330, 126, '−', '#fff', 22, bold=True) + txt(330, 160, 'q₂ = −2 μC', FG, 13)
    b += f'<circle cx="205" cy="120" r="5" fill="{FG}"/>' + txt(205, 150, 'P', FG, 14, bold=True)
    b += line(205, 120, 255, 120, C4, 3, arrow=True) + txt(262, 125, 'E₁', C4, 13, bold=True, anchor='start')
    b += line(205, 175, 255, 175, AC, 3, arrow=True) + txt(262, 180, 'E₂', AC, 13, bold=True, anchor='start') + line(205, 120, 205, 175, MU, 1, '2 3')
    b += line(205, 80, 305, 80, C6, 3.5, arrow=True) + txt(255, 68, 'E = E₁ + E₂ = 9000 N/C', C6, 13, bold=True)
    b += line(80, 200, 330, 200, MU, 1.5, '4 3') + txt(142, 217, '2 m', MU, 13) + txt(267, 217, '2 m', MU, 13)
    f1 = svg(410, 225, b, 'Campo de un dipolo en el punto medio: los dos campos apuntan hacia la carga negativa')
    P = Plot(400, 250, (0, 5), (-0.2, 1.1), 34).axes([1, 2, 3, 4], [], 'r', '')
    P.curve(lambda r: 1 / r ** 2 / 4 if r > .45 else 1.3, .45, 5, C4, 3).curve(lambda r: 1 / r / 2.2 if r > .4 else 1.3, .4, 5, AC, 3)
    P.label(1.25, .95, 'E ∝ 1/r²', C4, 14, 'start', True).label(2.6, .42, 'V ∝ 1/r', AC, 14, 'start', True)
    f2 = P.render('El campo eléctrico cae con el cuadrado de la distancia y el potencial con la distancia')
    return [('Superposición de campos', f1, 'En el punto medio de dos cargas opuestas, los campos se suman: los dos apuntan hacia la negativa. El potencial, en cambio, es cero.'),
            ('Campo y potencial', f2, 'El campo (vector) cae como \\(1/r^2\\); el potencial (escalar, con signo) como \\(1/r\\).')]


T = dict(
    n=3, id='campo-electrico', titulo='Campo eléctrico', bloque='Campo electromagnético', saberes=['B1', 'B4'],
    objetivo='Calcular el campo, el potencial y la energía potencial de sistemas de cargas puntuales, el trabajo para mover cargas y la velocidad que adquieren al acelerarse; comparar el campo eléctrico con el gravitatorio.',
    flash=[
        'Coulomb: \\(F=k\\frac{|q_1q_2|}{r^2}\\), \\(k=9\\cdot10^9\\ \\mathrm{N\\,m^2/C^2}\\). Iguales se repelen.',
        'Campo: \\(\\vec E=k\\frac{q}{r^2}\\vec u_r\\) (sale de las positivas y entra en las negativas).',
        'Potencial: \\(V=k\\frac qr\\) (escalar, con signo); se suman los de cada carga.',
        'Trabajo del campo: \\(W_{A\\to B}=q(V_A-V_B)\\); acelerar: \\(|q|\\Delta V=\\frac12mv^2\\).',
        'Ley de Gauss: \\(\\Phi_E=\\frac{Q_{int}}{\\varepsilon_0}\\).',
    ],
    cero=[
        'Frota un globo en el pelo y se queda pegado a la pared: has separado cargas. Las cargas del mismo signo se repelen y las de signo contrario se atraen, con una ley que se parece mucho a la de la gravedad.',
        'Igual que en gravitación, cada carga crea un campo eléctrico a su alrededor. La diferencia es que aquí hay dos signos, así que las fuerzas pueden ser de atracción o de repulsión y los campos pueden anularse con más facilidad.',
        'El potencial eléctrico es la «altura eléctrica»: una carga positiva cae de potenciales altos a bajos, como una pelota cuesta abajo. Las pilas y enchufes se miden en voltios, que son unidades de potencial.',
    ],
    fondo=[
        ('Ley de Coulomb y campo eléctrico', r'''<div class="eqd">\[\vec F=k\frac{q_1q_2}{r^2}\vec u_r\qquad\vec E=\frac{\vec F}{q}=k\frac{Q}{r^2}\vec u_r\qquad k=\frac1{4\pi\varepsilon_0}\]</div><p>Con varias cargas, \(\vec E=\sum\vec E_i\) por componentes. Las líneas de campo salen de las positivas, llegan a las negativas y nunca se cortan.</p>'''),
        ('Potencial, energía y trabajo', r'''<div class="eqd">\[E_p=k\frac{qQ}{r}\qquad V=k\frac Qr\qquad W_{A\to B}=-\Delta E_p=q(V_A-V_B)\]</div>
<p>Una carga positiva libre se mueve hacia potenciales menores; una negativa, hacia potenciales mayores. En ambos casos su energía potencial disminuye.</p>
<div class="box key"><b>Idea clave</b> Una partícula acelerada desde el reposo por una diferencia de potencial \(\Delta V\) adquiere \(E_c=|q|\Delta V\). Con un electrón y 1 V: 1 eV = \(1{,}6\cdot10^{-19}\) J.</div>'''),
        ('Ley de Gauss y comparación con la gravedad', r'''<p>El flujo del campo a través de una superficie cerrada solo depende de la carga encerrada. Para una esfera cargada, fuera de ella el campo es como si toda la carga estuviera en el centro; dentro de un conductor en equilibrio, \(E=0\) (jaula de Faraday).</p>
<table class="tabla"><tr><th></th><th>Gravitatorio</th><th>Eléctrico</th></tr><tr><td>Fuente</td><td>masa (siempre +)</td><td>carga (+ o −)</td></tr><tr><td>Fuerza</td><td>solo atractiva</td><td>atractiva o repulsiva</td></tr><tr><td>Constante</td><td>\(G=6{,}67\cdot10^{-11}\)</td><td>\(k=9\cdot10^9\) (depende del medio)</td></tr><tr><td>Ambos</td><td colspan="2">centrales, conservativos, \(\propto1/r^2\)</td></tr></table>'''),
    ],
    reel='f-t3-electrico', sim=('coulomb', 'Campo y potencial de dos cargas', 'Cambia las cargas y mueve el punto P: verás los vectores campo, su suma y el potencial.'),
    ejemplos=[
        dict(t='Dipolo', enun=r'Una carga de \(+2\ \mu\mathrm C\) está en el origen y otra de \(-2\ \mu\mathrm C\) en \((4,0)\) m. Calcula el campo y el potencial en \((2,0)\) m.',
             sol=r'''<p>Cada carga crea \(E=9\cdot10^9\cdot\frac{2\cdot10^{-6}}{2^2}=4500\) N/C, y las dos apuntan hacia \(+x\) (alejándose de la positiva y hacia la negativa).</p><p>\(V=k\frac{q_1}{2}+k\frac{q_2}{2}=0\).</p><p class="sol-ok">\(\vec E=9000\,\vec i\) N/C; \(V=0\).</p>'''),
        dict(t='Traer una carga', enun=r'¿Qué trabajo hay que hacer para traer una carga de \(1\ \mu\mathrm C\) desde el infinito hasta 3 m de otra de \(5\ \mu\mathrm C\)?',
             sol=r'''<p>\(V=9\cdot10^9\cdot\frac{5\cdot10^{-6}}{3}=1{,}5\cdot10^4\) V. \(W_{ext}=q(V_f-V_\infty)=10^{-6}\cdot1{,}5\cdot10^4\).</p><p class="sol-ok">\(W=0{,}015\) J (hay que hacerlo contra la repulsión).</p>'''),
        dict(t='Acelerar un electrón', enun=r'Un electrón parte del reposo y se acelera con 100 V. ¿Qué velocidad alcanza? (\(m_e=9{,}1\cdot10^{-31}\) kg)',
             sol=r'''<p>\(|q|\Delta V=\frac12mv^2\Rightarrow v=\sqrt{\frac{2\cdot1{,}6\cdot10^{-19}\cdot100}{9{,}1\cdot10^{-31}}}\).</p><p class="sol-ok">\(v\approx5{,}93\cdot10^6\) m/s.</p>'''),
    ],
    test=[
        dict(q='En el punto medio entre dos cargas iguales y positivas…', o=[
            ('E = 0 y V ≠ 0', True, 'Los campos se anulan; los potenciales se suman.'),
            ('E ≠ 0 y V = 0', False, 'Eso pasa con cargas opuestas.'),
            ('E = 0 y V = 0', False, 'El potencial es positivo.'),
            ('Ambos son máximos', False, 'El campo es nulo.')]),
        dict(q='Un electrón libre en un campo eléctrico se mueve…', o=[
            ('Hacia potenciales mayores', True, 'Su carga es negativa.'),
            ('Hacia potenciales menores', False, 'Eso hacen las positivas.'),
            ('Perpendicular al campo', False, 'La fuerza es paralela al campo.'),
            ('No se mueve', False, 'Siente una fuerza.')]),
        dict(q='Una diferencia esencial con la gravedad es que…', o=[
            ('La fuerza eléctrica puede ser repulsiva', True, 'Hay dos signos de carga.'),
            ('La eléctrica no es conservativa', False, 'Ambas son conservativas.'),
            ('La eléctrica no depende de la distancia', False, 'También va con \\(1/r^2\\).'),
            ('La gravedad es más intensa', False, 'Es muchísimo más débil.')]),
        dict(q='1 eV equivale a…', o=[
            ('\\(1{,}6\\cdot10^{-19}\\) J', True, 'Energía de un electrón acelerado por 1 V.'),
            ('1 J', False, 'Es muchísimo menor.'),
            ('1 V', False, 'El voltio es de potencial, no de energía.'),
            ('\\(9{,}1\\cdot10^{-31}\\) J', False, 'Eso es la masa del electrón (en kg).')]),
    ],
    trucos=['El potencial se suma con signos y sin vectores: es la parte fácil del problema.', 'Comprueba el sentido de cada campo con «sale de +, entra en −».', 'Pasa μC a C (×10⁻⁶) antes de empezar.'],
    errores=['Poner el signo de la carga al calcular el módulo del campo y luego volver a aplicarlo en el dibujo.', 'Sumar módulos de vectores con direcciones distintas.', 'Confundir el trabajo del campo con el trabajo exterior (son opuestos).'],
    videos=[('eed_SOHdw10', 'Fórmulas del campo eléctrico: ley de Coulomb', 'profesor10demates'),
            ('QahHImlQ5F8', 'Potencial eléctrico: ejercicios resueltos', 'profesor10demates')],
    mas=r'''<p>Los rayos son descargas entre nubes cargadas y el suelo. Un pararrayos aprovecha que el campo eléctrico es más intenso en las puntas. En la PAU de Murcia de 2025 se pidió calcular el campo magnético que crea un rayo de 200 000 amperios.</p>''',
)
