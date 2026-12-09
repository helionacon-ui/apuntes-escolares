from svgs import *


def figs():
    b = arrow_defs()
    b += line(30, 60, 150, 60, FG, 3) + txt(90, 50, 'C₄H₁₀ + 13/2 O₂', FG, 13, bold=True)
    b += line(250, 210, 380, 210, FG, 3) + txt(315, 232, '4 CO₂ + 5 H₂O(l)', FG, 13, bold=True)
    b += line(150, 60, 250, 210, MU, 1.5, '4 3') + line(200, 62, 200, 206, C4, 3.5, arrow=True) + txt(210, 140, 'ΔH = −2877 kJ/mol', C4, 14, bold=True, anchor='start')
    b += line(15, 230, 15, 30, MU, 1.5, arrow=True) + txt(22, 30, 'H', MU, 14, anchor='start', bold=True)
    f1 = svg(410, 250, b, 'Diagrama de entalpía de la combustión del butano: reacción exotérmica')
    b = arrow_defs()
    b += txt(70, 60, 'C + O₂', FG, 15, bold=True) + txt(340, 60, 'CO₂', FG, 15, bold=True) + txt(205, 200, 'CO + ½ O₂', FG, 15, bold=True)
    b += line(110, 55, 310, 55, AC, 3, arrow=True) + txt(210, 40, 'ΔH₁ = −393,5', AC, 13, bold=True)
    b += line(80, 75, 170, 180, C6, 3, arrow=True) + txt(85, 140, 'ΔH = ?', C6, 14, bold=True, anchor='end')
    b += line(240, 180, 325, 75, C4, 3, arrow=True) + txt(300, 140, 'ΔH₂ = −283,0', C4, 13, bold=True, anchor='start')
    b += txt(205, 240, 'ΔH = ΔH₁ − ΔH₂ = −110,5 kJ/mol', FG, 14, bold=True)
    f2 = svg(410, 255, b, 'Ley de Hess: dos caminos entre los mismos estados tienen la misma variación de entalpía')
    return [('Reacción exotérmica', f1, 'Los productos tienen menos entalpía que los reactivos: la diferencia se libera como calor.'),
            ('Ley de Hess', f2, 'Si se va de C a CO₂ directamente o pasando por CO, la variación de entalpía total es la misma.')]


