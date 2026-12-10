from svgs import *
from ._fig import tabla


def figs():
    rows = [('Alcanos', '–C–C–   propano CH₃–CH₂–CH₃', AC), ('Alquenos / alquinos', 'C=C / C≡C   eteno, etino', C2), ('Alcoholes', '–OH   etanol', C3), ('Aldehídos / cetonas', '–CHO / –CO–   etanal, propanona', C4),
            ('Ácidos', '–COOH   ácido etanoico', C5), ('Ésteres', '–COO–   etanoato de metilo', C6), ('Aminas / amidas', '–NH₂ / –CONH₂', AC)]
    f1 = tabla(rows, x2=170, size=13, label='Principales grupos funcionales')
    b = ''
    xs = [80, 160, 240, 320]
    for i, x in enumerate(xs):
        b += f'<circle cx="{x}" cy="100" r="16" fill="{FG}" opacity=".85"/>' + txt(x, 105, 'C', '#fff', 13, 'middle', True)
        if i < 3:
            b += f'<line x1="{x+16}" y1="100" x2="{x+64}" y2="100" stroke="{FG}" stroke-width="3"/>'
    b += f'<line x1="160" y1="84" x2="160" y2="50" stroke="{FG}" stroke-width="3"/><circle cx="160" cy="38" r="14" fill="{C4}"/>' + txt(160, 43, 'C', '#fff', 12, 'middle', True)
    b += txt(200, 160, 'metilbutano (isómero del pentano)', FG, 13.5, 'middle', True)
    b += txt(450, 70, 'C₅H₁₂', AC, 18, 'middle', True) + txt(450, 100, 'pentano', FG, 12.5, 'middle') + txt(450, 120, 'metilbutano', FG, 12.5, 'middle') + txt(450, 140, 'dimetilpropano', FG, 12.5, 'middle')
    f2 = svg(540, 180, b, 'Isómeros de cadena del pentano')
    return [('Grupos funcionales', f1, 'El grupo funcional decide la familia y las propiedades químicas.'),
            ('Isomería', f2, 'Misma fórmula molecular, distinta estructura: distintas propiedades.')]


