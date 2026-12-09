from svgs import *
import math


def figs():
    P = Plot(460, 260, (0, 44), (0, 17), pad=36)
    P.axes(xt=[10, 20, 30, 40], yt=[5, 10, 15], xl='x (m)', yl='y (m)')
    for ang, c in [(30, C2), (45, AC), (60, C4)]:
        a = math.radians(ang); vx = 20 * math.cos(a); vy = 20 * math.sin(a); T = 2 * vy / 9.8
        P.curve(lambda x, vx=vx, vy=vy: vy * x / vx - 4.9 * (x / vx) ** 2, 0, vx * T, c=c)
    P.label(36, 4.6, '30°', C2, 12.5); P.label(31, 9.4, '45°', AC, 12.5); P.label(25, 14.4, '60°', C4, 12.5)
    P.dot(40.8, 0, AC, 4, '40,8 m', -50, -10)
    f1 = P.render('Tiros con 20 m/s a 30°, 45° y 60°')
    b = arrow_defs()
    cx, cy, r = 150, 120, 80
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{FG}" stroke-width="1.5" stroke-dasharray="4 3"/>'
    px, py = cx, cy - r
    b += f'<circle cx="{px}" cy="{py}" r="7" fill="{AC}"/>'
    b += line(px, py, px + 75, py, C2, 2.5, arrow=True) + txt(px + 80, py + 4, 'v', C2, 14, 'start', True)
    b += line(px, py, cx, cy - 8, C4, 2.5, arrow=True) + txt(cx + 8, cy - 30, 'aₙ = v²/R', C4, 12.5, 'start', True)
    b += f'<circle cx="{cx}" cy="{cy}" r="3" fill="{FG}"/>' + txt(cx, cy + 18, 'centro', FG, 11.5, 'middle')
    b += txt(400, 70, 'v = ω·R', FG, 15, 'middle', True) + txt(400, 100, 'ω = 2π/T = 2πf', FG, 14, 'middle') + txt(400, 130, 'aₙ = v²/R = ω²R', FG, 14, 'middle') + txt(400, 160, '1 rpm = 2π/60 rad/s', FG, 13, 'middle')
    f2 = svg(540, 230, b, 'Movimiento circular uniforme')
    return [('Tiro parabólico', f1, 'Sin aire, 45° da el máximo alcance; 30° y 60° llegan igual de lejos.'),
            ('MCU', f2, 'La velocidad es tangente y la aceleración normal apunta al centro.')]


