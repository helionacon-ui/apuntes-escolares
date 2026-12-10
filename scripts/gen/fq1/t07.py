from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 260, (0, 10.5), (0, 120), pad=40)
    P.axes(xt=[2, 4, 6, 8, 10], yt=[20, 40, 60, 80, 100], xl='t (s)', yl='x (m)')
    P.curve(lambda t: t * t, 0, 10, c=AC)
    P.curve(lambda t: 10 * t, 0, 10, c=C2, dash=True)
    P.label(9.2, 104, 'MRUA: x = t²', AC, 12.5, 'end'); P.label(6.5, 72, 'MRU: x = 10t', C2, 12.5, 'end')
    P.dot(10, 100, C4, 4)
    f1 = P.render('Posición frente a tiempo: MRU (recta) y MRUA (parábola)')
    P2 = Plot(420, 250, (0, 7), (0, 32), pad=40)
    P2.axes(xt=[1, 2, 3, 4, 5, 6], yt=[10, 20, 30], xl='t (s)', yl='v (m/s)')
    P2.shade(lambda t: 30 - 5 * t, lambda t: 0, 0, 6, c=AC)
    P2.curve(lambda t: 30 - 5 * t, 0, 6, c=AC)
    P2.label(1.6, 9, 'área = 90 m', AC, 13)
    f2 = P2.render('Frenada de 30 m/s a 0 en 6 s: el área bajo la gráfica v-t es la distancia')
    return [('Gráficas x-t', f1, 'La pendiente de x(t) es la velocidad.'),
            ('Gráfica v-t', f2, 'La pendiente de v(t) es la aceleración; el área, el desplazamiento.')]


