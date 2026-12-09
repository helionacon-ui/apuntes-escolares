from svgs import *
import math


def figs():
    P = Plot(400, 260, (0, 0.25), (-6, 6), 34).axes([0.1, 0.2], [-5, 5], 't (s)', '')
    P.curve(lambda t: 5 * (1 - t / 0.1) if t <= 0.1 else 0, 0, 0.25, AC, 3)
    P.curve(lambda t: 5 if t < 0.1 else 0, 0, 0.25, C4, 3, dash='6 4')
    P.label(0.05, 5.6, 'NΦ (×0,1 Wb)', AC, 13, bold=True).label(0.17, 1.2, 'ε (V)', C4, 13, bold=True)
    f1 = P.render('El flujo baja linealmente durante una décima de segundo y mientras tanto la fem es constante')
    P = Plot(400, 240, (0, 2), (-1.3, 1.3), 34).axes([0.5, 1, 1.5, 2], [-1, 1], 't / T', '')
    P.curve(lambda t: math.cos(2 * math.pi * t), 0, 2, AC, 3).curve(lambda t: math.sin(2 * math.pi * t), 0, 2, C4, 3)
    P.label(0.05, 1.15, 'Φ', AC, 14, bold=True, anchor='start').label(0.3, 1.15, 'ε', C4, 14, bold=True)
    f2 = P.render('En un alternador el flujo y la fem son senoidales y están desfasados un cuarto de periodo')
    return [('Cambio de flujo y fem', f1, 'Solo hay fem mientras el flujo cambia. Cuanto más rápido cambia, mayor es la fem.'),
            ('Alternador', f2, 'Al girar la espira, el flujo varía como un coseno y la fem como un seno: corriente alterna.')]


