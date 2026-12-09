from svgs import *
import math


def figs():
    x = 25 / 23 - 5 * math.sqrt(2) / 23
    P = Plot(400, 260, (0, 10), (0, 1.8), 38).axes([2, 4, 6, 8], [0.5, 1, 1.5], 't', 'mol/L')
    P.curve(lambda t: 1 - x * (1 - math.exp(-t / 1.4)), 0, 10, C4, 3)
    P.curve(lambda t: 2 * x * (1 - math.exp(-t / 1.4)), 0, 10, AC, 3)
    P.seg(5.5, 0, 5.5, 1.75, MU, 1.2, '4 3').label(5.7, 1.68, 'equilibrio', MU, 12, 'start')
    P.label(8.5, 1 - x + 0.1, 'H₂, I₂', C4, 13, bold=True).label(8.5, 2 * x - 0.12, 'HI', AC, 13, bold=True)
    f1 = P.render('Evolución de las concentraciones hasta el equilibrio de formación de yoduro de hidrógeno')
    b = arrow_defs()
    rows = [('Añadir reactivo', '→ hacia productos', C6), ('Quitar producto', '→ hacia productos', C6), ('Subir la presión', 'hacia menos moles de gas', AC), ('Subir T (exotérmica)', '← hacia reactivos', C4), ('Catalizador', 'no se desplaza', MU)]
    for k, (a, t, c) in enumerate(rows):
        y = 22 + k * 42
        b += f'<rect x="10" y="{y}" width="390" height="34" rx="8" fill="{c}" opacity=".12" stroke="{c}"/>' + txt(20, y + 22, a, FG, 14, 'start', True) + txt(390, y + 22, t, c, 14, 'end', True)
    f2 = svg(410, 240, b, 'Resumen del principio de Le Chatelier')
    return [('Llegada al equilibrio', f1, 'Con 1 mol/L de H₂ y de I₂ y Kc = 50, las concentraciones dejan de cambiar: [HI] ≈ 1,56 mol/L y quedan 0,22 mol/L de cada reactivo.'),
            ('Le Chatelier', f2, 'El sistema se desplaza para contrarrestar la perturbación. El catalizador solo hace que se llegue antes.')]