T = dict(
    n=7, id='cinematica', titulo='Cinemática: MRU y MRUA', bloque='Física', saberes=['D1', 'D2'],
    objetivo='Describir el movimiento con sistemas de referencia y magnitudes vectoriales (posición, velocidad, aceleración) y resolver problemas de movimientos rectilíneos uniformes y uniformemente acelerados, incluida la caída libre.',
    flash=[
        'MRU: x = x₀ + v·t.',
        'MRUA: v = v₀ + a·t ; x = x₀ + v₀t + ½at² ; v² − v₀² = 2aΔx.',
        'Caída libre: a = −g = −9,8 m/s² (eje hacia arriba).',
        'Velocidad media = desplazamiento / tiempo; rapidez media = distancia / tiempo.',
        '1 m/s = 3,6 km/h.',
    ],
    cero=[
        'Para describir un movimiento hace falta un sistema de referencia.',
        'La velocidad dice lo rápido que cambia la posición; la aceleración, lo rápido que cambia la velocidad.',
        'Todos los objetos caen con la misma aceleración si no hay aire.',
    ],
    fondo=[
        ('Magnitudes del movimiento', r'''<p>La <b>posición</b> se da con un vector \(\vec r=x\,\vec i+y\,\vec j\) respecto a un origen. El <b>desplazamiento</b> es \(\Delta\vec r\), y no coincide con la trayectoria recorrida salvo en línea recta sin retroceso. La <b>velocidad</b> instantánea es la derivada de la posición, \(\vec v=\frac{d\vec r}{dt}\), y la <b>aceleración</b>, la derivada de la velocidad. La aceleración tiene una componente tangencial (cambia el módulo de v) y una normal (cambia la dirección).</p>'''),
        ('MRU y MRUA', r'''<p>En el <b>MRU</b> la velocidad es constante: la gráfica x-t es una recta. En el <b>MRUA</b> la aceleración es constante: \(v=v_0+at\) y \(x=x_0+v_0t+\tfrac12at^2\). Un coche que sale del reposo con \(a=2\) m/s² alcanza 20 m/s (72 km/h) a los 10 s y ha recorrido 100 m. Una frenada de 30 m/s (108 km/h) con \(a=-5\) m/s² dura 6 s y necesita 90 m: por eso hay que guardar distancia en la autovía de Cartagena a Murcia.</p>'''),
        ('Caída libre y tiro vertical', r'''<p>Cerca de la superficie, todos los cuerpos caen con \(g=9{,}8\) m/s² si el rozamiento es despreciable. Una piedra que cae desde 45 m tarda \(t=\sqrt{2h/g}=3{,}03\) s y llega a 29,7 m/s. En un tiro hacia arriba con \(v_0\), sube hasta \(h=\frac{v_0^2}{2g}\) y tarda lo mismo en subir que en bajar.</p>'''),
        ('Problemas de encuentro', r'''<p>Para saber dónde y cuándo se cruzan dos móviles, se escribe la ecuación de posición de cada uno <b>con el mismo origen y el mismo reloj</b> y se igualan. Si uno sale más tarde, su tiempo es \(t-t_0\).</p>
<div class="box trap"><b>Cuidado</b> El signo de la aceleración depende del eje elegido, no de si el móvil frena: frenar es tener a y v de signos opuestos.</div>'''),
    ],
    reel='f1-t7-mrua', sim=('mrua', 'MRUA con gráficas', 'Elige velocidad inicial y aceleración y pulsa reproducir: el coche se mueve y a la vez se dibujan las gráficas x-t y v-t.'),
    ejemplos=[
        dict(t='Frenada', enun='Un coche a 108 km/h frena con aceleración de 5 m/s². ¿Cuánto tarda en pararse y qué distancia recorre?',
             sol=r'''<p>108 km/h = 30 m/s. \(0=30-5t\Rightarrow t=6\) s. \(x=30\cdot6-\tfrac12\cdot5\cdot36\).</p><p class="sol-ok">6 s y 90 m.</p>'''),
        dict(t='Caída libre', enun='Se deja caer una piedra desde 45 m. ¿Cuánto tarda en llegar al suelo y con qué velocidad?',
             sol=r'''<p>\(45=\tfrac12\cdot9{,}8\,t^2\Rightarrow t=3{,}03\) s. \(v=9{,}8\cdot3{,}03\).</p><p class="sol-ok">3,03 s y 29,7 m/s.</p>'''),
        dict(t='Encuentro', enun='De Murcia sale un coche a 25 m/s hacia Cartagena (50 km). A la vez sale de Cartagena otro a 20 m/s hacia Murcia. ¿Cuándo y dónde se cruzan?',
             sol=r'''<p>Origen en Murcia: \(x_1=25t\), \(x_2=50\,000-20t\). Igualando: \(45t=50\,000\).</p><p class="sol-ok">t = 1111 s (18,5 min), a 27,8 km de Murcia.</p>'''),
    ],
    test=[
        dict(q='72 km/h en m/s son…', o=[('20 m/s', True, '72/3,6.'), ('259 m/s', False, 'Se divide.'), ('7,2 m/s', False, 'No.'), ('36 m/s', False, 'No.')]),
        dict(q='En la gráfica v-t, el área bajo la curva es…', o=[('el desplazamiento', True, 'Integral de v.'), ('la aceleración', False, 'Es la pendiente.'), ('la velocidad media', False, 'No.'), ('el tiempo', False, 'No.')]),
        dict(q='Una pelota lanzada hacia arriba, en el punto más alto tiene…', o=[('v = 0 y a = g hacia abajo', True, 'La gravedad no se apaga.'), ('v = 0 y a = 0', False, 'Error típico.'), ('v máxima', False, 'No.'), ('a hacia arriba', False, 'No.')]),
        dict(q='Si la aceleración es constante y positiva, la gráfica x-t es…', o=[('una parábola', True, 'x depende de t².'), ('una recta', False, 'Es MRU.'), ('horizontal', False, 'Reposo.'), ('una hipérbola', False, 'No.')]),
    ],
    trucos=['Dibuja el eje y elige el sentido positivo antes de escribir signos.', 'Si no te dan el tiempo, usa v² − v₀² = 2aΔx.', 'Pasa los km/h a m/s al principio.'],
    errores=['Mezclar km/h y m/s.', 'Pensar que en el punto más alto la aceleración es cero.', 'Usar distinto origen para cada móvil en los encuentros.'],
    videos=[('5IPkxd1yoYU', 'Comparamos el MRU y el MRUA', 'AntonioProfe')],
    mas=r'''<p>Galileo estudió la caída con planos inclinados para «frenarla» y poder medirla. Busca cómo llegó a que la distancia crece con el cuadrado del tiempo.</p>''',
)
