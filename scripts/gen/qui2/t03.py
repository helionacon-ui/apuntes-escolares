from svgs import *
import math


def figs():
    rows = [('CO₂', 'O=C=O', 'lineal', '180°', 'apolar', AC), ('H₂O', '2 enlaces + 2 pares', 'angular', '≈104,5°', 'polar', C4),
            ('NH₃', '3 enlaces + 1 par', 'piramidal', '≈107°', 'polar', C3), ('CH₄', '4 enlaces', 'tetraédrica', '109,5°', 'apolar', C6), ('BF₃', '3 enlaces', 'trigonal plana', '120°', 'apolar', C5)]
    b = txt(55, 22, 'Molécula', MU, 12, bold=True) + txt(170, 22, 'Geometría', MU, 12, bold=True) + txt(275, 22, 'Ángulo', MU, 12, bold=True) + txt(360, 22, 'Polaridad', MU, 12, bold=True)
    for k, (m, d, g, a, p, c) in enumerate(rows):
        y = 50 + k * 40
        b += f'<rect x="8" y="{y - 20}" width="394" height="34" rx="6" fill="{c}" opacity=".1"/>' + txt(55, y + 2, m, c, 16, bold=True) + txt(170, y + 2, g, FG, 13, bold=True) + txt(275, y + 2, a, FG, 13) + txt(360, y + 2, p, C4 if p == 'polar' else MU, 13, bold=True)
    f1 = svg(410, 245, b, 'Geometría, ángulo y polaridad de moléculas sencillas según la TRPECV')
    P = Plot(400, 250, (1.5, 5.5), (-200, 120), 38).axes([2, 3, 4, 5], [-150, -100, -50, 0, 50, 100], '', '')
    hyd = {'H₂O': [100, -60, -41, -2], 'HF': [20, -85, -67, -35], 'CH₄': [-161, -112, -88, -52]}
    for (nm, vals), c in zip(hyd.items(), (AC, C4, C6)):
        for x1, x2, y1, y2 in zip(range(2, 6), range(3, 6), vals, vals[1:]):
            P.seg(x1, y1, x2, y2, c, 2.5)
        for x, v in zip(range(2, 6), vals):
            P.dot(x, v, c, 4)
        P.label(5.12, vals[-1] + {'H₂O': 14, 'HF': -2, 'CH₄': -18}[nm], nm, c, 12, 'start', True)
    P.label(2.15, 100, 'puentes de H', AC, 12, 'start', True).label(1.6, 112, 'T eb (°C)', MU, 12, 'start').label(3.5, -190, 'periodo →', MU, 12)
    f2 = P.render('Temperaturas de ebullición de los hidruros: el agua y el HF son anómalos por los puentes de hidrógeno')
    return [('Geometría molecular', f1, 'Los pares de electrones del átomo central se separan al máximo. Los pares solitarios cuentan para la forma, pero la geometría se nombra solo con los átomos.'),
            ('Puentes de hidrógeno', f2, 'Sin puentes de hidrógeno, el agua herviría hacia −80 °C. Con ellos, hierve a 100 °C y hay vida líquida.')]


