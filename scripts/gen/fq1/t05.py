from svgs import *
from ._fig import tabla, caja


def figs():
    b = arrow_defs()
    pasos = [('1. Ajustar', 'la ecuación'), ('2. Pasar a moles', 'n = m/M, pV = nRT, M·V'), ('3. Proporción', 'coeficientes'), ('4. Volver', 'a g, L o partículas')]
    for i, (t, s) in enumerate(pasos):
        x = 10 + i * 133
        b += caja(x, 50, 118, 70, t, [s], [AC, C2, C3, C4][i], 11.5)
        if i < 3:
            b += line(x + 120, 85, x + 131, 85, FG, 2, arrow=True)
    b += txt(270, 160, 'CH₄ + 2 O₂ → CO₂ + 2 H₂O', FG, 15, 'middle', True)
    b += txt(270, 186, '32 g CH₄ = 2 mol → 2 mol CO₂ = 88 g', C4, 13.5, 'middle')
    f1 = svg(540, 205, b, 'Los cuatro pasos de un cálculo estequiométrico')
    P = Plot(420, 260, (0, 10.5), (0, 80), pad=40)
    P.axes(xt=[2, 4, 6, 8, 10], yt=[20, 40, 60, 80], xl='g de H₂ (con 64 g de O₂)', yl='g de H₂O')
    P.curve(lambda x: min(x * 18.015 / 2.016, 72.06), 0, 10.3, c=AC)
    P.seg(8.06, 0, 8.06, 72.06, C2, 1.5, dash=True)
    P.label(8.06, 76, 'estequiométrico', C2, 12, 'middle')
    P.label(3.2, 52, 'limita H₂', AC, 12.5, 'middle'); P.label(9.5, 64, 'limita O₂', C4, 12.5, 'middle')
    f2 = P.render('Masa de agua formada según el hidrógeno añadido')
    return [('Método', f1, 'Siempre por moles: los coeficientes relacionan moles, no gramos.'),
            ('Reactivo limitante', f2, 'Por encima de 8,06 g de H₂ el oxígeno se acaba y el agua ya no aumenta.')]


