from svgs import *
from ._fig import tabla, caja


def figs():
    b = arrow_defs()
    b += caja(10, 70, 120, 50, 'masa (g)', [], AC) + caja(200, 70, 120, 50, 'moles (mol)', [], C4) + caja(390, 70, 140, 50, 'partículas', [], C6)
    b += line(132, 86, 198, 86, AC, 2.5, arrow=True) + txt(165, 78, '÷ M', AC, 13, bold=True)
    b += line(198, 104, 132, 104, C4, 2.5, arrow=True) + txt(165, 122, '× M', C4, 13, bold=True)
    b += line(322, 86, 388, 86, C4, 2.5, arrow=True) + txt(355, 78, '× Nₐ', C4, 13, bold=True)
    b += line(388, 104, 322, 104, C6, 2.5, arrow=True) + txt(355, 122, '÷ Nₐ', C6, 13, bold=True)
    b += caja(200, 160, 120, 50, 'volumen gas', [], C3) + line(260, 122, 260, 158, C3, 2.5, arrow=True) + txt(270, 146, 'pV = nRT', C3, 12, 'start', True)
    b += txt(270, 30, 'Nₐ = 6,022·10²³ partículas/mol', FG, 13, 'middle', True)
    f1 = svg(540, 222, b, 'El mol conecta masa, número de partículas y volumen de gas')
    rows = [('Lavoisier', 'la masa se conserva en una reacción', AC), ('Proust', 'proporciones definidas: H₂O siempre 1 : 8 en masa', C2), ('Dalton', 'proporciones múltiples', C3),
            ('Gay-Lussac', 'volúmenes de gases en proporción sencilla', C4), ('Avogadro', 'igual V, p y T → igual nº de moléculas', C6)]
    f2 = tabla(rows, x2=110, size=13, label='Leyes fundamentales de la química')
    return [('El mol como puente', f1, 'Todas las conversiones pasan por los moles.'),
            ('Leyes fundamentales', f2, 'Estas leyes llevaron a la teoría atómica de Dalton.')]