T = dict(
    n=5, id='induccion', titulo='Inducción electromagnética', bloque='Campo electromagnético', saberes=['B3', 'B4'],
    objetivo='Calcular el flujo magnético y la fuerza electromotriz inducida con las leyes de Faraday y Lenz, y explicar cómo funcionan generadores y transformadores.',
    flash=[
        'Flujo: \\(\\Phi=\\vec B\\cdot\\vec S=BS\\cos\\theta\\) (Wb).',
        'Faraday: \\(\\varepsilon=-N\\dfrac{d\\Phi}{dt}\\).',
        'Lenz: la corriente inducida se opone a la <b>variación</b> de flujo.',
        'Barra móvil: \\(\\varepsilon=BLv\\). Alternador: \\(\\varepsilon_{max}=NBS\\omega\\).',
        'Transformador: \\(\\frac{V_2}{V_1}=\\frac{N_2}{N_1}\\).',
    ],
    cero=[
        'Si acercas un imán a una bobina conectada a un amperímetro, la aguja se mueve; si lo dejas quieto, vuelve a cero. Lo que produce corriente no es el campo, sino que el campo cambie.',
        'Esto lo descubrieron Faraday y Henry hacia 1831 y es la base de casi toda la electricidad que usamos: las centrales hacen girar bobinas dentro de imanes (o al revés) para generar corriente.',
        'La ley de Lenz es la «pereza» de la naturaleza: la corriente que aparece crea un campo que intenta impedir el cambio que la produjo. Por eso cuesta más esfuerzo mover un imán cerca de una bobina cerrada.',
    ],
    fondo=[
        ('Flujo magnético', r'''<div class="eqd">\[\Phi=\int\vec B\cdot d\vec S=BS\cos\theta\]</div><p>\(\theta\) es el ángulo entre \(\vec B\) y el vector superficie (perpendicular a la espira). El flujo cambia si cambia \(B\), el área o la orientación.</p>'''),
        ('Leyes de Faraday y Lenz', r'''<div class="eqd">\[\varepsilon=-N\frac{d\Phi}{dt}\qquad I=\frac{\varepsilon}{R}\]</div>
<p>El signo menos es la ley de Lenz. Para el sentido: si el flujo entrante aumenta, la corriente inducida crea un campo saliente (y al revés).</p>
<div class="box key"><b>Idea clave</b> Si \(B(t)\) es lineal, \(\frac{d\Phi}{dt}\) es constante y la fem también. Si \(B\) es constante y nada se mueve, \(\varepsilon=0\).</div>'''),
        ('Generadores y transformadores', r'''<p>Una bobina que gira con velocidad angular \(\omega\): \(\Phi=NBS\cos\omega t\Rightarrow\varepsilon=NBS\omega\sin\omega t\). En España la red es de 50 Hz.</p>
<p>Barra que desliza sobre raíles: \(\varepsilon=BLv\). Transformador ideal: \(\frac{V_2}{V_1}=\frac{N_2}{N_1}=\frac{I_1}{I_2}\); solo funciona con corriente alterna.</p>
<div class="box trap"><b>Cuidado</b> Un transformador no crea energía: si sube la tensión, baja la intensidad.</div>'''),
    ],
    reel='f-t5-faraday', sim=('faraday', 'Flujo y fem inducida', 'Elige cómo cambia el campo (rampa, constante o senoidal) y el número de espiras: verás el flujo y la fem en cada instante.'),
    ejemplos=[
        dict(t='Bobina que pierde el campo', enun=r'Una bobina de 100 espiras de \(0{,}01\ \mathrm{m^2}\) está en un campo de 0,5 T perpendicular. El campo se anula en 0,1 s de forma uniforme. ¿Qué fem se induce?',
             sol=r'''<p>\(\Delta\Phi=N\cdot\Delta B\cdot S\): \(|\varepsilon|=100\cdot\frac{0{,}5\cdot0{,}01}{0{,}1}\).</p><p class="sol-ok">\(\varepsilon=5\) V mientras dura el cambio.</p>'''),
        dict(t='Alternador', enun=r'Una bobina de 50 espiras de \(0{,}02\ \mathrm{m^2}\) gira a 50 Hz en un campo de 0,4 T. Calcula la fem máxima.',
             sol=r'''<p>\(\omega=2\pi\cdot50=100\pi\) rad/s. \(\varepsilon_{max}=NBS\omega=50\cdot0{,}4\cdot0{,}02\cdot100\pi\).</p><p class="sol-ok">\(\varepsilon_{max}\approx125{,}7\) V.</p>'''),
        dict(t='Cargador de móvil', enun=r'El transformador de un cargador reduce 230 V. Si el primario tiene 1000 espiras y el secundario 50, ¿qué tensión sale?',
             sol=r'''<p>\(V_2=230\cdot\frac{50}{1000}\).</p><p class="sol-ok">11,5 V (luego se rectifica a continua).</p>'''),
    ],
    test=[
        dict(q='Un imán quieto dentro de una bobina…', o=[
            ('No induce corriente', True, 'El flujo no cambia.'),
            ('Induce corriente continua', False, 'Hace falta variación de flujo.'),
            ('Induce corriente alterna', False, 'No hay cambio.'),
            ('Depende del imán', False, 'Sin variación, \\(\\varepsilon=0\\).')]),
        dict(q='\\(B(t)=0{,}75t\\) T sobre una espira de 0,0009 m² perpendicular. La fem vale…', o=[
            ('\\(6{,}75\\cdot10^{-4}\\) V', True, '\\(S\\,dB/dt=0{,}0009\\cdot0{,}75\\).'),
            ('0,75 V', False, 'Falta multiplicar por el área.'),
            ('0 V', False, 'El campo cambia.'),
            ('\\(9\\cdot10^{-4}\\) V', False, 'Falta la pendiente.')]),
        dict(q='La ley de Lenz es consecuencia de…', o=[
            ('La conservación de la energía', True, 'Si favoreciera el cambio se crearía energía de la nada.'),
            ('La ley de Coulomb', False, 'No tiene que ver.'),
            ('La conservación de la carga', False, 'Es de energía.'),
            ('La ley de Ohm', False, 'Ohm relaciona V, I y R.')]),
        dict(q='Un transformador elevador…', o=[
            ('Tiene más espiras en el secundario', True, '\\(V_2/V_1=N_2/N_1&gt;1\\).'),
            ('Aumenta la potencia', False, 'La potencia se conserva (ideal).'),
            ('Funciona con continua', False, 'Necesita flujo variable.'),
            ('Aumenta la intensidad', False, 'La reduce.')]),
    ],
    trucos=['Antes de derivar, escribe \\(\\Phi(t)\\) completo con \\(N\\), \\(B(t)\\), \\(S(t)\\) y \\(\\cos\\theta(t)\\).', 'Para el sentido, pregúntate: ¿el flujo sube o baja? La corriente lo compensa.', 'Pasa cm² a m² (×10⁻⁴).'],
    errores=['Olvidar el número de espiras.', 'Usar \\(\\sin\\) en vez de \\(\\cos\\) en el flujo (el ángulo es con la normal).', 'Creer que un campo grande induce fem aunque sea constante.'],
    videos=[('XNUDIB1O83w', 'Inducción electromagnética 4 · Ley de Faraday', 'AntonioProfe'),
            ('Es3OhkuQD7M', 'Inducción electromagnética: ejercicio clásico de Faraday y Lenz', 'profesor10demates')],
    mas=r'''<p>Las placas de inducción de la cocina crean un campo magnético alterno que induce corrientes en el fondo de la sartén y la calienta. Los frenos magnéticos de las montañas rusas usan la ley de Lenz: frenan sin rozamiento.</p>''',
)