T = dict(
    n=6, id='organica', titulo='Química del carbono', bloque='Química', saberes=['C1'],
    objetivo='Reconocer las propiedades del carbono, nombrar y formular hidrocarburos y compuestos con grupos funcionales según la IUPAC, identificar isómeros y valorar la importancia de los compuestos orgánicos.',
    flash=[
        'El carbono forma 4 enlaces y cadenas largas: millones de compuestos.',
        'Prefijos: met-, et-, prop-, but-, pent-, hex-… Sufijos: -ano, -eno, -ino, -ol, -al, -ona, -oico.',
        'Se numera la cadena principal para dar a los grupos o dobles enlaces los localizadores más bajos.',
        'Isómeros: misma fórmula molecular, distinta estructura (de cadena, posición, función o espaciales).',
        'Combustión de hidrocarburos: CO₂ + H₂O + energía.',
    ],
    cero=[
        'La química orgánica estudia los compuestos del carbono, base de la vida.',
        'El butano de la bombona y la gasolina son hidrocarburos.',
        'El nombre de un compuesto dice cuántos carbonos tiene y qué grupo funcional lleva.',
    ],
    fondo=[
        ('El carbono', r'''<p>El carbono tiene 4 electrones de valencia y forma cuatro enlaces covalentes, también dobles y triples, y puede unirse a sí mismo en cadenas lineales, ramificadas y anillos. Por eso existen más compuestos orgánicos que inorgánicos. Además, muestra <b>alótropos</b>: diamante, grafito, grafeno y fullerenos.</p>'''),
        ('Hidrocarburos', r'''<p><b>Alcanos</b> (solo enlaces simples, \(C_nH_{2n+2}\)): metano, etano, propano, butano. <b>Alquenos</b> (un doble enlace): but-2-eno. <b>Alquinos</b> (triple): etino o acetileno. Para nombrar: se elige la cadena más larga que contenga los enlaces múltiples, se numera para dar los localizadores más bajos y los radicales se ordenan alfabéticamente: 3-metilhexano, 2,3-dimetilbutano. Los <b>aromáticos</b> derivan del benceno, C₆H₆.</p>'''),
        ('Grupos funcionales', r'''<p>Alcoholes (–OH, propan-2-ol), aldehídos (–CHO, etanal), cetonas (–CO–, propanona o acetona), ácidos carboxílicos (–COOH, ácido etanoico o acético, el del vinagre), ésteres (–COO–, responsables de aromas de frutas), éteres, aminas y amidas. La función principal decide el sufijo; las demás se nombran como prefijos.</p>'''),
        ('Isomería e importancia', r'''<p>El C₄H₁₀O puede ser butan-1-ol, butan-2-ol o dietil éter: isomería de posición y de función. La <b>isomería geométrica</b> (cis/trans) aparece en algunos alquenos. Los compuestos orgánicos están en combustibles, plásticos, medicamentos y alimentos. El reciclado y la química de los polímeros son hoy un reto ambiental clave.</p>
<div class="box trap"><b>Cuidado</b> La cadena principal no es siempre la que está dibujada en horizontal: busca la más larga.</div>'''),
    ],
    reel='f1-t6-organica', sim=('organica', 'Nombra el compuesto', 'Construye una cadena eligiendo nº de carbonos, tipo de enlace y grupo funcional: verás la fórmula y el nombre IUPAC. Luego ponte a prueba con el quiz.'),
    ejemplos=[
        dict(t='Nombrar un alcano', enun='Nombra: CH₃–CH(CH₃)–CH₂–CH₂–CH₃.',
             sol=r'''<p>Cadena principal de 5 C con un metilo. Numerando desde la izquierda, el metilo queda en el 2.</p><p class="sol-ok">2-metilpentano.</p>'''),
        dict(t='Formular', enun='Formula: but-1-eno, propan-1-ol, ácido propanoico, propanona.',
             sol=r'''<p class="sol-ok">CH₂=CH–CH₂–CH₃; CH₃–CH₂–CH₂OH; CH₃–CH₂–COOH; CH₃–CO–CH₃.</p>'''),
        dict(t='Isómeros', enun='Escribe y nombra dos isómeros de fórmula C₂H₆O.',
             sol=r'''<p>Uno con grupo –OH y otro con –O– entre carbonos.</p><p class="sol-ok">Etanol CH₃–CH₂OH y dimetil éter CH₃–O–CH₃ (isómeros de función).</p>'''),
    ],
    test=[
        dict(q='El sufijo -ona indica…', o=[('cetona', True, 'Propanona.'), ('alcohol', False, 'Es -ol.'), ('aldehído', False, 'Es -al.'), ('alqueno', False, 'Es -eno.')]),
        dict(q='Fórmula general de los alcanos:', o=[('CₙH₂ₙ₊₂', True, 'Solo enlaces simples.'), ('CₙH₂ₙ', False, 'Alquenos.'), ('CₙH₂ₙ₋₂', False, 'Alquinos.'), ('CₙHₙ', False, 'No.')]),
        dict(q='CH₃COOH es…', o=[('ácido etanoico', True, 'Vinagre.'), ('etanol', False, 'Es CH₃CH₂OH.'), ('etanal', False, 'Es CH₃CHO.'), ('metanoato', False, 'No.')]),
        dict(q='Butano y metilpropano son isómeros de…', o=[('cadena', True, 'Distinto esqueleto.'), ('función', False, 'Misma función.'), ('posición', False, 'No.'), ('ninguno', False, 'Sí son isómeros.')]),
    ],
    trucos=['Primero localiza el grupo principal, luego la cadena más larga que lo contenga.', 'Radicales en orden alfabético, sin contar di-, tri-.', 'Comprueba que cada C tiene 4 enlaces.'],
    errores=['Numerar desde el extremo que da localizadores altos.', 'Olvidar hidrógenos al escribir la fórmula molecular.', 'Confundir aldehído (extremo) con cetona (interior).'],
    videos=[('qGElymCjr1A', 'Química del carbono: repaso', 'AntonioProfe')],
    mas=r'''<p>Investiga qué son los polímeros de adición (polietileno, PVC) y de condensación (poliésteres, nailon), y por qué unos se reciclan mejor que otros.</p>''',
)