T = dict(
    n=4, id='termoquimica', titulo='Termoquímica: entalpía y ley de Hess', bloque='Reacciones químicas', saberes=['B1'],
    objetivo='Aplicar el primer principio, calcular entalpías de reacción con entalpías de formación, con la ley de Hess y con energías de enlace, y hacer cálculos de calor con estequiometría.',
    flash=[
        'Primer principio: \\(\\Delta U=Q+W\\). A presión constante, el calor es \\(\\Delta H\\).',
        '\\(\\Delta H&lt;0\\): exotérmica; \\(\\Delta H&gt;0\\): endotérmica.',
        '\\(\\Delta H^\\circ_r=\\sum n\\,\\Delta H^\\circ_f(\\text{prod})-\\sum n\\,\\Delta H^\\circ_f(\\text{reac})\\); elementos: \\(\\Delta H_f=0\\).',
        'Hess: si sumas reacciones, sumas sus ΔH (invertir cambia el signo; multiplicar multiplica ΔH).',
        'Enlaces: \\(\\Delta H\\approx\\sum E(\\text{rotos})-\\sum E(\\text{formados})\\).',
    ],
    cero=[
        'Las reacciones químicas intercambian energía con el entorno. Una bombona de butano calienta la cocina porque su combustión desprende calor; una bolsa de frío instantáneo se enfría porque su reacción lo absorbe.',
        'La entalpía mide ese calor a presión constante, que es como ocurren casi todas las reacciones a nuestro alrededor. Solo importa el estado inicial y el final, no el camino: por eso se pueden combinar reacciones como piezas de un puzle.',
        'Con una tabla de entalpías de formación se puede calcular el calor de casi cualquier reacción sin hacer el experimento.',
    ],
    fondo=[
        ('Primer principio y entalpía', r'''<div class="eqd">\[\Delta U=Q+W\qquad Q_p=\Delta H\qquad Q_v=\Delta U\qquad\Delta H=\Delta U+\Delta n_{gas}RT\]</div><p>Criterio de signos IUPAC: el calor y el trabajo que recibe el sistema son positivos.</p>'''),
        ('Entalpías de formación', r'''<p>\(\Delta H^\circ_f\) es el calor de formar un mol de compuesto a partir de sus elementos en estado estándar (25 °C, 1 bar). Para los elementos en su forma estable, vale cero.</p>
<div class="eqd">\[\Delta H^\circ_r=\sum n_p\Delta H^\circ_f(\mathrm{productos})-\sum n_r\Delta H^\circ_f(\mathrm{reactivos})\]</div>
<div class="box trap"><b>Cuidado</b> No es lo mismo H₂O(l) que H₂O(g): sus entalpías de formación son −285,8 y −241,8 kJ/mol.</div>'''),
        ('Ley de Hess y energías de enlace', r'''<p>La entalpía es función de estado: se puede llegar a una reacción combinando otras conocidas. Si inviertes una ecuación, cambia el signo de ΔH; si la multiplicas por un número, multiplica ΔH.</p>
<p>Con energías de enlace (solo para gases) se obtiene un valor aproximado: romper enlaces cuesta energía, formarlos la libera.</p>
<div class="box key"><b>Idea clave</b> En problemas de «cuánto calor da tanta masa»: pasa a moles y multiplica por ΔH por mol de la sustancia indicada.</div>'''),
    ],
    reel='q-t4-hess', sim=('hess', 'Calorímetro de combustiones', 'Elige un combustible y una masa: verás la entalpía de combustión calculada con las entalpías de formación, el diagrama y el calor desprendido.'),
    ejemplos=[
        dict(t='Bombona de butano', enun=r'Calcula la entalpía de combustión del butano y el calor que da una bombona de 12,5 kg. \(\Delta H^\circ_f\) (kJ/mol): C₄H₁₀(g) −125,6; CO₂(g) −393,5; H₂O(l) −285,8.',
             sol=r'''<p>\(\mathrm{C_4H_{10}+\frac{13}2O_2\to4CO_2+5H_2O}\). \(\Delta H=4(-393{,}5)+5(-285{,}8)-(-125{,}6)=-2877{,}4\) kJ/mol.</p><p>\(n=\frac{12500}{58{,}12}\approx215{,}1\) mol ⇒ \(Q\approx215{,}1\cdot2877{,}4\).</p><p class="sol-ok">−2877 kJ/mol; la bombona desprende unos \(6{,}19\cdot10^5\) kJ.</p>'''),
        dict(t='Ley de Hess', enun=r'Calcula la entalpía de formación del CO sabiendo: C + O₂ → CO₂, ΔH = −393,5 kJ; CO + ½O₂ → CO₂, ΔH = −283,0 kJ.',
             sol=r'''<p>Se deja la primera y se invierte la segunda: CO₂ → CO + ½O₂, ΔH = +283,0 kJ. Sumando: C + ½O₂ → CO.</p><p class="sol-ok">\(\Delta H_f(\mathrm{CO})=-393{,}5+283{,}0=-110{,}5\) kJ/mol.</p>'''),
        dict(t='Energías de enlace', enun=r'Estima ΔH de H₂ + Cl₂ → 2 HCl con E(H–H) = 436, E(Cl–Cl) = 243 y E(H–Cl) = 432 kJ/mol.',
             sol=r'''<p>Rotos: 436 + 243 = 679 kJ. Formados: 2 · 432 = 864 kJ.</p><p class="sol-ok">\(\Delta H\approx679-864=-185\) kJ (exotérmica).</p>'''),
    ],
    test=[
        dict(q='Si una reacción tiene ΔH = −100 kJ, la inversa tiene…', o=[
            ('+100 kJ', True, 'Invertir cambia el signo.'),
            ('−100 kJ', False, 'El signo cambia.'),
            ('0', False, 'No.'),
            ('Depende del camino', False, 'La entalpía es función de estado.')]),
        dict(q='La entalpía de formación del O₂(g) es…', o=[
            ('0', True, 'Es un elemento en su estado estándar.'),
            ('−393,5 kJ/mol', False, 'Ese es el CO₂.'),
            ('Positiva', False, 'Por convenio es cero.'),
            ('Depende de la reacción', False, 'Es un valor fijo.')]),
        dict(q='Una reacción endotérmica…', o=[
            ('Absorbe calor del entorno', True, 'ΔH &gt; 0.'),
            ('Desprende calor', False, 'Eso es exotérmica.'),
            ('Nunca es espontánea', False, 'Puede serlo si ΔS es grande.'),
            ('No cambia la temperatura', False, 'Enfría el entorno.')]),
        dict(q='Con energías de enlace, ΔH = …', o=[
            ('Σ rotos − Σ formados', True, 'Romper cuesta, formar libera.'),
            ('Σ formados − Σ rotos', False, 'Al revés.'),
            ('Σ rotos + Σ formados', False, 'Son de signo opuesto.'),
            ('Solo los enlaces formados', False, 'Cuentan ambos.')]),
    ],
    trucos=['Ajusta la ecuación antes de nada y fíjate en el estado del agua.', 'En Hess, escribe la reacción objetivo y busca dónde está cada sustancia en los datos.', 'Comprueba el signo: las combustiones siempre son exotérmicas.'],
    errores=['Restar reactivos menos productos.', 'Olvidar multiplicar por los coeficientes.', 'Usar energías de enlace con sustancias líquidas o sólidas.'],
    videos=[('Dg1iBLEpi1s', 'Ley de Hess: ejercicios resueltos de exámenes', 'profesor10demates'),
            ('_a2Sh5cYjZw', 'Termoquímica: entalpías, entropías, Gibbs y Hess', 'Academia Alcover')],
    mas=r'''<p>Las etiquetas de los alimentos dan su energía en kilocalorías: es la entalpía de su combustión en el cuerpo. Un gramo de grasa da unas 9 kcal y uno de azúcar unas 4, por eso las grasas son la reserva de energía de los seres vivos.</p>''',
)
