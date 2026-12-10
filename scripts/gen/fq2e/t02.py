from svgs import *
from ._fig import tabla


def figs():
    b = ''
    import random
    random.seed(3)
    for k, (t, c, sep, desorden) in enumerate([('Sólido', AC, 14, 0), ('Líquido', C2, 15, 3), ('Gas', C4, 34, 1)]):
        x0 = 20 + k * 140
        b += f'<rect x="{x0}" y="20" width="120" height="120" rx="8" fill="none" stroke="{c}" stroke-width="2"/>'
        if k < 2:
            for i in range(7):
                for j in range(7 if k == 0 else 5):
                    dx = random.uniform(-desorden, desorden); dy = random.uniform(-desorden, desorden)
                    b += f'<circle cx="{x0 + 18 + i * sep + dx:.1f}" cy="{(128 - j * sep if k == 0 else 128 - j * 15) + dy:.1f}" r="6" fill="{c}" opacity=".6"/>'
        else:
            for i in range(10):
                b += f'<circle cx="{x0 + random.uniform(12, 108):.1f}" cy="{random.uniform(32, 128):.1f}" r="6" fill="{c}" opacity=".6"/>'
        b += txt(x0 + 60, 160, t, c, 13, 'middle', True)
    f1 = svg(440, 172, b, 'Modelo de partículas de los tres estados')
    rows = [('Boyle', 'T constante: P · V = constante', AC), ('Charles', 'P constante: V / T = constante', C2), ('Gay-Lussac', 'V constante: P / T = constante', C3),
            ('Combinada', 'P₁V₁ / T₁ = P₂V₂ / T₂ (T en kelvin)', C4), ('Kelvin', 'T (K) = t (°C) + 273', MU)]
    f2 = tabla(rows, x2=130, size=12.5, label='Leyes de los gases')
    return [('Sólido, líquido y gas', f1, 'En el sólido las partículas vibran en posiciones fijas; en el líquido se deslizan; en el gas se mueven libres y separadas.'),
            ('Leyes de los gases', f2, 'La temperatura siempre en kelvin: a 0 K las partículas tendrían la mínima agitación posible.')]


