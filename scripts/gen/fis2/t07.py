from svgs import *
import math


def figs():
    P = Plot(400, 250, (0, 2.2), (-1.4, 1.4), 34).axes([0.5, 1, 1.5, 2], [-1, 1], 'x (m)', 'y')
    P.curve(lambda x: math.sin(2 * math.pi * x), 0, 2.2, AC, 3).curve(lambda x: math.sin(2 * math.pi * (x - 0.15)), 0, 2.2, C3, 2, dash='5 4')
    P.seg(0.25, 1.15, 1.25, 1.15, C4, 2, arrow=True).label(0.75, 1.3, 'λ', C4, 15, bold=True)
    P.seg(1.6, 0, 1.85, 0, C6, 2.5, arrow=True).label(1.72, -0.25, 'v', C6, 14, bold=True)
    f1 = P.render('Onda armónica: la longitud de onda es la distancia entre dos crestas; la onda avanza con velocidad v')
    P = Plot(400, 250, (0, 130), (0, 1), 34).axes([30, 60, 90, 120], [], 'nivel (dB)', '')
    for i, (db, nm, c) in enumerate(((0, 'umbral', MU), (30, 'susurro', C6), (60, 'conversación', AC), (85, 'tráfico', C3), (110, 'concierto', C4), (120, 'dolor', C5))):
        P.seg(db, 0, db, 0.7 if i % 2 else 0.8, c, 3).label(max(db, 8), 0.75 if i % 2 else 0.86, nm, c, 12, bold=True)
    f2 = P.render('Escala de niveles de intensidad sonora en decibelios')
    return [('Onda armónica', f1, 'Cada punto oscila arriba y abajo; lo que avanza es la forma de la onda (y la energía), no la materia.'),
            ('Escala de decibelios', f2, 'Cada 10 dB la intensidad se multiplica por 10. A partir de unos 85 dB, una exposición larga daña el oído.')]


