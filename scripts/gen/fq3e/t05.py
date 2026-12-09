from svgs import *
from ._fig import rejilla, tabla


def figs():
    filas = [('Entre', ['metal + no metal', 'no metales', 'metales']), ('Electrones', ['se ceden y captan', 'se comparten', 'nube común']),
             ('Estado', ['sólidos cristalinos', 'gases, líquidos o sólidos', 'sólidos (salvo Hg)']), ('Conducen', ['disueltos o fundidos', 'no (en general)', 'sí, siempre']),
             ('Ejemplo', ['NaCl (sal)', 'H₂O, CO₂, O₂', 'Cu, Fe, Al'])]
    f1 = rejilla(['Iónico', 'Covalente', 'Metálico'], filas, w0=90, cw=125, rh=28, size=11, label='Tipos de enlace')
    rows = [('Óxidos', 'O con otro elemento: CO₂ dióxido de carbono', C4), ('Hidruros', 'H con metal: NaH hidruro de sodio', C2), ('Ácidos hidrácidos', 'HCl ácido clorhídrico', C5),
            ('Sales binarias', 'NaCl cloruro de sodio', AC), ('Hidróxidos', 'NaOH hidróxido de sodio', C6), ('Oxoácidos', 'H₂SO₄ ácido sulfúrico', C3)]
    f2 = tabla(rows, x2=130, size=12.5, label='Formulación inorgánica')
    return [('Enlaces', f1, 'El tipo de enlace explica las propiedades.'),
            ('Formulación', f2, 'Nomenclatura con prefijos (IUPAC) y nombres tradicionales aceptados.')]


T = dict(
    n=5, id='enlace', titulo='El enlace químico y la formulación', bloque='La materia', saberes=['B2'],
    objetivo='Explicar la regla del octeto y los enlaces iónico, covalente y metálico, relacionarlos con las propiedades de las sustancias y nombrar y formular compuestos inorgánicos binarios y ternarios sencillos según la IUPAC.',
    flash=[
        'Regla del octeto: los átomos tienden a tener 8 electrones en la última capa.',
        'Iónico: metal cede, no metal capta → red cristalina (NaCl).',
        'Covalente: no metales comparten electrones (H₂O, CO₂, diamante).',
        'Metálico: nube de electrones; buenos conductores, dúctiles y maleables.',
        'Formulación: prefijos mono-, di-, tri-… (dióxido de carbono, CO₂).',
    ],
    cero=[
        'Los átomos se unen para ser más estables.',
        'Pueden darse electrones, compartirlos o ponerlos en común.',
        'Según cómo se unan, la sustancia tendrá unas propiedades u otras.',
    ],
    fondo=[
        ('Por qué se unen los átomos', r'''<p>Los gases nobles casi no reaccionan porque tienen la capa de valencia llena. Los demás átomos tienden a conseguir esa configuración (<b>regla del octeto</b>): perdiendo, ganando o compartiendo electrones.</p>'''),
        ('Tipos de enlace', r'''<p><b>Iónico</b>: entre un metal y un no metal. El sodio cede un electrón al cloro; los iones Na⁺ y Cl⁻ se atraen y forman una red cristalina: duros, frágiles, con alto punto de fusión, solubles en agua y conductores disueltos o fundidos. La sal de las salinas de San Pedro del Pinatar es NaCl. <b>Covalente</b>: entre no metales que comparten pares de electrones; forma moléculas (H₂O, CO₂) o redes (diamante, cuarzo). <b>Metálico</b>: los átomos de metal ceden electrones a una «nube» común; por eso conducen la electricidad y se pueden estirar en hilos.</p>'''),
        ('Formulación inorgánica', r'''<p>En la fórmula se escribe primero el elemento menos electronegativo. Para nombrar con prefijos se indica cuántos átomos hay: Fe₂O₃ es trióxido de dihierro; también se acepta óxido de hierro(III), con el número de oxidación. Ejemplos útiles: H₂O agua, NH₃ amoniaco, CH₄ metano, HCl ácido clorhídrico, NaOH hidróxido de sodio, CaCO₃ carbonato de calcio, H₂SO₄ ácido sulfúrico.</p>
<div class="box trap"><b>Cuidado</b> Una sal iónica no está formada por moléculas: NaCl indica la proporción 1:1 en la red.</div>'''),
    ],
    reel='fq3-t5-enlace', sim=('enlace', 'Tipo de enlace', 'Elige dos elementos: la diferencia de electronegatividad decide si el enlace es iónico, covalente polar o apolar, y verás hacia dónde se desplazan los electrones.'),
    ejemplos=[
        dict(t='Enlace', enun='¿Qué tipo de enlace hay en el KBr, el Cl₂ y el cobre?',
             sol='<p>KBr: iónico (metal + no metal). Cl₂: covalente (no metales). Cu: metálico.</p><p class="sol-ok">Iónico, covalente, metálico.</p>'),
        dict(t='Propiedades', enun='Una sustancia funde a 801 °C, es dura y conduce la electricidad solo disuelta. ¿Qué enlace tiene?',
             sol='<p>Iónico: red cristalina con alto punto de fusión y iones libres solo al disolverse o fundirse.</p><p class="sol-ok">Iónico (es el NaCl).</p>'),
        dict(t='Formular', enun='Nombra con prefijos: SO₃, PCl₅ y Al₂O₃.',
             sol='<p>Trióxido de azufre, pentacloruro de fósforo y trióxido de dialuminio (u óxido de aluminio).</p><p class="sol-ok">Prefijos según el número de átomos.</p>'),
    ],
    test=[
        dict(q='El enlace entre sodio y cloro es…', o=[
            ('iónico', True, 'Metal + no metal.'),
            ('covalente', False, 'Sería entre no metales.'),
            ('metálico', False, 'Solo metales.'),
            ('de hidrógeno', False, 'Es una fuerza intermolecular.')]),
        dict(q='Los metales conducen la electricidad porque…', o=[
            ('tienen electrones libres', True, 'La nube electrónica.'),
            ('son duros', False, 'No es la causa.'),
            ('tienen iones fijos', False, 'No.'),
            ('comparten pares de electrones', False, 'Eso es covalente.')]),
        dict(q='CO₂ se nombra…', o=[
            ('dióxido de carbono', True, 'Dos oxígenos.'),
            ('monóxido de carbono', False, 'Es CO.'),
            ('carbonato', False, 'Es un anión.'),
            ('óxido de dicarbono', False, 'No.')]),
        dict(q='La fórmula del hidróxido de sodio es…', o=[
            ('NaOH', True, 'Sosa cáustica.'),
            ('NaCl', False, 'Cloruro de sodio.'),
            ('NaH', False, 'Hidruro.'),
            ('Na₂O', False, 'Óxido de sodio.')]),
    ],
    trucos=['Metal + no metal = iónico; no metal + no metal = covalente.', 'Prefijos: mono, di, tri, tetra, penta.', 'Menos electronegativo a la izquierda.'],
    errores=['Hablar de moléculas de NaCl.', 'Pensar que todos los covalentes son gases.', 'Olvidar los subíndices al nombrar.'],
    videos=[('dNz4n8P9gvg', 'Enlace químico (Física y Química 3.º ESO)', 'AntonioProfe')],
    mas=r'''<p>Disuelve sal y azúcar en agua y comprueba con un circuito de pila y LED (con ayuda) cuál conduce la electricidad. Explica por qué.</p>''',
)