T = dict(
    n=7, id='equilibrio', titulo='Equilibrio químico', bloque='Reacciones químicas', saberes=['B4'],
    objetivo='Escribir y calcular Kc y Kp, relacionarlas, resolver problemas de equilibrio con el grado de disociación y aplicar el principio de Le Chatelier.',
    flash=[
        'Equilibrio dinámico: las dos reacciones siguen, a la misma velocidad.',
        '\\(K_c=\\frac{[C]^c[D]^d}{[A]^a[B]^b}\\) (solo gases y disoluciones; sólidos y líquidos puros no entran).',
        '\\(K_p=K_c(RT)^{\\Delta n}\\), con Δn = moles de gas productos − reactivos, R = 0,082.',
        'Cociente Q: si Q &lt; K avanza hacia productos; si Q &gt; K, hacia reactivos.',
        'Le Chatelier: el sistema contrarresta la perturbación. Solo la temperatura cambia K.',
    ],
    cero=[
        'Muchas reacciones no se completan: llega un momento en que los reactivos se transforman en productos y los productos vuelven a reactivos a la misma velocidad. Desde fuera parece que todo se ha parado.',
        'La constante de equilibrio indica hacia dónde está desplazado. Si K es muy grande, al final hay casi todo productos; si es muy pequeña, casi todo reactivos.',
        'Si cambias algo (añades reactivo, aprietas, calientas), el sistema se reajusta para compensar. Es el principio de Le Chatelier, clave en las fábricas de abonos como las del Valle de Escombreras.',
    ],
    fondo=[
        ('Constantes Kc y Kp', r'''<div class="eqd">\[aA+bB\rightleftharpoons cC+dD\qquad K_c=\frac{[C]^c[D]^d}{[A]^a[B]^b}\qquad K_p=K_c(RT)^{\Delta n}\]</div><p>Presiones parciales: \(p_i=\chi_iP_T\), con \(\chi_i=n_i/n_T\).</p>
<div class="box key"><b>Idea clave</b> En equilibrios heterogéneos (por ejemplo CaCO₃(s) ⇌ CaO(s) + CO₂(g)) solo entran los gases: \(K_p=p_{CO_2}\).</div>'''),
        ('Tabla de equilibrio y grado de disociación', r'''<p>Monta siempre la tabla <b>inicial / cambio / equilibrio</b> en moles y después divide por el volumen. El grado de disociación es \(\alpha=\frac{\text{moles disociados}}{\text{moles iniciales}}\).</p><div class="eqd">\[\mathrm{PCl_5\rightleftharpoons PCl_3+Cl_2}\qquad K_c=\frac{c\alpha^2}{1-\alpha}\]</div>'''),
        ('Principio de Le Chatelier', r'''<ul><li>Concentración: añadir una sustancia desplaza hacia el lado contrario.</li><li>Presión (o volumen): al aumentar P se favorece el lado con menos moles de gas.</li><li>Temperatura: al calentar se favorece el sentido endotérmico; es lo único que cambia K.</li><li>Catalizador o gas inerte a V constante: no desplazan.</li></ul>'''),
    ],
    reel='q-t7-equilibrio', sim=('equilibrio', 'Equilibrio A ⇌ 2B y Le Chatelier', 'Cambia Kc, la concentración inicial y el volumen: el simulador resuelve el equilibrio y muestra cómo se desplaza.'),
    ejemplos=[
        dict(t='Cálculo de concentraciones', enun=r'En un recipiente de 1 L a 448 °C se introducen 1 mol de H₂ y 1 mol de I₂. \(K_c=50\) para \(\mathrm{H_2+I_2\rightleftharpoons2HI}\). Halla las concentraciones en el equilibrio.',
             sol=r'''<p>\(\frac{(2x)^2}{(1-x)^2}=50\Rightarrow\frac{2x}{1-x}=\sqrt{50}=7{,}07\Rightarrow x=0{,}780\).</p><p class="sol-ok">[HI] = 1,56 mol/L; [H₂] = [I₂] = 0,22 mol/L.</p>'''),
        dict(t='Grado de disociación y Kp', enun=r'Para \(\mathrm{PCl_5\rightleftharpoons PCl_3+Cl_2}\) a 250 °C, \(K_c=0{,}042\). Se ponen 2 mol de PCl₅ en 2 L. Calcula α y \(K_p\).',
             sol=r'''<p>c = 1 mol/L: \(\frac{\alpha^2}{1-\alpha}=0{,}042\Rightarrow\alpha=0{,}185\).</p><p>\(\Delta n=1\): \(K_p=0{,}042\cdot0{,}082\cdot523=1{,}80\).</p><p class="sol-ok">α ≈ 18,5 %; Kp ≈ 1,80.</p>'''),
        dict(t='Síntesis de amoniaco', enun=r'\(\mathrm{N_2+3H_2\rightleftharpoons2NH_3}\), ΔH = −92,4 kJ. ¿Cómo aumentar el rendimiento?',
             sol=r'''<p>Exotérmica: temperatura baja favorece NH₃ (pero va lenta, por eso se usa catalizador y unos 450 °C). 4 moles de gas → 2: presión alta. Retirar el NH₃ licuándolo.</p><p class="sol-ok">Alta presión, temperatura moderada con catalizador y retirada del producto.</p>'''),
    ],
    test=[
        dict(q='En CaCO₃(s) ⇌ CaO(s) + CO₂(g), Kc es…', o=[
            ('[CO₂]', True, 'Los sólidos no entran.'),
            ('[CaO][CO₂]/[CaCO₃]', False, 'Los sólidos puros no aparecen.'),
            ('1/[CO₂]', False, 'El CO₂ es producto.'),
            ('[CaCO₃]', False, 'Es sólido.')]),
        dict(q='Si Q &gt; K, la reacción…', o=[
            ('Va hacia los reactivos', True, 'Sobran productos.'),
            ('Va hacia los productos', False, 'Eso es Q &lt; K.'),
            ('Está en equilibrio', False, 'Eso es Q = K.'),
            ('Se detiene', False, 'Nunca se detiene.')]),
        dict(q='Al aumentar la presión en N₂O₄(g) ⇌ 2NO₂(g)…', o=[
            ('Se desplaza hacia N₂O₄', True, 'Menos moles de gas.'),
            ('Se desplaza hacia NO₂', False, 'Ese lado tiene más moles.'),
            ('No se desplaza', False, 'Δn ≠ 0.'),
            ('Aumenta K', False, 'K solo depende de T.')]),
        dict(q='¿Qué cambia el valor de K?', o=[
            ('La temperatura', True, 'Es lo único.'),
            ('Un catalizador', False, 'Solo acelera.'),
            ('La presión', False, 'Desplaza, pero K no cambia.'),
            ('La concentración', False, 'Cambia Q, no K.')]),
    ],
    trucos=['Tabla inicial/cambio/equilibrio siempre en moles.', 'Si K es muy pequeña, aproxima 1 − α ≈ 1 y comprueba.', 'Δn cuenta solo los gases.'],
    errores=['Meter sólidos o el agua líquida en K.', 'Usar R = 8,314 en Kp con presiones en atm.', 'Creer que el catalizador desplaza el equilibrio.'],
    videos=[('Xs1_HGlkXVU', 'Equilibrio químico: ejercicios resueltos EBAU', 'profesor10demates'),
            ('9ro-VmVYzl4', 'Problemas de equilibrio químico: cálculo de Kc', 'Javi Abelo')],
    mas=r'''<p>Fritz Haber y Carl Bosch llevaron la síntesis del amoniaco a escala industrial a principios del siglo XX. Hoy los fertilizantes nitrogenados que salen de ese proceso alimentan a casi la mitad de la población mundial.</p>''',
)