T = dict(
    n=3, id='enlace', titulo='Enlace químico y fuerzas intermoleculares', bloque='Estructura de la materia', saberes=['A4', 'A5', 'A6'],
    objetivo='Distinguir enlace iónico, covalente y metálico, calcular energías de red con el ciclo de Born-Haber, predecir geometría, hibridación y polaridad con Lewis y la TRPECV, y relacionar las fuerzas intermoleculares con las propiedades.',
    flash=[
        'Iónico: metal + no metal; red cristalina, alto punto de fusión, conduce fundido o disuelto.',
        'TRPECV: 2 pares lineal, 3 trigonal, 4 tetraédrica; los pares libres deforman (NH₃ piramidal, H₂O angular).',
        'Hibridación: sp (lineal), sp² (trigonal), sp³ (tetraédrica).',
        'Polaridad: enlaces polares + geometría no simétrica ⇒ molécula polar.',
        'Intermoleculares: dispersión &lt; dipolo-dipolo &lt; puentes de H (H unido a F, O, N).',
    ],
    cero=[
        'Los átomos se unen para quedar más estables, normalmente con ocho electrones en su última capa. Pueden hacerlo cediendo electrones (iónico), compartiéndolos (covalente) o formando un «mar» de electrones (metálico).',
        'La forma de una molécula no es casual: los pares de electrones del átomo central se repelen y se colocan lo más lejos posible. Esa forma decide si la molécula es polar, y eso decide si se disuelve en agua o en aceite.',
        'Entre molécula y molécula también hay fuerzas, mucho más débiles que los enlaces. Son las que hay que vencer para fundir o hervir una sustancia.',
    ],
    fondo=[
        ('Enlace iónico y ciclo de Born-Haber', r'''<p>La energía de red \(U\) es la energía que se desprende al formar un mol de cristal a partir de los iones gaseosos. No se mide directamente: se calcula con un ciclo (ley de Hess).</p>
<div class="eqd">\[\Delta H_f=\Delta H_{sub}+\tfrac12D+EI+AE+U\]</div><p>Cuanto mayores son las cargas y menores los iones, más negativa es \(U\) y mayor el punto de fusión (MgO funde a 2852 °C; NaCl a 801 °C).</p>'''),
        ('Enlace covalente: Lewis, TRPECV e hibridación', r'''<table class="tabla"><tr><th>Pares totales</th><th>Libres</th><th>Geometría</th><th>Hibridación</th><th>Ejemplo</th></tr><tr><td>2</td><td>0</td><td>lineal</td><td>sp</td><td>CO₂, BeCl₂</td></tr><tr><td>3</td><td>0</td><td>trigonal plana</td><td>sp²</td><td>BF₃</td></tr><tr><td>4</td><td>0</td><td>tetraédrica</td><td>sp³</td><td>CH₄, CCl₄</td></tr><tr><td>4</td><td>1</td><td>piramidal</td><td>sp³</td><td>NH₃</td></tr><tr><td>4</td><td>2</td><td>angular</td><td>sp³</td><td>H₂O</td></tr></table>
<div class="box trap"><b>Cuidado</b> Un enlace doble o triple cuenta como <b>un solo</b> par para la geometría.</div>'''),
        ('Polaridad y fuerzas intermoleculares', r'''<p>Un enlace es polar si los átomos tienen distinta electronegatividad. La molécula es polar si los momentos dipolares no se anulan por simetría: CO₂ y CCl₄ son apolares aunque sus enlaces sean polares.</p>
<p>Fuerzas: de dispersión (todas las moléculas, crecen con el tamaño), dipolo-dipolo (moléculas polares) y puentes de hidrógeno (H unido a F, O o N). Lo semejante disuelve a lo semejante.</p>
<div class="box key"><b>Idea clave</b> Sustancias covalentes moleculares: puntos de fusión bajos. Covalentes reticulares (diamante, SiO₂): altísimos. Metales: conducen y son dúctiles.</div>'''),
    ],
    reel='q-t3-enlace', sim=('vsepr', 'Geometría con la TRPECV', 'Elige cuántos átomos rodean al central y cuántos pares solitarios tiene: verás la geometría, el ángulo, la hibridación y un ejemplo.'),
    ejemplos=[
        dict(t='CS₂ y CO₂', enun=r'Dibuja la estructura de Lewis del CS₂ y del CO₂, predice su geometría y su polaridad (PAU de Murcia 2025, ordinaria). ¿Por qué a temperatura ambiente el CO₂ es gas y el CS₂ líquido?',
             sol=r'''<p>Ambas: S=C=S y O=C=O, dos dobles enlaces y ningún par libre en el C ⇒ <b>lineales</b>, sp, 180°. Los dipolos de enlace se anulan: <b>apolares</b>.</p><p>Solo tienen fuerzas de dispersión, que crecen con el tamaño de la molécula: el CS₂ (76 g/mol, átomos de S grandes) tiene fuerzas más intensas que el CO₂ (44 g/mol).</p><p class="sol-ok">Lineales y apolares; el CS₂ es líquido por sus mayores fuerzas de dispersión.</p>'''),
        dict(t='NH₃ y H₂O', enun=r'Predice la geometría, la hibridación del átomo central y la polaridad del NH₃ y del H₂O.',
             sol=r'''<p>NH₃: 3 enlaces + 1 par libre = 4 pares ⇒ sp³, <b>piramidal</b> (~107°). H₂O: 2 enlaces + 2 pares libres ⇒ sp³, <b>angular</b> (~104,5°).</p><p class="sol-ok">Ambas polares, y ambas forman puentes de hidrógeno.</p>'''),
        dict(t='Energía de red del NaCl', enun=r'Calcula la energía de red del NaCl. Datos (kJ/mol): \(\Delta H_f=-411{,}2\); sublimación del Na 107,3; disociación del Cl₂ 243,4; EI(Na) 495,8; AE(Cl) −348,6.',
             sol=r'''<p>\(U=\Delta H_f-\Delta H_{sub}-\frac12D-EI-AE=-411{,}2-107{,}3-121{,}7-495{,}8+348{,}6\).</p><p class="sol-ok">\(U\approx-787{,}4\) kJ/mol.</p>'''),
    ],
    test=[
        dict(q='¿Cuál de estas moléculas es polar?', o=[
            ('NH₃', True, 'Piramidal: los dipolos no se anulan.'),
            ('CO₂', False, 'Lineal y simétrica.'),
            ('CH₄', False, 'Tetraédrica y simétrica.'),
            ('BF₃', False, 'Trigonal plana y simétrica.')]),
        dict(q='El agua hierve a mucha más temperatura que el H₂S porque…', o=[
            ('Forma puentes de hidrógeno', True, 'H unido a O, muy electronegativo.'),
            ('Es más pesada', False, 'El H₂S pesa más.'),
            ('Tiene enlace iónico', False, 'Es covalente.'),
            ('Es apolar', False, 'Es muy polar.')]),
        dict(q='La hibridación del C en el CO₂ es…', o=[
            ('sp', True, 'Dos dominios de electrones: lineal.'),
            ('sp²', False, 'Sería trigonal.'),
            ('sp³', False, 'Sería tetraédrica.'),
            ('No tiene', False, 'Sí se describe con sp.')]),
        dict(q='¿Qué compuesto tendrá mayor punto de fusión?', o=[
            ('MgO', True, 'Iones 2+ y 2−, pequeños: energía de red enorme.'),
            ('NaCl', False, 'Cargas 1+ y 1−.'),
            ('CO₂', False, 'Molecular, sublima a −78 °C.'),
            ('CH₄', False, 'Molecular y apolar.')]),
    ],
    trucos=['Cuenta los pares del átomo central contando dobles y triples como uno.', 'Para la polaridad dibuja las flechas de los dipolos y mira si se anulan.', 'En Born-Haber, ½D porque solo hace falta medio mol de Cl₂.'],
    errores=['Decir que el H₂O es lineal (olvidar los pares libres).', 'Confundir enlace polar con molécula polar.', 'Atribuir puentes de hidrógeno a moléculas con H unido a C.'],
    videos=[('q1OMqnhX3OI', 'TRPECV: geometría molecular · 2.º Bachillerato', 'Instipuntes'),
            ('J-D296VZDSE', 'Geometría molecular y polaridad: ejercicios', 'profesor10demates')],
    mas=r'''<p>El grafeno, una sola capa de átomos de carbono con hibridación sp², es más resistente que el acero y conduce muy bien la electricidad. La Universidad de Murcia y la Politécnica de Cartagena investigan materiales de este tipo.</p>''',
)