T = dict(
    n=7, id='ondas-sonido', titulo='Ondas mecánicas y sonido', bloque='Vibraciones y ondas', saberes=['C2', 'C3'],
    objetivo='Interpretar y escribir la ecuación de una onda armónica, distinguir velocidad de propagación y de vibración, calcular intensidades y niveles sonoros, y explicar los fenómenos ondulatorios.',
    flash=[
        '\\(y(x,t)=A\\sin(\\omega t-kx+\\varphi_0)\\); \\(k=\\frac{2\\pi}\\lambda\\), \\(\\omega=2\\pi f\\).',
        'Propagación: \\(v=\\lambda f=\\frac\\omega k\\). Vibración máxima: \\(A\\omega\\).',
        'Intensidad: \\(I=\\frac{P}{4\\pi r^2}\\); nivel \\(\\beta=10\\log\\frac{I}{I_0}\\) dB, \\(I_0=10^{-12}\\ \\mathrm{W/m^2}\\).',
        'Desfase entre dos puntos: \\(\\Delta\\varphi=k\\Delta x=2\\pi\\frac{\\Delta x}{\\lambda}\\).',
        'Fenómenos: reflexión, refracción, difracción, interferencias, ondas estacionarias, Doppler.',
    ],
    cero=[
        'Una ola en el puerto de Cartagena levanta las barcas, pero no se las lleva: las barcas suben y bajan y la ola pasa. Una onda transporta energía sin transportar materia.',
        'El sonido es una onda de presión en el aire. Su tono depende de la frecuencia y su volumen de la intensidad. Como el oído percibe en escala logarítmica, el volumen se mide en decibelios.',
        'Las ondas se reflejan (eco), se doblan al cambiar de medio, rodean obstáculos (difracción) y se suman entre sí (interferencias). En una guitarra, la cuerda vibra con ondas estacionarias.',
    ],
    fondo=[
        ('Ecuación de la onda armónica', r'''<div class="eqd">\[y(x,t)=A\sin(\omega t-kx+\varphi_0)\qquad k=\frac{2\pi}{\lambda}\qquad\omega=\frac{2\pi}{T}\qquad v=\frac\lambda T=\frac\omega k\]</div><p>El signo menos entre \(\omega t\) y \(kx\) indica que la onda avanza hacia \(+x\). La velocidad de vibración de un punto es \(\frac{\partial y}{\partial t}=A\omega\cos(\omega t-kx)\).</p>
<div class="box trap"><b>Cuidado</b> La velocidad de propagación depende del medio; la de vibración de cada punto cambia con el tiempo y su máximo es \(A\omega\).</div>'''),
        ('Energía, intensidad y sonido', r'''<p>Una fuente puntual reparte su potencia en esferas: \(I=\frac{P}{4\pi r^2}\) (W/m²). Al duplicar la distancia, la intensidad baja a la cuarta parte.</p>
<div class="eqd">\[\beta=10\log\frac I{I_0}\qquad I=I_0\cdot10^{\beta/10}\]</div><p>Dos fuentes iguales suman intensidades, no decibelios: suben 3 dB.</p>'''),
        ('Fenómenos ondulatorios', r'''<ul><li><b>Interferencias</b>: constructiva si \(\Delta r=n\lambda\); destructiva si \(\Delta r=(2n+1)\frac\lambda2\).</li><li><b>Ondas estacionarias</b> en una cuerda fija por los dos extremos: \(\lambda_n=\frac{2L}{n}\), \(f_n=n\frac{v}{2L}\).</li><li><b>Difracción</b>: importante cuando la abertura es del orden de \(\lambda\).</li><li><b>Doppler</b>: la frecuencia percibida sube si fuente y observador se acercan.</li></ul>'''),
    ],
    reel='f-t7-ondas', sim=('onda', 'Onda viajera', 'Cambia amplitud, longitud de onda y frecuencia: la onda avanza y un punto marcado solo sube y baja.'),
    ejemplos=[
        dict(t='Leer la ecuación', enun=r'Una onda es \(y=0{,}05\sin(10\pi t-2\pi x)\) (SI). Halla \(f\), \(\lambda\), \(v\) y la velocidad máxima de vibración.',
             sol=r'''<p>\(\omega=10\pi\Rightarrow f=5\) Hz; \(k=2\pi\Rightarrow\lambda=1\) m; \(v=\lambda f=5\) m/s; \(v_{max}=A\omega=0{,}05\cdot10\pi\approx1{,}57\) m/s.</p><p class="sol-ok">5 Hz · 1 m · 5 m/s · 1,57 m/s.</p>'''),
        dict(t='Altavoz en la Feria de Murcia', enun=r'Un altavoz emite 10 W de sonido por igual en todas direcciones. ¿Qué nivel sonoro hay a 20 m?',
             sol=r'''<p>\(I=\frac{10}{4\pi\cdot20^2}\approx1{,}99\cdot10^{-3}\ \mathrm{W/m^2}\). \(\beta=10\log\frac{1{,}99\cdot10^{-3}}{10^{-12}}\).</p><p class="sol-ok">\(\beta\approx93\) dB.</p>'''),
        dict(t='Desfase', enun=r'Un sonido de 500 Hz viaja a 340 m/s. ¿Qué desfase hay entre dos puntos separados 17 cm en la dirección de propagación?',
             sol=r'''<p>\(\lambda=340/500=0{,}68\) m. \(\Delta\varphi=2\pi\frac{0{,}17}{0{,}68}=\frac\pi2\) rad.</p><p class="sol-ok">Desfase de \(\pi/2\) rad (un cuarto de onda).</p>'''),
    ],
    test=[
        dict(q='En \\(y=2\\sin(3x-6t)\\) (SI), la velocidad de propagación es…', o=[
            ('2 m/s', True, '\\(\\omega/k=6/3\\).'),
            ('12 m/s', False, 'Esa es la vibración máxima \\(A\\omega\\).'),
            ('18 m/s', False, 'Sería \\(\\omega\\cdot k\\).'),
            ('0,5 m/s', False, 'Es \\(k/\\omega\\), al revés.')]),
        dict(q='Si te alejas al doble de distancia de una fuente puntual, el nivel sonoro baja…', o=[
            ('Unos 6 dB', True, 'La intensidad baja a 1/4: \\(10\\log4\\approx6\\).'),
            ('A la mitad', False, 'Los dB no van así.'),
            ('3 dB', False, 'Eso sería intensidad mitad.'),
            ('A la cuarta parte', False, 'Eso le pasa a la intensidad, no al nivel.')]),
        dict(q='Una onda pasa del aire al agua. ¿Qué no cambia?', o=[
            ('La frecuencia', True, 'La impone la fuente.'),
            ('La velocidad', False, 'Depende del medio.'),
            ('La longitud de onda', False, 'Cambia con la velocidad.'),
            ('Todas cambian', False, 'La frecuencia se mantiene.')]),
        dict(q='Dos puntos separados media longitud de onda vibran…', o=[
            ('En oposición de fase', True, '\\(\\Delta\\varphi=\\pi\\).'),
            ('En fase', False, 'Haría falta λ entera.'),
            ('Con desfase π/2', False, 'Eso es λ/4.'),
            ('Sin relación', False, 'El desfase es fijo.')]),
    ],
    trucos=['Identifica \\(A\\), \\(\\omega\\) y \\(k\\) leyendo la ecuación antes de calcular nada.', 'Con dB, pasa siempre a intensidades para sumar o comparar.', 'Usa el seno en radianes en la calculadora.'],
    errores=['Confundir la velocidad de propagación con la de vibración.', 'Sumar decibelios de dos fuentes.', 'Olvidar el \\(4\\pi r^2\\) de la esfera.'],
    videos=[('GGO6QhvAvoM', 'Ondas 2 · Ecuación matemática de la onda armónica', 'AntonioProfe'),
            ('GFIq6D-e_qM', 'Cómo resolver problemas de ondas sonoras (1)', 'Olga Murillo Fernández')],
    mas=r'''<p>Los murciélagos y los sónares de los barcos usan ecos de ultrasonidos para «ver». En medicina, las ecografías funcionan igual y el efecto Doppler permite medir la velocidad de la sangre.</p>''',
)