T = dict(
    n=5, id='esteq', titulo='Estequiometría de las reacciones', bloque='Química', saberes=['B1', 'B2'],
    objetivo='Ajustar ecuaciones químicas, hacer cálculos estequiométricos con masas, volúmenes y disoluciones, y aplicar los conceptos de reactivo limitante, pureza y rendimiento.',
    flash=[
        'Los coeficientes de la ecuación ajustada son proporciones de moles.',
        'Reactivo limitante: el que se acaba primero; marca la cantidad de producto.',
        'Rendimiento = cantidad real / cantidad teórica · 100.',
        'Pureza: solo la parte pura del reactivo reacciona.',
        'Tipos: síntesis, descomposición, sustitución, combustión, ácido-base, redox, precipitación.',
    ],
    cero=[
        'Una reacción es una receta: cambian las sustancias pero no los átomos.',
        'Ajustar es conseguir el mismo número de átomos de cada clase a los dos lados.',
        'Si te faltan huevos, haces menos tortillas aunque sobre patata: eso es el reactivo limitante.',
    ],
    fondo=[
        ('Ajuste y significado', r'''<p>En \(\text{CH}_4+2\,\text{O}_2\to\text{CO}_2+2\,\text{H}_2\text{O}\) se lee: 1 mol de metano reacciona con 2 mol de oxígeno y da 1 mol de CO₂ y 2 de agua. Se ajusta por tanteo empezando por el elemento que aparece en menos sustancias, y dejando H y O para el final. La masa se conserva (Lavoisier): 16 + 64 = 44 + 36 g.</p>'''),
        ('Cálculos estequiométricos', r'''<p>El método: ajustar, pasar los datos a moles, aplicar la proporción y volver a la magnitud pedida. ¿Qué masa de CO₂ se forma al quemar 32 g de metano? \(n=32/16{,}04=1{,}995\) mol de CH₄ → 1,995 mol de CO₂ → \(1{,}995\cdot44{,}01=87{,}8\) g. Si el dato es un gas, se usa \(pV=nRT\); si es una disolución, \(n=M\cdot V\).</p>'''),
        ('Limitante, pureza y rendimiento', r'''<p>Con 10 g de H₂ (4,96 mol) y 64 g de O₂ (2 mol) para formar agua (\(2\,\text{H}_2+\text{O}_2\to2\,\text{H}_2\text{O}\)): el O₂ necesitaría solo 4 mol de H₂, así que <b>el O₂ es limitante</b> y sobra H₂. Se forman 4 mol de agua = 72,06 g. Si una caliza tiene un 80 % de CaCO₃, de 100 g solo reaccionan 80. Si un proceso da 60 g de producto cuando la teoría predice 75, el rendimiento es 80 %.</p>'''),
        ('Tipos de reacciones e industria', r'''<p>Ácido-base (neutralización), redox (combustiones, corrosión), precipitación, síntesis y descomposición. La química industrial aplica la estequiometría a gran escala: el valle de Escombreras, en Cartagena, alberga una refinería y plantas químicas y energéticas, donde cada tonelada de producto se calcula con estas proporciones. La química verde busca reacciones con alto rendimiento y pocos residuos.</p>
<div class="box trap"><b>Cuidado</b> El reactivo limitante no es el que tiene menos gramos, sino el que se acaba primero según la proporción de moles.</div>'''),
    ],
    reel='f1-t5-esteq', sim=('esteq', 'Reactivo limitante', 'Elige las masas de hidrógeno y oxígeno: verás quién se acaba primero, cuánta agua se forma y cuánto reactivo sobra.'),
    ejemplos=[
        dict(t='Masa de producto', enun='¿Qué masa de CO₂ se obtiene al quemar 32 g de metano?',
             sol=r'''<p>1,995 mol CH₄ → 1,995 mol CO₂ (proporción 1 : 1).</p><p class="sol-ok">87,8 g de CO₂.</p>'''),
        dict(t='Reactivo limitante', enun='Se hacen reaccionar 10 g de H₂ con 64 g de O₂. ¿Cuál es el limitante y cuánta agua se forma?',
             sol=r'''<p>4,96 mol H₂ y 2 mol O₂. Para 2 mol O₂ hacen falta 4 mol H₂: hay de sobra. Limita el O₂.</p><p class="sol-ok">Limitante O₂; 4 mol de agua = 72,06 g; sobran 0,96 mol de H₂ (1,94 g).</p>'''),
        dict(t='Volumen de gas', enun='¿Qué volumen de CO₂, medido a 25 °C y 1 atm, se desprende al descomponer 20 g de CaCO₃ (CaCO₃ → CaO + CO₂)?',
             sol=r'''<p>\(n=20/100=0{,}2\) mol de CO₂. \(V=\frac{0{,}2\cdot0{,}082\cdot298}{1}\).</p><p class="sol-ok">4,89 L.</p>'''),
    ],
    test=[
        dict(q='Ajusta: _ Al + _ O₂ → _ Al₂O₃', o=[('4, 3, 2', True, '4 Al y 6 O a cada lado.'), ('2, 3, 1', False, 'O no cuadra.'), ('1, 1, 1', False, 'No.'), ('4, 3, 1', False, 'Al no cuadra.')]),
        dict(q='El reactivo limitante es…', o=[('el que se consume por completo', True, 'Marca el producto.'), ('el de menor masa', False, 'No necesariamente.'), ('el que sobra', False, 'Es el excedente.'), ('el catalizador', False, 'No.')]),
        dict(q='Teóricos 50 g, obtenidos 40 g. Rendimiento:', o=[('80 %', True, '40/50.'), ('125 %', False, 'Al revés.'), ('40 %', False, 'No.'), ('10 %', False, 'No.')]),
        dict(q='En una ecuación ajustada se conserva…', o=[('el número de átomos de cada elemento', True, 'Y la masa.'), ('el número de moléculas', False, 'No siempre.'), ('el número de moles', False, 'No siempre.'), ('el volumen', False, 'No.')]),
    ],
    trucos=['Haz una tabla: inicial, reacciona, final.', 'Para el limitante divide los moles de cada reactivo entre su coeficiente: el menor limita.', 'Aplica la pureza al reactivo y el rendimiento al producto.'],
    errores=['Usar proporciones de gramos en lugar de moles.', 'Olvidar ajustar la ecuación.', 'Aplicar el rendimiento dos veces.'],
    videos=[('_rts32wOiv0', 'Estequiometría: reactivo limitante y rendimiento', 'EL PROFE DH - QUÍMICA')],
    mas=r'''<p>La «economía atómica» mide qué fracción de los átomos de los reactivos acaba en el producto deseado. Calcula la de la síntesis del amoníaco y compárala con una reacción que dé subproductos.</p>''',
)
