from svgs import *
import math


def figs():
    P = Plot(400, 270, (0, 2), (-1.3, 1.3), 34).axes([0.5, 1, 1.5, 2], [-1, 1], 't / T', '')
    P.curve(lambda t: math.cos(2 * math.pi * t), 0, 2, AC, 3).curve(lambda t: -math.sin(2 * math.pi * t), 0, 2, C6, 2.5).curve(lambda t: -math.cos(2 * math.pi * t), 0, 2, C4, 2.5, dash='6 4')
    P.label(0.03, 1.17, 'x', AC, 14, bold=True, anchor='start').label(0.3, -1.17, 'v', C6, 14, bold=True).label(0.55, 1.17, 'a', C4, 14, bold=True)
    f1 = P.render('Posición, velocidad y aceleración de un oscilador armónico')
    P = Plot(400, 250, (-1.2, 1.2), (0, 1.2), 34).axes([-1, 1], [], 'x / A', 'E / E_total')
    P.curve(lambda x: x * x, -1, 1, C4, 3).curve(lambda x: 1 - x * x, -1, 1, C6, 3).seg(-1, 1, 1, 1, AC, 2.5)
    P.label(0.85, 0.55, 'Ep', C4, 14, bold=True).label(0, 0.88, 'Ec', C6, 14, bold=True).label(0, 1.07, 'E = ½kA²', AC, 14, bold=True)
    f2 = P.render('Energías cinética y potencial en el movimiento armónico simple')
    return [('x, v y a', f1, 'La velocidad es máxima en el centro y la aceleración en los extremos; la aceleración siempre apunta al centro.'),
            ('La energía se conserva', f2, 'La energía pasa de cinética a potencial y vuelve, pero su suma es siempre \\(\\frac12kA^2\\).')]


