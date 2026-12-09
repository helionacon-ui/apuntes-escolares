from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Ecuación', ['ajustada'], AC), ('Dato', ['g → mol', '(÷ M)'], C4), ('Proporción', ['coeficientes'], C2), ('Incógnita', ['mol → g', '(× M)'], C6)], label='Pasos de un cálculo estequiométrico', bw=110)
    rows = [('2 H₂ + O₂ → 2 H₂O', 'proporción en moles 2 : 1 : 2', AC), ('En masa', '4 g + 32 g → 36 g', C2), ('Limitante', 'el que se acaba primero', C4),
            ('En exceso', 'el que sobra', C5), ('Gases', 'proporción en volumen igual a la de moles (misma p y T)', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='Leer una ecuación')
    return [('Método', f1, 'Siempre se pasa por los moles.'),
            ('Interpretación', f2, 'Los coeficientes son proporciones de moles, no de gramos.')]


T = dict(
    n=6, id='estequiometria', titulo='Cálculos en las reacciones químicas', bloque='El cambio', saberes=['E2'],
    objetivo='Realizar cálculos estequiométricos masa-masa, con disoluciones y con reactivo limitante a partir de ecuaciones ajustadas, interpretando los coeficientes como proporciones de moles.',
    flash=[
        'Los coeficientes indican proporciones de moles.',
        'Método: gramos → moles → proporción → moles → gramos.',
        'Reactivo limitante: se acaba primero y decide cuánto producto sale.',
        'Con disoluciones: n = M · V.',
        'Con gases en las mismas condiciones, la proporción de volúmenes es la de moles.',
    ],
    cero=[
        'Una ecuación química es como una receta.',
        'Dice en qué proporción se combinan las sustancias.',
        'Con ella calculamos cuánto producto se obtiene.',
    ],
    fondo=[
        ('Interpretar la ecuación', r'''<p>En 2 H₂ + O₂ → 2 H₂O, dos moles de hidrógeno reaccionan con uno de oxígeno y forman dos de agua. En masa: 4 g + 32 g → 36 g (se conserva). Los coeficientes son proporciones de <b>moles</b>, no de gramos.</p>'''),
        ('Cálculo masa-masa', r'''<p>1) Ajusta la ecuación. 2) Pasa el dato a moles (n = m/M). 3) Usa la proporción de coeficientes. 4) Pasa el resultado a la unidad pedida. Ejemplo: ¿cuánto CO₂ produce la combustión de 16 g de metano? CH₄ + 2 O₂ → CO₂ + 2 H₂O. 16 g / 16 g/mol = 1 mol CH₄ → 1 mol CO₂ → 44 g.</p>'''),
        ('Reactivo limitante', r'''<p>Si los reactivos no están en la proporción justa, uno se agota antes: el <b>limitante</b>. Es como hacer bocadillos: con 10 panes y 6 lonchas solo salen 6 bocadillos. Se calcula cuánto producto daría cada reactivo y el que da menos es el limitante.</p>
<div class="box trap"><b>Cuidado</b> El limitante no es siempre el que tiene menos gramos: compara moles divididos por su coeficiente.</div>'''),
    ],
    reel='fq4-t6-esteq', sim=('esteq', 'Reactivo limitante', 'Elige las masas de hidrógeno y oxígeno: verás quién se acaba primero, cuánta agua se forma y cuánto reactivo sobra.'),
    ejemplos=[
        dict(t='Masa-masa', enun='¿Qué masa de agua se forma al quemar 8 g de hidrógeno? (2 H₂ + O₂ → 2 H₂O)',
             sol='<p>8 g / 2 g/mol = 4 mol H₂ → 4 mol H₂O → 4 · 18 = 72 g.</p><p class="sol-ok">72 g.</p>'),
        dict(t='Limitante', enun='Reaccionan 4 g de H₂ con 48 g de O₂. ¿Cuál es el limitante?',
             sol='<p>H₂: 2 mol (necesita 1 mol O₂). O₂: 1,5 mol. Sobra O₂: el limitante es el <b>H₂</b>. Se forman 2 mol de agua, 36 g.</p><p class="sol-ok">H₂ limitante.</p>'),
        dict(t='Disolución', enun='¿Cuántos gramos de cinc reaccionan con 100 mL de HCl 2 M? (Zn + 2 HCl → ZnCl₂ + H₂; Zn = 65,4)',
             sol='<p>n HCl = 2 · 0,1 = 0,2 mol → 0,1 mol Zn → 6,54 g.</p><p class="sol-ok">6,5 g.</p>'),
    ],
    test=[
        dict(q='En N₂ + 3 H₂ → 2 NH₃, por cada mol de N₂ se forman…', o=[
            ('2 mol de NH₃', True, 'Según los coeficientes.'),
            ('1 mol', False, 'No.'),
            ('3 mol', False, 'Eso es el H₂ que reacciona.'),
            ('6 mol', False, 'No.')]),
        dict(q='El reactivo limitante es el que…', o=[
            ('se agota primero', True, 'Decide la cantidad de producto.'),
            ('tiene más masa', False, 'No necesariamente.'),
            ('sobra', False, 'Ese está en exceso.'),
            ('es un gas', False, 'No.')]),
        dict(q='Para pasar de gramos a moles se…', o=[
            ('divide entre la masa molar', True, 'n = m/M.'),
            ('multiplica por la masa molar', False, 'Es al revés.'),
            ('multiplica por Avogadro', False, 'Eso da partículas.'),
            ('divide entre el volumen', False, 'No.')]),
        dict(q='En una disolución 0,5 M, en 2 L hay…', o=[
            ('1 mol de soluto', True, '0,5 · 2.'),
            ('0,25 mol', False, 'No.'),
            ('4 mol', False, 'No.'),
            ('0,5 mol', False, 'Eso sería en 1 L.')]),
    ],
    trucos=['Todo camino pasa por los moles.', 'Escribe debajo de cada sustancia sus moles.', 'Limitante: moles ÷ coeficiente; el menor gana.'],
    errores=['Usar los coeficientes como proporción de gramos.', 'No ajustar antes de calcular.', 'Elegir el limitante por masa.'],
    videos=[('_rts32wOiv0', 'Estequiometría: reactivo limitante y rendimiento', 'EL PROFE DH - QUÍMICA')],
    mas=r'''<p>Calcula cuánto CO₂ emite un coche que gasta 5 L de gasolina a los 100 km (densidad 0,75 kg/L; aproxímala como octano, C₈H₁₈).</p>''',
)
