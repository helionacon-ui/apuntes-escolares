from svgs import *


def figs():
    P = Plot(400, 260, (0, 1600), (-120, 200), 38).axes([400, 800, 1200, 1600], [-100, 0, 100, 200], 'T (K)', 'ΔG (kJ)')
    P.curve(lambda T: 178.3 - T * 0.1605, 0, 1600, C4, 3).curve(lambda T: -92.4 + T * 0.1987, 0, 1600, AC, 3)
    P.dot(1111, 0, C4, 5, 'T = 1111 K', -6, -30).dot(465, 0, AC, 5, '465 K', -10, -14)
    P.label(250, 160, 'CaCO₃ → CaO + CO₂', C4, 12, 'start', True).label(780, 120, 'síntesis de NH₃', AC, 12, 'start', True)
    f1 = P.render('Energía libre frente a la temperatura de dos reacciones')
    b = ''
    cells = [('ΔH &lt; 0, ΔS &gt; 0', 'siempre espontánea', C6), ('ΔH &gt; 0, ΔS &lt; 0', 'nunca espontánea', C4), ('ΔH &lt; 0, ΔS &lt; 0', 'espontánea a T baja', AC), ('ΔH &gt; 0, ΔS &gt; 0', 'espontánea a T alta', C3)]
    for k, (a, t, c) in enumerate(cells):
        x, y = 10 + (k % 2) * 200, 20 + (k // 2) * 100
        b += f'<rect x="{x}" y="{y}" width="190" height="88" rx="10" fill="{c}" opacity=".15" stroke="{c}"/>' + txt(x + 95, y + 35, a, FG, 14, bold=True) + txt(x + 95, y + 62, t, c, 14, bold=True)
    f2 = svg(410, 225, b, 'Espontaneidad según los signos de la entalpía y la entropía')
    return [('ΔG y temperatura', f1, 'La descomposición de la caliza solo es espontánea por encima de unos 1111 K; la síntesis del amoniaco, por debajo de unos 465 K.'),
            ('Cuatro casos', f2, 'Con \\(\\Delta G=\\Delta H-T\\Delta S\\), los signos de ΔH y ΔS deciden si la temperatura importa.')]


T = dict(
    n=5, id='espontaneidad', titulo='Entropía, energía libre y espontaneidad', bloque='Reacciones químicas', saberes=['B2'],
    objetivo='Predecir el signo de la variación de entropía, calcular ΔS° y ΔG° de una reacción y la temperatura a partir de la cual cambia su espontaneidad.',
    flash=[
        'Entropía S: medida del desorden (J/K·mol). Gas ≫ líquido &gt; sólido.',
        '\\(\\Delta S^\\circ_r=\\sum nS^\\circ(\\text{prod})-\\sum nS^\\circ(\\text{reac})\\). Los elementos <b>no</b> tienen S = 0.',
        'Gibbs: \\(\\Delta G=\\Delta H-T\\Delta S\\). Espontánea si \\(\\Delta G&lt;0\\).',
        'Temperatura de cambio: \\(T=\\frac{\\Delta H}{\\Delta S}\\) (mismas unidades).',
        'Espontánea no significa rápida: eso es cinética.',
    ],
    cero=[
        'Un cubito de hielo se funde solo en la mesa, pero el agua no se congela sola en verano. Hay procesos que ocurren espontáneamente en un sentido y no en el otro.',
        'Dos tendencias deciden: bajar de energía (desprender calor) y aumentar el desorden (la entropía). Cuando las dos van a favor, el proceso ocurre siempre; cuando van en contra, nunca; y cuando se enfrentan, decide la temperatura.',
        'La energía libre de Gibbs junta las dos tendencias en un solo número. Si es negativo, el proceso puede ocurrir por sí solo.',
    ],
    fondo=[
        ('Entropía y segundo principio', r'''<p>En un proceso espontáneo la entropía del universo aumenta. La de un sistema aumenta al pasar de sólido a líquido a gas, al disolver y, sobre todo, cuando aumentan los moles de gas.</p><div class="eqd">\[\Delta S^\circ_r=\sum n_pS^\circ_p-\sum n_rS^\circ_r\]</div>'''),
        ('Energía libre de Gibbs', r'''<div class="eqd">\[\Delta G=\Delta H-T\,\Delta S\qquad\Delta G^\circ_r=\sum n\Delta G^\circ_f(\mathrm{prod})-\sum n\Delta G^\circ_f(\mathrm{reac})\]</div>
<p>\(\Delta G&lt;0\): espontánea; \(\Delta G=0\): equilibrio; \(\Delta G&gt;0\): no espontánea (la inversa sí lo es).</p>
<div class="box trap"><b>Cuidado</b> ΔH suele venir en kJ y ΔS en J/K: pasa ΔS a kJ/K antes de multiplicar por T.</div>'''),
        ('Temperatura de inversión', r'''<p>Si ΔH y ΔS tienen el mismo signo, existe una temperatura en la que \(\Delta G=0\):</p><div class="eqd">\[T_{eq}=\frac{\Delta H}{\Delta S}\]</div>
<div class="box key"><b>Idea clave</b> Por encima de \(T_{eq}\) manda el término entrópico; por debajo, el entálpico.</div>'''),
    ],
    reel='q-t5-gibbs', sim=('gibbs', '¿Espontánea o no?', 'Mueve ΔH y ΔS de una reacción: verás la recta ΔG(T), la temperatura de inversión y en qué zona es espontánea.'),
    ejemplos=[
        dict(t='Hornos de cal', enun=r'Para \(\mathrm{CaCO_3(s)\to CaO(s)+CO_2(g)}\): ΔH° = +178,3 kJ y ΔS° = +160,5 J/K. ¿Es espontánea a 25 °C? ¿A partir de qué temperatura lo es?',
             sol=r'''<p>\(\Delta G_{298}=178{,}3-298\cdot0{,}1605\approx130{,}5\) kJ &gt; 0: no espontánea.</p><p>\(T=\frac{178{,}3}{0{,}1605}\approx1111\) K.</p><p class="sol-ok">Espontánea por encima de unos 1111 K (838 °C): por eso los hornos de cal trabajan a unos 900 °C.</p>'''),
        dict(t='Síntesis del amoniaco', enun=r'Para \(\mathrm{N_2+3H_2\to2NH_3}\): ΔH° = −92,4 kJ y ΔS° = −198,7 J/K. Calcula ΔG° a 25 °C y la temperatura límite.',
             sol=r'''<p>\(\Delta G=-92{,}4+298\cdot0{,}1987\approx-33{,}2\) kJ: espontánea. \(T=\frac{92{,}4}{0{,}1987}\approx465\) K.</p><p class="sol-ok">−33,2 kJ; espontánea por debajo de unos 465 K.</p>'''),
        dict(t='Signo de ΔS', enun=r'Predice el signo de ΔS en: a) \(\mathrm{H_2O(l)\to H_2O(g)}\); b) \(\mathrm{2SO_2(g)+O_2(g)\to2SO_3(g)}\); c) disolver NaCl en agua.',
             sol=r'''<p>a) De líquido a gas: aumenta. b) 3 moles de gas pasan a 2: disminuye. c) Los iones se dispersan: aumenta.</p><p class="sol-ok">a) &gt; 0 · b) &lt; 0 · c) &gt; 0.</p>'''),
    ],
    test=[
        dict(q='Si ΔH &lt; 0 y ΔS &gt; 0, la reacción es…', o=[
            ('Espontánea a cualquier T', True, 'ΔG siempre negativo.'),
            ('Espontánea solo a T alta', False, 'Ese es el caso ΔH &gt; 0, ΔS &gt; 0.'),
            ('Nunca espontánea', False, 'Al revés.'),
            ('En equilibrio', False, 'Solo si ΔG = 0.')]),
        dict(q='Una reacción espontánea…', o=[
            ('Puede ser muy lenta', True, 'La termodinámica no dice nada de la velocidad.'),
            ('Siempre es rápida', False, 'El diamante → grafito es espontáneo y lentísimo.'),
            ('Siempre es exotérmica', False, 'Puede ser endotérmica.'),
            ('No necesita activación', False, 'Puede necesitarla.')]),
        dict(q='¿En qué proceso disminuye la entropía?', o=[
            ('Congelación del agua', True, 'De líquido a sólido.'),
            ('Evaporación', False, 'Aumenta.'),
            ('Disolución de azúcar', False, 'Aumenta.'),
            ('Descomposición de CaCO₃', False, 'Se forma un gas.')]),
        dict(q='ΔH = 50 kJ y ΔS = 100 J/K. La temperatura de inversión es…', o=[
            ('500 K', True, '50 000 / 100.'),
            ('0,5 K', False, 'Falta pasar kJ a J.'),
            ('2 K', False, 'Es ΔH/ΔS, no al revés.'),
            ('5000 K', False, 'Revisa las unidades.')]),
    ],
    trucos=['Escribe ΔG = ΔH − TΔS y pon las unidades en cada término.', 'Para el signo de ΔS, mira los moles de gas a cada lado.', 'Temperatura siempre en kelvin.'],
    errores=['Mezclar J y kJ.', 'Usar °C en vez de K.', 'Creer que S° de los elementos es cero (eso es ΔH°f).'],
    videos=[('38LhjvUbID0', 'Espontaneidad: energía libre de Gibbs (01)', 'Perro Azul'),
            ('mbJQhj3DsFM', 'Energía libre de Gibbs: ejercicios resueltos (01)', 'profesor10demates')],
    mas=r'''<p>El proceso Haber-Bosch, que fabrica amoniaco para abonos, alimenta indirectamente a la mitad de la humanidad. Aunque es más espontáneo a baja temperatura, se hace a unos 450 °C con catalizador porque si no sería demasiado lento: termodinámica y cinética tiran en direcciones opuestas.</p>''',
)