T = dict(
    n=6, id='mas', titulo='Movimiento armónico simple', bloque='Vibraciones y ondas', saberes=['C1'],
    objetivo='Escribir y usar las ecuaciones del movimiento armónico simple, calcular velocidad, aceleración y energía, y estudiar el oscilador masa-muelle y el péndulo simple.',
    flash=[
        '\\(x=A\\sin(\\omega t+\\varphi_0)\\); \\(\\omega=2\\pi f=\\frac{2\\pi}{T}\\).',
        '\\(v=A\\omega\\cos(\\omega t+\\varphi_0)\\), \\(v=\\pm\\omega\\sqrt{A^2-x^2}\\); \\(a=-\\omega^2x\\).',
        'Muelle: \\(\\omega=\\sqrt{k/m}\\). Péndulo: \\(T=2\\pi\\sqrt{L/g}\\).',
        'Energía: \\(E=\\frac12kA^2\\), \\(E_p=\\frac12kx^2\\).',
        'Máximos: \\(v_{max}=A\\omega\\), \\(a_{max}=A\\omega^2\\).',
    ],
    cero=[
        'Un columpio, un muelle con una pesa o la cuerda de una guitarra van y vuelven siempre igual: oscilan. Cuando la fuerza que los devuelve al centro es proporcional a lo que se han separado, el movimiento es armónico simple.',
        'Ese movimiento se describe con una función seno, como la sombra de un punto que gira en un círculo. La amplitud dice cuánto se separa y la frecuencia cuántas veces oscila por segundo.',
        'Es importante porque casi cualquier vibración pequeña (un edificio en un terremoto, un átomo en un sólido) se comporta así.',
    ],
    fondo=[
        ('Ecuaciones del MAS', r'''<div class="eqd">\[x=A\sin(\omega t+\varphi_0)\qquad v=A\omega\cos(\omega t+\varphi_0)\qquad a=-A\omega^2\sin(\omega t+\varphi_0)=-\omega^2x\]</div><p>La fase inicial \(\varphi_0\) se saca de la posición en \(t=0\): si empieza en el extremo positivo, \(\varphi_0=\pi/2\).</p>'''),
        ('Dinámica: muelle y péndulo', r'''<p>Ley de Hooke: \(F=-kx\). Con \(F=ma=-m\omega^2x\Rightarrow\omega=\sqrt{\frac km}\), \(T=2\pi\sqrt{\frac mk}\).</p><p>Péndulo simple con oscilaciones pequeñas: \(T=2\pi\sqrt{\frac Lg}\) (no depende de la masa).</p>'''),
        ('Energía', r'''<div class="eqd">\[E_c=\frac12k(A^2-x^2)\qquad E_p=\frac12kx^2\qquad E=\frac12kA^2=\frac12m\omega^2A^2\]</div>
<div class="box key"><b>Idea clave</b> Para duplicar la amplitud hay que dar cuatro veces más energía.</div>
<div class="box trap"><b>Cuidado</b> El periodo de un muelle no depende de la amplitud ni de \(g\); el del péndulo sí depende de \(g\).</div>'''),
    ],
    reel='f-t6-mas', sim=('mas', 'Oscilador masa-muelle', 'Cambia k, m y la amplitud: verás la pesa oscilar y cómo se reparten la energía cinética y la potencial.'),
    ejemplos=[
        dict(t='Muelle', enun=r'Una masa de 0,5 kg cuelga de un muelle de \(k=200\) N/m y oscila con amplitud 10 cm. Calcula \(\omega\), \(T\), \(v_{max}\), \(a_{max}\) y la energía.',
             sol=r'''<p>\(\omega=\sqrt{200/0{,}5}=20\) rad/s; \(T=2\pi/20\approx0{,}314\) s; \(v_{max}=0{,}1\cdot20=2\) m/s; \(a_{max}=0{,}1\cdot400=40\ \mathrm{m/s^2}\); \(E=\frac12\cdot200\cdot0{,}01=1\) J.</p><p class="sol-ok">20 rad/s · 0,314 s · 2 m/s · 40 m/s² · 1 J.</p>'''),
        dict(t='Velocidad a mitad de camino', enun=r'Con el mismo muelle, ¿qué velocidad lleva la masa cuando está a 5 cm del equilibrio?',
             sol=r'''<p>\(v=\omega\sqrt{A^2-x^2}=20\sqrt{0{,}01-0{,}0025}\).</p><p class="sol-ok">\(v\approx1{,}73\) m/s (el 87 % de la máxima).</p>'''),
        dict(t='Péndulo', enun=r'¿Cuál es el periodo de un péndulo de 1 m en Cartagena (\(g=9{,}8\ \mathrm{m/s^2}\))?',
             sol=r'''<p>\(T=2\pi\sqrt{1/9{,}8}\).</p><p class="sol-ok">\(T\approx2{,}01\) s: cada oscilación de ida dura casi un segundo, por eso se usó en los relojes.</p>'''),
    ],
    test=[
        dict(q='La aceleración de un MAS es máxima…', o=[
            ('En los extremos', True, '\\(a=-\\omega^2x\\).'),
            ('En el centro', False, 'Allí es cero.'),
            ('Siempre igual', False, 'Depende de x.'),
            ('Cuando v es máxima', False, 'Entonces a = 0.')]),
        dict(q='Si se cuadruplica la masa de un oscilador de muelle, su periodo…', o=[
            ('Se duplica', True, '\\(T\\propto\\sqrt m\\).'),
            ('Se cuadruplica', False, 'Va con la raíz.'),
            ('Se reduce a la mitad', False, 'Aumenta.'),
            ('No cambia', False, 'Depende de m.')]),
        dict(q='Si se duplica la amplitud, la energía…', o=[
            ('Se cuadruplica', True, '\\(E\\propto A^2\\).'),
            ('Se duplica', False, 'Va con el cuadrado.'),
            ('No cambia', False, 'Depende de A.'),
            ('Se reduce', False, 'Aumenta.')]),
        dict(q='El periodo de un péndulo en la Luna es…', o=[
            ('Mayor que en la Tierra', True, 'g es menor.'),
            ('Menor', False, 'T crece si g baja.'),
            ('Igual', False, 'Depende de g.'),
            ('Infinito', False, 'Hay gravedad lunar.')]),
    ],
    trucos=['Comprueba la fase inicial sustituyendo \\(t=0\\).', 'Calcula todo con \\(\\omega\\) en rad/s, no en Hz.', 'Si te dan la energía y la amplitud, sacas k directamente.'],
    errores=['Confundir f y ω (difieren en 2π).', 'Usar la calculadora en grados con funciones trigonométricas de \\(\\omega t\\).', 'Pensar que el periodo depende de la amplitud.'],
    videos=[('GjTm7JcNynE', 'MAS: ejercicios de energía del movimiento armónico simple', 'Beto-FM'),
            ('4pjbv3PjSRM', 'Ejercicio 1 · Movimiento armónico simple', 'AntonioProfe')],
    mas=r'''<p>En el año 2000 el Millennium Bridge de Londres empezó a balancearse al cruzarlo la gente: los pasos entraron en resonancia con el puente. En la PAU de Murcia de 2025 se modelizó un puente como un enorme muelle de \(k=10^8\) N/m.</p>''',
)
