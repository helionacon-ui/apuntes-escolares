from svgs import *
import math


def figs():
    b = f'<rect x="0" y="130" width="410" height="120" fill="{AC}" opacity=".12"/>' + line(0, 130, 410, 130, MU, 1.5) + line(205, 20, 205, 240, MU, 1, '4 4')
    b += txt(30, 120, 'aire  n = 1', FG, 13, anchor='start') + txt(30, 160, 'agua  n = 1,33', FG, 13, anchor='start')
    i, r = math.radians(30), math.asin(math.sin(math.radians(30)) / 1.33)
    b += arrow_defs() + line(205 - 110 * math.tan(i), 20, 205, 130, C4, 3) + line(205, 130, 205 + 110 * math.tan(r), 240, C4, 3, arrow=True)
    b += line(205, 130, 205 + 110 * math.tan(i), 20, C4, 1.5, '5 4')
    b += txt(185, 90, '30°', C4, 13, bold=True) + txt(222, 185, '22,1°', C4, 13, bold=True, anchor='start')
    f1 = svg(410, 250, b, 'Un rayo pasa del aire al agua y se acerca a la normal')
    b = ''
    bands = [('γ', C5), ('X', C5), ('UV', C3), ('visible', C6), ('IR', C4), ('microondas', AC), ('radio', MU)]
    for k, (nm, c) in enumerate(bands):
        x = 15 + k * 55
        b += f'<rect x="{x}" y="60" width="52" height="50" rx="6" fill="{c}" opacity=".25" stroke="{c}"/>' + txt(x + 26, 90, nm, FG, 12 if len(nm) > 3 else 14, bold=True)
    b += arrow_defs() + line(20, 140, 390, 140, FG, 2, arrow=True) + txt(205, 160, 'λ creciente → frecuencia y energía menores', FG, 13)
    b += txt(205, 40, 'Espectro electromagnético (todas viajan a c en el vacío)', FG, 13, bold=True)
    f2 = svg(410, 180, b, 'Espectro electromagnético ordenado de mayor a menor frecuencia')
    return [('Refracción', f1, 'Al pasar a un medio más denso ópticamente, la luz va más despacio y se acerca a la normal.'),
            ('Espectro electromagnético', f2, 'Rayos gamma, X, ultravioleta, visible, infrarrojo, microondas y radio son la misma clase de onda con distinta frecuencia.')]