T = dict(
    n=8, id='tiro', titulo='Composición de movimientos y movimiento circular', bloque='Física', saberes=['D2'],
    objetivo='Resolver tiros horizontales y oblicuos como composición de un MRU y un MRUA, y describir el movimiento circular uniforme y uniformemente acelerado con magnitudes angulares.',
    flash=[
        'Tiro: eje x MRU (vₓ = v₀cos α), eje y MRUA (v_y = v₀sen α − gt).',
        'Alcance en suelo horizontal: R = v₀² sen 2α / g ; altura máxima: v₀² sen² α / 2g.',
        'MCU: φ = φ₀ + ωt ; v = ωR ; aₙ = v²/R.',
        'MCUA: ω = ω₀ + αt ; φ = φ₀ + ω₀t + ½αt² ; aₜ = αR.',
        'Periodo T y frecuencia f: T = 1/f.',
    ],
    cero=[
        'Un balón lanzado avanza a velocidad constante en horizontal mientras sube y cae.',
        'Los dos movimientos son independientes: se resuelven por separado.',
        'En una noria, aunque vayas siempre igual de rápido, tu velocidad cambia de dirección.',
    ],
    fondo=[
        ('Principio de independencia', r'''<p>Galileo observó que un movimiento compuesto puede estudiarse como suma de movimientos simples. Una barca que cruza un río a 3 m/s perpendicular a la corriente de 1 m/s se mueve a \(\sqrt{10}=3{,}16\) m/s respecto a la orilla, y llega al otro lado en el mismo tiempo que si no hubiera corriente, pero aguas abajo.</p>'''),
        ('Tiro horizontal y oblicuo', r'''<p>Ecuaciones: \(x=v_0\cos\alpha\,t\), \(y=y_0+v_0\sin\alpha\,t-\tfrac12gt^2\). Un balón lanzado a 20 m/s con 45° sube 10,2 m, está 2,89 s en el aire y llega a 40,8 m. Ángulos complementarios (30° y 60°) dan el mismo alcance. En un <b>tiro horizontal</b> desde 20 m a 10 m/s, el objeto tarda 2,02 s en caer —lo mismo que si se dejara caer— y llega a 20,2 m.</p>'''),
        ('Movimiento circular', r'''<p>Se usan magnitudes angulares: ángulo \(\varphi\) en radianes, velocidad angular \(\omega\) (rad/s) y aceleración angular \(\alpha\). Se relacionan con las lineales: \(s=\varphi R\), \(v=\omega R\), \(a_t=\alpha R\). En el <b>MCU</b> hay aceleración normal \(a_n=\frac{v^2}{R}\) dirigida al centro. Una rueda de 30 cm de radio a 600 rpm gira a 62,8 rad/s y su borde va a 18,8 m/s.</p>'''),
        ('Ejemplos reales', r'''<p>Los saltos de longitud, los lanzamientos de peso y los chorros de las fuentes son tiros parabólicos (con el aire como corrección). Las ruedas, los discos, la centrifugadora y los satélites son movimientos circulares.</p>
<div class="box trap"><b>Cuidado</b> En el punto más alto del tiro la velocidad no es cero: queda la componente horizontal.</div>'''),
    ],
    reel='f1-t8-tiro', sim=('tiro', 'Tiro parabólico', 'Cambia la velocidad y el ángulo y lanza: verás la trayectoria, el alcance, la altura máxima y el tiempo de vuelo. Prueba ángulos complementarios.'),
    ejemplos=[
        dict(t='Tiro oblicuo', enun='Un balón sale a 20 m/s con 45°. Halla altura máxima, tiempo de vuelo y alcance (g = 9,8).',
             sol=r'''<p>\(v_{0y}=14{,}14\) m/s. \(h=\frac{14{,}14^2}{19{,}6}\); \(t=\frac{2\cdot14{,}14}{9{,}8}\); \(R=\frac{400}{9{,}8}\).</p><p class="sol-ok">10,2 m; 2,89 s; 40,8 m.</p>'''),
        dict(t='Tiro horizontal', enun='Desde lo alto del faro (20 m sobre el mar) se lanza una piedra horizontal a 10 m/s. ¿Dónde cae?',
             sol=r'''<p>\(20=4{,}9t^2\Rightarrow t=2{,}02\) s; \(x=10\cdot2{,}02\).</p><p class="sol-ok">A 20,2 m de la base.</p>'''),
        dict(t='MCU', enun='Una rueda de 30 cm de radio gira a 600 rpm. Calcula ω, la velocidad del borde y su aceleración normal.',
             sol=r'''<p>\(\omega=600\cdot\frac{2\pi}{60}=62{,}8\) rad/s; \(v=62{,}8\cdot0{,}3\); \(a_n=\omega^2R\).</p><p class="sol-ok">62,8 rad/s; 18,8 m/s; 1184 m/s².</p>'''),
    ],
    test=[
        dict(q='¿Con qué ángulo se consigue el máximo alcance (sin aire)?', o=[('45°', True, 'sen 2α = 1.'), ('30°', False, 'No.'), ('60°', False, 'No.'), ('90°', False, 'Sube y baja.')]),
        dict(q='En el tiro parabólico, la componente horizontal de la velocidad…', o=[('es constante', True, 'MRU en x.'), ('aumenta', False, 'No.'), ('disminuye', False, 'No.'), ('es cero arriba', False, 'Es la vertical.')]),
        dict(q='En un MCU la aceleración…', o=[('apunta al centro', True, 'Normal.'), ('es cero', False, 'Cambia la dirección de v.'), ('es tangente', False, 'No.'), ('apunta hacia fuera', False, 'No.')]),
        dict(q='120 rpm equivalen a…', o=[('4π rad/s', True, '120·2π/60.'), ('120 rad/s', False, 'No.'), ('2 rad/s', False, 'Son 2 vueltas/s.'), ('60π rad/s', False, 'No.')]),
    ],
    trucos=['Descompón la velocidad inicial en x e y lo primero.', 'El tiempo es el que une las dos ecuaciones.', 'rpm → rad/s: multiplica por 2π/60.'],
    errores=['Usar g en el eje x.', 'Decir que la velocidad es cero en lo más alto.', 'Trabajar en grados en lugar de radianes.'],
    videos=[('zSWthd60Dto', '1.º Bachillerato: tiro parabólico (teoría)', 'Flip(e)ando con la Física y Química')],
    mas=r'''<p>Con rozamiento del aire el ángulo óptimo baja de 45°. En atletismo, los lanzadores de peso salen con unos 37–40°, entre otras cosas porque el lanzamiento parte por encima del suelo.</p>''',
)