T = dict(
    n=2, id='materia', titulo='La materia: estados y gases', bloque='La materia', saberes=['B0', 'A1'],
    objetivo='Describir las propiedades de la materia y la densidad, explicar los estados y los cambios de estado con la teoría cinético-molecular, y aplicar las leyes de los gases.',
    flash=[
        'Propiedades generales (masa, volumen) y específicas (densidad, temperatura de fusión…).',
        r'Densidad: \(d=\frac{m}{V}\) (kg/m³ o g/cm³).',
        'Teoría cinético-molecular: la materia está formada por partículas en movimiento.',
        'Cambios de estado: fusión, solidificación, vaporización, condensación, sublimación.',
        'Gases: P·V = cte (T fija); V/T = cte (P fija); P/T = cte (V fija), con T en K.',
    ],
    cero=[
        'Materia es todo lo que tiene masa y ocupa un lugar.',
        'Calentar hace que las partículas se muevan más deprisa.',
        'Mientras una sustancia pura cambia de estado, su temperatura no cambia.',
    ],
    fondo=[
        ('Propiedades y densidad', r'''<p>La <b>densidad</b> indica cuánta masa hay en cada unidad de volumen: agua 1 g/cm³, aceite 0,92 g/cm³, hierro 7,9 g/cm³. Un cuerpo flota en un líquido si su densidad media es menor. El agua del Mar Menor es más salada y densa que la del Mediterráneo, por eso se flota con más facilidad.</p>'''),
        ('Teoría cinética y cambios de estado', r'''<p>Al calentar un sólido, sus partículas vibran más hasta que se separan de sus posiciones: <b>fusión</b> (el hielo a 0 °C). Si seguimos, escapan del líquido: <b>vaporización</b>, que puede ser por <b>evaporación</b> (en la superficie, a cualquier temperatura) o <b>ebullición</b> (en todo el líquido, a 100 °C para el agua a nivel del mar). En la gráfica de calentamiento aparecen <b>tramos horizontales</b> durante los cambios de estado.</p>'''),
        ('Leyes de los gases', r'''<p>La <b>presión</b> de un gas se debe a los choques de las partículas contra las paredes. Si reducimos el volumen a la mitad sin cambiar la temperatura, la presión se duplica (<b>Boyle</b>). Si calentamos un gas a presión constante, se dilata (<b>Charles</b>): por eso un globo crece al sol. Si lo calentamos en un recipiente rígido, aumenta la presión (<b>Gay-Lussac</b>): nunca calientes un aerosol.</p>
<div class="box trap"><b>Cuidado</b> En las leyes de los gases la temperatura va en kelvin: 27 °C son 300 K.</div>'''),
    ],
    reel='fq2-t2-materia', sim=('gases', 'Gas en un cilindro', 'Mueve el émbolo y la temperatura: verás las partículas, la presión y qué ley de los gases se cumple.'),
    ejemplos=[
        dict(t='Densidad', enun='Una piedra de 156 g desplaza 20 cm³ de agua en una probeta. ¿Cuál es su densidad? ¿Flota?',
             sol=r'''<p>\(d=\frac{156}{20}\).</p><p class="sol-ok">7,8 g/cm³: se hunde (probablemente contiene hierro).</p>'''),
        dict(t='Boyle', enun='Un gas ocupa 6 L a 1 atm. ¿Qué volumen ocupará a 3 atm sin cambiar la temperatura?',
             sol=r'''<p>\(P_1V_1=P_2V_2\Rightarrow V_2=\frac{1\cdot6}{3}\).</p><p class="sol-ok">2 L.</p>'''),
        dict(t='Charles', enun='Un globo tiene 2 L a 27 °C. ¿Qué volumen tendrá a 57 °C a la misma presión?',
             sol=r'''<p>\(T_1=300\) K, \(T_2=330\) K; \(V_2=2\cdot\frac{330}{300}\).</p><p class="sol-ok">2,2 L.</p>'''),
    ],
    test=[
        dict(q='El paso directo de sólido a gas se llama…', o=[
            ('sublimación', True, 'Como el hielo seco.'),
            ('fusión', False, 'Es de sólido a líquido.'),
            ('evaporación', False, 'Es de líquido a gas.'),
            ('condensación', False, 'Es de gas a líquido.')]),
        dict(q='Durante la fusión del hielo, la temperatura…', o=[
            ('se mantiene constante', True, 'La energía se usa en separar partículas.'),
            ('sube', False, 'No mientras dura el cambio.'),
            ('baja', False, 'No.'),
            ('oscila', False, 'No.')]),
        dict(q='Si se duplica la presión de un gas a T constante, el volumen…', o=[
            ('se reduce a la mitad', True, 'Ley de Boyle.'),
            ('se duplica', False, 'Es al revés.'),
            ('no cambia', False, 'No.'),
            ('se cuadruplica', False, 'No.')]),
        dict(q='20 °C en kelvin son…', o=[
            ('293 K', True, '20 + 273.'),
            ('253 K', False, 'Se suma, no se resta.'),
            ('20 K', False, 'No.'),
            ('68 K', False, 'Eso parece una conversión a °F mal hecha.')]),
    ],
    trucos=['Densidad: «cuánto pesa cada cm³».', 'Gases: pasa siempre a kelvin.', 'Los tramos planos de la gráfica son cambios de estado.'],
    errores=['Usar °C en las leyes de los gases.', 'Confundir evaporación y ebullición.', 'Pensar que los objetos pesados siempre se hunden.'],
    videos=[('V8LLXr_81Ak', 'Leyes de los gases (3.º ESO)', 'Antonio José González Pareja')],
    mas=r'''<p>Pon un globo poco inflado en el cuello de una botella vacía y mete la botella en agua caliente y después en agua con hielo. Explica lo que ocurre con la teoría cinética y la ley de Charles.</p>''',
)
