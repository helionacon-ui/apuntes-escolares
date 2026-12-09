from svgs import *


def figs():
    b = ''
    rows = [('Alqueno', 'C=C', '-eno', 'eteno'), ('Alcohol', '–OH', '-ol', 'etanol'), ('Aldehído', '–CHO', '-al', 'etanal'), ('Cetona', '–CO–', '-ona', 'propanona'), ('Ácido', '–COOH', 'ácido -oico', 'ác. etanoico'), ('Éster', '–COO–', '-oato de -ilo', 'etanoato de etilo'), ('Amina', '–NH₂', '-amina', 'metilamina'), ('Amida', '–CONH₂', '-amida', 'etanamida')]
    b += txt(15, 22, 'Grupo', MU, 13, 'start', True) + txt(130, 22, 'Fórmula', MU, 13, 'start', True) + txt(220, 22, 'Sufijo', MU, 13, 'start', True) + txt(320, 22, 'Ejemplo', MU, 13, 'start', True)
    for k, (g, f, s, e) in enumerate(rows):
        y = 48 + k * 28
        if k % 2 == 0:
            b += f'<rect x="8" y="{y - 18}" width="400" height="26" fill="{LN}" opacity=".25"/>'
        b += txt(15, y, g, FG, 13, 'start', True) + txt(130, y, f, AC, 13, 'start', True) + txt(220, y, s, FG, 13, 'start') + txt(320, y, e, MU, 12, 'start')
    f1 = svg(420, 270, b, 'Tabla de grupos funcionales con su sufijo y un ejemplo')
    b = arrow_defs()
    rx = [('Adición', 'CH₂=CH₂ + HBr → CH₃–CH₂Br', AC), ('Sustitución', 'CH₄ + Cl₂ → CH₃Cl + HCl', C3), ('Eliminación', 'CH₃CH₂OH → CH₂=CH₂ + H₂O', C4), ('Condensación', 'ácido + alcohol → éster + H₂O', C6), ('Combustión', 'C₄H₁₀ + 13/2 O₂ → 4CO₂ + 5H₂O', MU)]
    for k, (n, e, c) in enumerate(rx):
        y = 20 + k * 46
        b += f'<rect x="10" y="{y}" width="110" height="36" rx="8" fill="{c}" opacity=".18" stroke="{c}"/>' + txt(65, y + 23, n, c, 13, bold=True) + txt(130, y + 23, e, FG, 13, 'start')
    f2 = svg(420, 250, b, 'Tipos de reacciones orgánicas con un ejemplo de cada una')
    return [('Grupos funcionales', f1, 'El grupo funcional decide las propiedades y el nombre: se busca la cadena principal que lo contiene.'),
            ('Tipos de reacciones', f2, 'Adición en dobles enlaces, sustitución en alcanos y aromáticos, eliminación para formar dobles enlaces, condensación con pérdida de agua.')]