T = dict(
    n=8, id='luz', titulo='La luz: ondas electromagnéticas, reflexión y refracción', bloque='Vibraciones y ondas', saberes=['C4', 'C3'],
    objetivo='Describir la luz como onda electromagnética, ordenar el espectro, aplicar las leyes de la reflexión y la refracción (Snell), calcular el ángulo límite y explicar la dispersión.',
    flash=[
        'Onda EM: \\(\\vec E\\perp\\vec B\\perp\\) propagación; en el vacío \\(c=3\\cdot10^8\\) m/s.',
        'Índice: \\(n=\\frac cv\\); en un medio \\(\\lambda=\\frac{\\lambda_0}{n}\\) y \\(f\\) no cambia.',
        'Snell: \\(n_1\\sin\\theta_1=n_2\\sin\\theta_2\\).',
        'Ángulo límite (de \\(n_1&gt;n_2\\)): \\(\\sin\\theta_L=\\frac{n_2}{n_1}\\); por encima, reflexión total.',
        'Espectro (de más a menos frecuencia): γ, X, UV, visible, IR, microondas, radio.',
    ],
    cero=[
        'La luz es una onda formada por un campo eléctrico y otro magnético que se generan mutuamente. No necesita medio: por eso nos llega la luz del Sol a través del vacío.',
        'Cuando la luz pasa del aire al agua cambia de velocidad y se dobla: es la refracción. Por eso una cuchara parece rota en un vaso de agua.',
        'Si la luz intenta salir del agua al aire con mucha inclinación, no sale: se refleja entera. Así funcionan las fibras ópticas que llevan internet a casa.',
    ],
    fondo=[
        ('Ondas electromagnéticas', r'''<p>Maxwell predijo que un campo eléctrico variable crea uno magnético y viceversa, y que esa perturbación viaja a \(c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}\approx3\cdot10^8\) m/s. Son ondas transversales: \(\vec E\), \(\vec B\) y la dirección de propagación son perpendiculares entre sí.</p>'''),
        ('Reflexión y refracción', r'''<div class="eqd">\[\theta_i=\theta_r\qquad n_1\sin\theta_1=n_2\sin\theta_2\qquad n=\frac cv\]</div><p>Al entrar en un medio de mayor índice la luz se acerca a la normal. La frecuencia se conserva y la longitud de onda disminuye: \(\lambda=\lambda_0/n\).</p>
<div class="box key"><b>Idea clave</b> El índice depende un poco del color (dispersión): por eso un prisma separa la luz blanca y se forma el arcoíris.</div>'''),
        ('Reflexión total', r'''<p>Si la luz va de un medio de índice \(n_1\) a otro menor \(n_2\), existe un ángulo límite:</p><div class="eqd">\[\sin\theta_L=\frac{n_2}{n_1}\]</div><p>Para ángulos mayores toda la luz se refleja. El brillo del diamante (\(n\approx2{,}4\), \(\theta_L\approx25^\circ\)) se debe a esto.</p>
<div class="box trap"><b>Cuidado</b> No hay ángulo límite si la luz pasa a un medio de mayor índice.</div>'''),
    ],
    reel='f-t8-snell', sim=('snell', 'Ley de Snell y reflexión total', 'Cambia los índices y el ángulo de incidencia: verás el rayo refractado, el reflejado y cuándo aparece la reflexión total.'),
    ejemplos=[
        dict(t='Del aire al agua', enun=r'Un rayo incide desde el aire sobre el agua del Mar Menor (\(n=1{,}33\)) con 30°. ¿Con qué ángulo se refracta?',
             sol=r'''<p>\(\sin\theta_2=\frac{\sin30^\circ}{1{,}33}=0{,}376\).</p><p class="sol-ok">\(\theta_2\approx22{,}1^\circ\): se acerca a la normal.</p>'''),
        dict(t='Ángulo límite', enun=r'Halla el ángulo límite para la luz que sale del agua al aire.',
             sol=r'''<p>\(\sin\theta_L=\frac{1}{1{,}33}\).</p><p class="sol-ok">\(\theta_L\approx48{,}8^\circ\). Un buceador mirando hacia arriba ve el exterior dentro de un cono de ese ángulo.</p>'''),
        dict(t='Luz en el vidrio', enun=r'Luz de 600 nm (en el vacío) entra en un vidrio de \(n=1{,}5\). Calcula su velocidad, su longitud de onda y su frecuencia dentro.',
             sol=r'''<p>\(v=\frac{3\cdot10^8}{1{,}5}=2\cdot10^8\) m/s; \(\lambda=\frac{600}{1{,}5}=400\) nm; \(f=\frac{c}{\lambda_0}=5\cdot10^{14}\) Hz (igual que fuera).</p><p class="sol-ok">\(2\cdot10^8\) m/s · 400 nm · \(5\cdot10^{14}\) Hz.</p>'''),
    ],
    test=[
        dict(q='Ordenadas de mayor a menor frecuencia:', o=[
            ('Ultravioleta, visible, microondas', True, 'La frecuencia baja al aumentar λ.'),
            ('Microondas, visible, ultravioleta', False, 'Es el orden inverso.'),
            ('Visible, ultravioleta, microondas', False, 'El UV tiene más frecuencia que el visible.'),
            ('Todas tienen la misma', False, 'Lo que comparten es la velocidad en el vacío.')]),
        dict(q='Si el ángulo límite de un material en aire es 25°, la velocidad de la luz en él es…', o=[
            ('\\(c\\sin25^\\circ\\approx1{,}27\\cdot10^8\\) m/s', True, '\\(n=1/\\sin25^\\circ\\) y \\(v=c/n\\).'),
            ('\\(c/\\sin25^\\circ\\)', False, 'Sería mayor que c.'),
            ('\\(c\\cos25^\\circ\\)', False, 'Es con el seno.'),
            ('c', False, 'En un material es menor.')]),
        dict(q='Al entrar la luz en el agua, su longitud de onda…', o=[
            ('Disminuye', True, '\\(\\lambda=\\lambda_0/n\\).'),
            ('Aumenta', False, 'Al revés.'),
            ('No cambia', False, 'Lo que no cambia es la frecuencia.'),
            ('Se anula', False, 'No.')]),
        dict(q='La reflexión total puede ocurrir cuando la luz pasa…', o=[
            ('Del vidrio al aire', True, 'De mayor a menor índice.'),
            ('Del aire al vidrio', False, 'Siempre hay refracción.'),
            ('Del aire al agua', False, 'Va a mayor índice.'),
            ('En cualquier caso', False, 'Solo de mayor a menor n.')]),
    ],
    trucos=['Dibuja la normal antes de medir ángulos: se miden respecto a ella, no a la superficie.', 'Si \\(\\sin\\theta_2&gt;1\\), hay reflexión total.', 'Recuerda: la frecuencia la pone la fuente y no cambia.'],
    errores=['Medir los ángulos desde la superficie.', 'Calcular el ángulo límite al pasar a un medio más denso.', 'Cambiar la frecuencia al cambiar de medio.'],
    videos=[('RZXsME9wHes', 'Ondas electromagnéticas 4 · Reflexión total y ángulo límite', 'AntonioProfe'),
            ('FdNg39_asy4', 'Resumen de óptica física en 10 minutos', 'Estudia con Eleni')],
    mas=r'''<p>Los cables submarinos de fibra óptica que llegan a la costa mediterránea transportan casi todo el tráfico de internet entre continentes: la luz rebota miles de veces por reflexión total dentro de un hilo de vidrio más fino que un pelo.</p>''',
)