T = dict(
    n=1, id='mol', titulo='Teoría atómica y el mol', bloque='Química', saberes=['A1'],
    objetivo='Conocer las leyes fundamentales de la química y la teoría atómica, manejar el concepto de mol para pasar entre masa, número de partículas y volumen, y determinar fórmulas empíricas y moleculares.',
    flash=[
        'Nₐ = 6,022·10²³ partículas/mol.',
        'n = m/M (moles = masa / masa molar).',
        'Masa molar: suma de masas atómicas en g/mol (H₂O: 18 g/mol).',
        'Fórmula empírica: proporción más sencilla de átomos; molecular: múltiplo de la empírica.',
        'Composición centesimal: % de cada elemento = masa del elemento en 1 mol / M · 100.',
    ],
    cero=[
        'Los átomos son tan pequeños que se cuentan por «docenas gigantes»: el mol.',
        'Un mol de cualquier sustancia tiene 6,022·10²³ partículas.',
        'Un mol de agua pesa 18 g: cabe en una cucharada.',
    ],
    fondo=[
        ('Leyes y teoría atómica', r'''<p>A finales del siglo XVIII y principios del XIX se establecieron las leyes ponderales: <b>conservación de la masa</b> (Lavoisier), <b>proporciones definidas</b> (Proust) y <b>proporciones múltiples</b> (Dalton). Para explicarlas, Dalton propuso que la materia está formada por átomos indivisibles, iguales para cada elemento, que se combinan en proporciones sencillas. La ley de los volúmenes de combinación de Gay-Lussac y la hipótesis de Avogadro llevaron a distinguir átomos y moléculas (H₂, O₂).</p>'''),
        ('El mol', r'''<p>El <b>mol</b> es la cantidad de sustancia que contiene \(N_A=6{,}022\cdot10^{23}\) entidades. La <b>masa molar</b> \(M\) es la masa de un mol, numéricamente igual a la masa molecular en u: \(M(\text{H}_2\text{O})=2\cdot1+16=18\) g/mol. Así \(n=\frac mM\) y \(N=n\cdot N_A\). 45 g de glucosa (\(\text{C}_6\text{H}_{12}\text{O}_6\), 180 g/mol) son 0,25 mol y contienen \(1{,}5\cdot10^{23}\) moléculas.</p>'''),
        ('Composición centesimal y fórmulas', r'''<p>La composición centesimal da el porcentaje en masa de cada elemento. A la inversa, de los porcentajes se obtiene la <b>fórmula empírica</b>: se divide cada % entre la masa atómica y se divide por el menor. Con 40 % C, 6,7 % H y 53,3 % O: 3,33 : 6,65 : 3,33 → 1 : 2 : 1 → CH₂O. Si la masa molar es 180 g/mol, la <b>fórmula molecular</b> es \((\text{CH}_2\text{O})_6=\text{C}_6\text{H}_{12}\text{O}_6\).</p>'''),
        ('Métodos de análisis', r'''<p>Hoy la composición se determina con espectrometría de masas (que mide masas de iones y aísla isótopos) o espectroscopía. Por eso las masas atómicas de la tabla son medias ponderadas de los isótopos: el cloro, 35,45 u, es un 76 % de ³⁵Cl y un 24 % de ³⁷Cl.</p>
<div class="box trap"><b>Cuidado</b> En el H₂, el O₂ o el N₂, un mol de moléculas tiene dos moles de átomos.</div>'''),
    ],
    reel='f1-t1-mol', sim=('mol', 'Calculadora de moles', 'Elige una sustancia y escribe una masa: verás los moles, las moléculas, los átomos de cada elemento y la composición centesimal.'),
    ejemplos=[
        dict(t='Moles y moléculas', enun='¿Cuántos moles y moléculas hay en 45 g de glucosa, C₆H₁₂O₆? ¿Cuántos átomos de H?',
             sol=r'''<p>\(M=6\cdot12+12\cdot1+6\cdot16=180\) g/mol. \(n=45/180=0{,}25\) mol. \(N=0{,}25\cdot6{,}022\cdot10^{23}=1{,}51\cdot10^{23}\) moléculas.</p><p class="sol-ok">0,25 mol; 1,51·10²³ moléculas; 12·1,51·10²³ = 1,81·10²⁴ átomos de H.</p>'''),
        dict(t='Fórmula empírica', enun='Un compuesto tiene 40 % de C, 6,7 % de H y 53,3 % de O, y su masa molar es 180 g/mol. Halla sus fórmulas empírica y molecular.',
             sol=r'''<p>C: 40/12 = 3,33; H: 6,7/1 = 6,7; O: 53,3/16 = 3,33. Dividiendo por 3,33: 1 : 2 : 1 → CH₂O (30 g/mol). 180/30 = 6.</p><p class="sol-ok">Empírica CH₂O; molecular C₆H₁₂O₆.</p>'''),
        dict(t='Composición centesimal', enun='Calcula el % en masa de cada elemento en el carbonato de calcio, CaCO₃ (Ca 40, C 12, O 16).',
             sol=r'''<p>\(M=40+12+48=100\) g/mol.</p><p class="sol-ok">Ca 40 %, C 12 %, O 48 %.</p>'''),
    ],
    test=[
        dict(q='Masa molar del CO₂ (C 12, O 16):', o=[('44 g/mol', True, '12 + 32.'), ('28 g/mol', False, 'Es CO.'), ('32 g/mol', False, 'Es O₂.'), ('60 g/mol', False, 'No.')]),
        dict(q='¿Cuántas moléculas hay en 2 mol de agua?', o=[('1,2·10²⁴', True, '2 · 6,022·10²³.'), ('6,022·10²³', False, 'Es 1 mol.'), ('36', False, 'Son gramos.'), ('3,0·10²³', False, 'No.')]),
        dict(q='La ley de Proust dice que…', o=[('un compuesto tiene siempre la misma proporción en masa', True, 'Proporciones definidas.'), ('la masa se conserva', False, 'Es Lavoisier.'), ('los gases ocupan lo mismo', False, 'No.'), ('los átomos son divisibles', False, 'No.')]),
        dict(q='La fórmula empírica de C₂H₄ es…', o=[('CH₂', True, 'Proporción 1 : 2.'), ('C₂H₄', False, 'Es la molecular.'), ('CH', False, 'No.'), ('C₄H₈', False, 'No.')]),
    ],
    trucos=['Escribe siempre las unidades: g, mol, g/mol.', 'Si la proporción da decimales como 1,5, multiplica todo por 2.', 'Pasa siempre por los moles.'],
    errores=['Confundir moléculas con átomos.', 'Olvidar los subíndices al calcular M.', 'Redondear demasiado pronto en la fórmula empírica.'],
    videos=[('ni4KlRkBoVg', 'Conceptos de mol, número de Avogadro y masa molar', 'EL PROFE DH - QUÍMICA')],
    mas=r'''<p>La IUPAC redefinió el mol en 2019 fijando el valor exacto de \(N_A\). Infórmate de cómo se redefinieron a la vez el kilogramo y otras unidades del Sistema Internacional.</p>''',
)