T = dict(
    n=12, id='organica', titulo='Química orgánica: isomería, reacciones y polímeros', bloque='Química orgánica', saberes=['C1', 'C2', 'C3'],
    objetivo='Formular y nombrar compuestos con un grupo funcional, reconocer los tipos de isomería, predecir los productos de las reacciones orgánicas básicas y describir la formación de polímeros.',
    flash=[
        'Cadena principal: la más larga que contenga el grupo funcional de mayor prioridad.',
        'Prioridad: ácido &gt; éster &gt; amida &gt; aldehído &gt; cetona &gt; alcohol &gt; amina &gt; alqueno.',
        'Isomería estructural (cadena, posición, función) y espacial (geométrica cis/trans, óptica con C quiral).',
        'Markovnikov: en la adición de HX, el H va al carbono con más H.',
        'Polímeros: de adición (polietileno, PVC) y de condensación (poliésteres, poliamidas).',
    ],
    cero=[
        'La química orgánica es la química del carbono. El carbono forma cuatro enlaces y se une consigo mismo en cadenas, por eso hay millones de compuestos: los plásticos, los medicamentos, el aceite de oliva o el ADN.',
        'Los compuestos se agrupan por familias según su grupo funcional, un trozo de la molécula que decide cómo se comporta: el –OH de los alcoholes, el –COOH de los ácidos…',
        'Las reacciones orgánicas se reducen a unos pocos tipos: añadir algo a un doble enlace, cambiar un átomo por otro, quitar una molécula pequeña o unir dos moléculas soltando agua.',
    ],
    fondo=[
        ('Isomería', r'''<ul><li><b>Cadena:</b> butano y metilpropano (C₄H₁₀).</li><li><b>Posición:</b> propan-1-ol y propan-2-ol.</li><li><b>Función:</b> etanol y dimetiléter (C₂H₆O).</li><li><b>Geométrica:</b> cis/trans-but-2-eno (doble enlace con dos sustituyentes distintos en cada C).</li><li><b>Óptica:</b> un carbono con cuatro sustituyentes distintos (quiral), como el ácido láctico.</li></ul>'''),
        ('Reacciones orgánicas', r'''<p><b>Adición</b> a alquenos: \(\mathrm{CH_3CH=CH_2+HBr\to CH_3CHBrCH_3}\) (Markovnikov). <b>Eliminación</b>: deshidratación de alcoholes con H₂SO₄ en caliente. <b>Sustitución</b>: halogenación de alcanos con luz. <b>Condensación</b>: esterificación \(\mathrm{CH_3COOH+CH_3CH_2OH\rightleftharpoons CH_3COOCH_2CH_3+H_2O}\). <b>Redox</b>: alcohol primario → aldehído → ácido.</p>
<div class="box trap"><b>Cuidado</b> En la esterificación el agua sale del –OH del ácido y del H del alcohol.</div>'''),
        ('Polímeros', r'''<p><b>Adición:</b> \(n\,\mathrm{CH_2=CH_2}\to(\mathrm{-CH_2-CH_2-})_n\) (polietileno); cloruro de vinilo → PVC. <b>Condensación:</b> ácido dicarboxílico + diol → poliéster (PET); diácido + diamina → poliamida (nailon), con pérdida de agua.</p>
<div class="box key"><b>Idea clave</b> El PET de las botellas se recicla en el contenedor amarillo; los polímeros naturales son la celulosa, el almidón y las proteínas.</div>'''),
    ],
    reel='q-t12-organica', sim=('organica', 'Fábrica de moléculas', 'Elige el número de carbonos y el grupo funcional: el simulador da el nombre, la fórmula semidesarrollada y la masa molar.'),
    ejemplos=[
        dict(t='Adición de HBr', enun=r'Escribe el producto principal de \(\mathrm{CH_3-CH=CH_2+HBr}\) y nómbralo.',
             sol=r'''<p>Markovnikov: el H al CH₂ terminal y el Br al carbono central.</p><p class="sol-ok">CH₃–CHBr–CH₃, 2-bromopropano.</p>'''),
        dict(t='Esterificación', enun=r'Escribe la reacción entre ácido etanoico y etanol. Nombra el producto orgánico.',
             sol=r'''<p>\(\mathrm{CH_3COOH+CH_3CH_2OH\rightleftharpoons CH_3COOCH_2CH_3+H_2O}\), catalizada por H⁺.</p><p class="sol-ok">Etanoato de etilo (acetato de etilo), un éster de olor afrutado.</p>'''),
        dict(t='Isómeros de C₄H₁₀O', enun=r'Escribe un isómero de cadena, uno de posición y uno de función del butan-1-ol.',
             sol=r'''<p>Cadena: 2-metilpropan-1-ol. Posición: butan-2-ol (además tiene un C quiral). Función: dietiléter, CH₃CH₂–O–CH₂CH₃.</p><p class="sol-ok">Los tres tienen fórmula C₄H₁₀O.</p>'''),
    ],
    test=[
        dict(q='El CH₃–CO–CH₃ es…', o=[
            ('Propanona (cetona)', True, 'Carbonilo en carbono interno.'),
            ('Propanal', False, 'El aldehído va en el extremo.'),
            ('Propan-2-ol', False, 'Eso tendría –OH.'),
            ('Ácido propanoico', False, 'Tendría –COOH.')]),
        dict(q='¿Cuál presenta isomería geométrica?', o=[
            ('But-2-eno', True, 'Cada C del doble enlace tiene H y CH₃.'),
            ('But-1-eno', False, 'Un C del doble enlace tiene dos H.'),
            ('Butano', False, 'No tiene doble enlace.'),
            ('Eteno', False, 'Todos los sustituyentes son H.')]),
        dict(q='La deshidratación de etanol con H₂SO₄ concentrado en caliente es una reacción de…', o=[
            ('Eliminación', True, 'Da eteno y agua.'),
            ('Adición', False, 'Es la inversa.'),
            ('Sustitución', False, 'No.'),
            ('Condensación', False, 'No se unen dos moléculas.')]),
        dict(q='El nailon es un polímero de…', o=[
            ('Condensación (poliamida)', True, 'Diácido + diamina con pérdida de agua.'),
            ('Adición', False, 'Ese es el polietileno.'),
            ('Origen natural', False, 'Es sintético.'),
            ('Sustitución', False, 'No.')]),
    ],
    trucos=['Numera la cadena para que el grupo principal tenga el localizador más bajo.', 'Carbono quiral: cuatro sustituyentes distintos, cuenta también el H.', 'Esterificación: «ácido + alcohol → éster + agua».'],
    errores=['Confundir aldehído (extremo) y cetona (interior).', 'Ignorar Markovnikov.', 'Llamar isómeros a compuestos con distinta fórmula molecular.'],
    videos=[('7Oc-RW5QD3c', 'Ejercicios de isomería para el examen', 'Quantum Academia'),
            ('yfNIaMd1-iI', 'Tipos de reacciones orgánicas: ejercicios resueltos', 'profesor10demates')],
    mas=r'''<p>La talidomida, un fármaco de los años cincuenta, tenía dos isómeros ópticos: uno calmaba las náuseas y el otro causaba malformaciones. Desde entonces se estudia por separado cada enantiómero de un medicamento.</p>''',
)
