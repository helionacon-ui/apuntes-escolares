from svgs import *
import math


def figs():
    P = Plot(400, 260, (0, 10), (0, 1.25), 36).axes([2, 4, 6, 8], [0.5, 1], 'avance de la reacción', 'energía')
    P.curve(lambda x: 0.6 + 0.55 * math.exp(-((x - 5) / 1.2) ** 2) - 0.35 / (1 + math.exp(-(x - 5) * 1.5)), 0, 10, AC, 3)
    P.curve(lambda x: 0.6 + 0.25 * math.exp(-((x - 5) / 1.2) ** 2) - 0.35 / (1 + math.exp(-(x - 5) * 1.5)), 0, 10, C6, 2.5, dash='6 4')
    P.seg(1.2, 0.6, 1.2, 1.13, C4, 2, arrow=True).label(1.4, 0.9, 'Eₐ', C4, 15, 'start', True)
    P.seg(9, 0.6, 9, 0.26, C3, 2, arrow=True).label(8.8, 0.45, 'ΔH', C3, 14, 'end', True)
    P.label(5, 1.2, 'complejo activado', AC, 12, bold=True).label(6.6, 0.86, 'con catalizador', C6, 12, 'start', True)
    f1 = P.render('Diagrama de energía de una reacción con y sin catalizador')
    P = Plot(400, 250, (0, 100), (0, 1.1), 36).axes([30, 60, 90], [0.5, 1], 't (min)', '[A]/[A]₀')
    P.curve(lambda t: math.exp(-math.log(2) / 30 * t), 0, 100, AC, 3)
    P.seg(30, 0, 30, 0.5, MU, 1.2, '4 3').seg(60, 0, 60, 0.25, MU, 1.2, '4 3').dot(30, 0.5, C4, 4, 't½ = 30 min', 6, -8)
    f2 = P.render('Concentración frente al tiempo en una reacción de primer orden con semivida de 30 minutos')
    return [('Energía de activación', f1, 'Los reactivos tienen que superar una barrera. Un catalizador ofrece otro camino con la barrera más baja, pero no cambia ΔH.'),
            ('Primer orden', f2, 'En una reacción de primer orden la semivida es constante: cada 30 minutos queda la mitad.')]


T = dict(
    n=6, id='cinetica', titulo='Cinética química', bloque='Reacciones químicas', saberes=['B3'],
    objetivo='Definir y calcular la velocidad de reacción, obtener órdenes y constante de velocidad a partir de datos experimentales, y explicar con la teoría de colisiones el efecto de la temperatura, la concentración y los catalizadores.',
    flash=[
        'Velocidad: \\(v=-\\frac1a\\frac{d[A]}{dt}=\\frac1c\\frac{d[C]}{dt}\\) (mol·L⁻¹·s⁻¹).',
        'Ecuación de velocidad: \\(v=k[A]^\\alpha[B]^\\beta\\); los órdenes se obtienen de experimentos, no de los coeficientes.',
        'Unidades de k: orden 1 s⁻¹; orden 2 L·mol⁻¹·s⁻¹.',
        'Arrhenius: \\(k=Ae^{-E_a/RT}\\); \\(\\ln\\frac{k_2}{k_1}=\\frac{E_a}R\\left(\\frac1{T_1}-\\frac1{T_2}\\right)\\).',
        'Catalizador: baja \\(E_a\\), acelera en los dos sentidos, no cambia ΔH ni el equilibrio.',
    ],
    cero=[
        'Algunas reacciones son instantáneas (una explosión) y otras tardan años (el óxido en una barandilla de La Manga). La cinética estudia lo rápido que ocurren y de qué depende.',
        'Para reaccionar, las moléculas tienen que chocar con la orientación adecuada y con energía suficiente para superar una barrera, la energía de activación. Más concentración significa más choques; más temperatura, choques más energéticos.',
        'Los catalizadores, como las enzimas de nuestro cuerpo o el catalizador del tubo de escape, abren un atajo con una barrera más baja.',
    ],
    fondo=[
        ('Velocidad y ecuación de velocidad', r'''<div class="eqd">\[aA+bB\to cC\qquad v=-\frac1a\frac{d[A]}{dt}=k[A]^\alpha[B]^\beta\]</div><p>Para obtener el orden respecto de A, compara dos experimentos en los que solo cambie [A]: si al duplicar [A] la velocidad se multiplica por 4, el orden es 2.</p>
<div class="box trap"><b>Cuidado</b> Los órdenes no coinciden en general con los coeficientes estequiométricos (solo en reacciones elementales).</div>'''),
        ('Teoría de colisiones y Arrhenius', r'''<div class="eqd">\[k=A\,e^{-E_a/RT}\qquad\ln\frac{k_2}{k_1}=\frac{E_a}{R}\left(\frac1{T_1}-\frac1{T_2}\right)\]</div><p>Factores: naturaleza de los reactivos, concentración, temperatura, superficie de contacto (polvo frente a trozo) y catalizadores.</p>'''),
        ('Primer orden y semivida', r'''<div class="eqd">\[[A]=[A]_0e^{-kt}\qquad t_{1/2}=\frac{\ln2}{k}\]</div>
<div class="box key"><b>Idea clave</b> La desintegración radiactiva es una reacción de primer orden: la misma ecuación sirve para los isótopos médicos.</div>'''),
    ],
    reel='q-t6-cinetica', sim=('cinetica', 'Reacciones de orden 0, 1 y 2', 'Elige el orden, la constante y la concentración inicial: verás cómo baja [A], la velocidad inicial y la semivida.'),
    ejemplos=[
        dict(t='Órdenes a partir de datos', enun=r'Para \(\mathrm{2NO+O_2\to2NO_2}\): exp. 1 [NO] = 0,01, [O₂] = 0,01, v = \(2{,}5\cdot10^{-5}\); exp. 2 [NO] = 0,02, [O₂] = 0,01, v = \(1{,}0\cdot10^{-4}\); exp. 3 [NO] = 0,01, [O₂] = 0,02, v = \(5{,}0\cdot10^{-5}\) (mol/L y mol·L⁻¹·s⁻¹). Halla la ecuación de velocidad.',
             sol=r'''<p>1→2: [NO] ×2, v ×4 ⇒ orden 2 en NO. 1→3: [O₂] ×2, v ×2 ⇒ orden 1 en O₂. Orden total 3.</p><p>\(k=\frac{2{,}5\cdot10^{-5}}{(0{,}01)^2\cdot0{,}01}=25\ \mathrm{L^2\,mol^{-2}\,s^{-1}}\).</p><p class="sol-ok">\(v=25\,[\mathrm{NO}]^2[\mathrm{O_2}]\).</p>'''),
        dict(t='Efecto de la temperatura', enun=r'Una reacción tiene \(E_a=50\) kJ/mol. ¿Cuánto aumenta k al pasar de 25 °C a 35 °C?',
             sol=r'''<p>\(\ln\frac{k_2}{k_1}=\frac{50000}{8{,}314}\left(\frac1{298}-\frac1{308}\right)\approx0{,}655\).</p><p class="sol-ok">\(k_2/k_1\approx1{,}93\): casi se duplica con 10 °C más.</p>'''),
        dict(t='Semivida', enun=r'Una reacción de primer orden tiene \(k=0{,}0231\ \mathrm{min^{-1}}\). ¿Cuál es su semivida? ¿Qué fracción queda a los 90 minutos?',
             sol=r'''<p>\(t_{1/2}=\frac{\ln2}{0{,}0231}\approx30\) min. 90 min son 3 semividas.</p><p class="sol-ok">30 min; queda 1/8.</p>'''),
    ],
    test=[
        dict(q='Si v = k[A]²[B], al duplicar [A] la velocidad…', o=[
            ('Se multiplica por 4', True, '2² = 4.'),
            ('Se duplica', False, 'Es de orden 2 en A.'),
            ('Se multiplica por 8', False, 'Eso sería duplicar A y B.'),
            ('No cambia', False, 'Depende de [A].')]),
        dict(q='Un catalizador…', o=[
            ('Disminuye la energía de activación', True, 'Abre otro mecanismo.'),
            ('Cambia la constante de equilibrio', False, 'No desplaza el equilibrio.'),
            ('Hace la reacción más exotérmica', False, 'ΔH no cambia.'),
            ('Se consume en la reacción', False, 'Se recupera al final.')]),
        dict(q='Las unidades de k en una reacción de orden 2 son…', o=[
            ('L·mol⁻¹·s⁻¹', True, 'v / [ ]².'),
            ('s⁻¹', False, 'Eso es orden 1.'),
            ('mol·L⁻¹·s⁻¹', False, 'Eso es orden 0.'),
            ('Adimensional', False, 'Tiene unidades.')]),
        dict(q='Al moler un sólido la reacción va más rápido porque…', o=[
            ('Aumenta la superficie de contacto', True, 'Hay más choques.'),
            ('Baja la energía de activación', False, 'Eso lo hace un catalizador.'),
            ('Sube la temperatura', False, 'No necesariamente.'),
            ('Cambia el orden', False, 'No.')]),
    ],
    trucos=['Para órdenes, busca dos experimentos en los que solo cambie una concentración.', 'Pon R = 8,314 J/(mol·K) y Ea en J.', 'Comprueba k con los tres experimentos: debe salir igual.'],
    errores=['Tomar los coeficientes como órdenes.', 'Olvidar el signo menos en la velocidad de desaparición.', 'Poner Ea en kJ con R en J.'],
    videos=[('jMMYwHG68Ts', 'Cinética química: trucos y ejercicios de exámenes', 'profesor10demates'),
            ('FDNVY60wIz0', 'Orden de reacción: ejercicio EBAU de cinética', 'Javier Valdés Gómez')],
    mas=r'''<p>El catalizador de tres vías de los coches convierte CO, hidrocarburos y óxidos de nitrógeno en CO₂, H₂O y N₂ en milésimas de segundo gracias a platino, paladio y rodio.</p>''',
)
