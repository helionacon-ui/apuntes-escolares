from svgs import *
from ._fig import tabla, caja


def figs():
    b = caja(10, 10, 160, 110, 'Cúbica centrada (BCC)', ['átomos por celda: 2', 'empaquetamiento: 0,68', 'Fe α, Cr, W'], AC)
    b += caja(180, 10, 160, 110, 'Caras centradas (FCC)', ['átomos por celda: 4', 'empaquetamiento: 0,74', 'Fe γ, Al, Cu, Ni'], C2)
    b += caja(350, 10, 160, 110, 'Hexagonal compacta', ['átomos por celda: 6', 'empaquetamiento: 0,74', 'Mg, Zn, Ti'], C3)
    f1 = svg(520, 130, b, 'Redes cristalinas de los metales')
    rows = [('Mecánicas', 'resistencia, dureza, tenacidad, ductilidad, fragilidad', AC), ('Térmicas', 'conductividad, dilatación, temperatura de fusión', C2),
            ('Eléctricas', 'conductores, semiconductores, aislantes', C3), ('Químicas', 'oxidación y corrosión', C4),
            ('Tecnológicas', 'maleabilidad, soldabilidad, colabilidad, maquinabilidad', C5), ('Ecológicas', 'reciclabilidad, toxicidad, energía de fabricación', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Propiedades de los materiales')
    return [('Estructura cristalina', f1, 'Los metales cristalizan en redes ordenadas; la red explica propiedades como la ductilidad: las FCC (aluminio, cobre) son muy dúctiles.'),
            ('Propiedades', f2, 'Elegir un material es equilibrar propiedades, coste y sostenibilidad.')]


T = dict(
    n=1, id='materiales', titulo='Materiales: estructura y propiedades', bloque='Materiales', saberes=['B1', 'A1'],
    objetivo='Relacionar la estructura interna de los materiales con sus propiedades, clasificar metales, polímeros, cerámicos y compuestos, y calcular tensiones, deformaciones y masas a partir de sus datos.',
    flash=[
        'Enlace metálico → conductividad y ductilidad; iónico y covalente → cerámicos duros y frágiles; cadenas → polímeros.',
        'Redes: BCC (2 átomos/celda, 0,68), FCC (4, 0,74), HC (6, 0,74).',
        'Tensión σ = F/S (Pa = N/m²; 1 MPa = 1 N/mm²). Deformación unitaria ε = ΔL/L₀ (sin unidades).',
        'Aleaciones férreas: acero (C < 2,11 %) y fundición (C > 2,11 %).',
        'Tenaz = absorbe energía antes de romperse; frágil = rompe sin deformarse; dúctil = se estira en hilos.',
    ],
    cero=[
        'Todo objeto está hecho de un material elegido por sus propiedades: el acero de un barco, el plástico de una botella.',
        'Las propiedades dependen de cómo se unen los átomos por dentro.',
        'En la PAU se calcula sobre todo con tensiones (fuerza entre superficie).',
    ],
    fondo=[
        ('Estructura de los materiales', r'''<p>Los <b>metales</b> tienen enlace metálico: los electrones se mueven libremente, de ahí que conduzcan bien la electricidad y el calor y se deformen sin romperse. Sus átomos se ordenan en <b>redes cristalinas</b>: cúbica centrada en el cuerpo (BCC: Fe α, cromo, wolframio), cúbica centrada en las caras (FCC: Fe γ, aluminio, cobre, níquel) y hexagonal compacta (HC: magnesio, cinc, titanio). El <b>factor de empaquetamiento</b> es la fracción del volumen de la celda ocupada por átomos (0,68 en BCC; 0,74 en FCC y HC). Algunos metales cambian de red con la temperatura (<b>alotropía</b>): el hierro es BCC por debajo de 912 °C y FCC por encima, lo que permite los tratamientos térmicos del acero. Los <b>cerámicos</b> (enlaces iónicos y covalentes) son duros, refractarios y frágiles; los <b>polímeros</b> son cadenas largas de carbono (termoplásticos, termoestables y elastómeros); los <b>compuestos</b> combinan una matriz y un refuerzo (fibra de carbono, hormigón armado).</p>'''),
        ('Propiedades', r'''<p><b>Mecánicas</b>: resistencia (tensión que soporta), dureza (resistencia a ser rayado o penetrado), tenacidad (energía absorbida antes de romper), fragilidad (lo contrario), elasticidad (recupera la forma), plasticidad (deformación permanente), ductilidad (estirarse en hilos) y maleabilidad (en láminas). <b>Térmicas</b>: conductividad, dilatación (ΔL = α·L₀·ΔT), calor específico. <b>Eléctricas</b>: resistividad. <b>Químicas</b>: corrosión. <b>Ecológicas</b>: reciclabilidad, energía incorporada, toxicidad. En los astilleros de Cartagena se construyen barcos y submarinos de acero de alta resistencia, soldable y tenaz a baja temperatura: un ejemplo de selección de materiales por varias propiedades a la vez.</p>'''),
        ('Tensión y deformación', r'''<p>Si una fuerza F actúa sobre una sección S, la <b>tensión</b> es σ = F/S, en pascales (N/m²) o, más cómodo, en <b>MPa = N/mm²</b>. La <b>deformación unitaria</b> es ε = ΔL/L₀ (adimensional o en %). En la zona elástica se cumple la <b>ley de Hooke</b>: σ = E·ε, donde E es el módulo de elasticidad o de Young (acero ≈ 210 GPa; aluminio ≈ 70 GPa). El <b>coeficiente de seguridad</b> n relaciona la tensión límite del material con la tensión de trabajo admisible: σ<sub>adm</sub> = σ<sub>límite</sub>/n.</p>'''),
        ('Aleaciones y materiales en la industria', r'''<p>Los <b>aceros</b> son aleaciones de hierro con menos de 2,11 % de carbono: al aumentar el carbono aumentan la dureza y la resistencia y disminuyen la ductilidad y la soldabilidad. Los aceros inoxidables llevan al menos un 10,5 % de cromo. Las <b>fundiciones</b> (más de 2,11 % de C) se moldean bien pero son frágiles. Entre los no férreos destacan el aluminio (ligero, resistente a la corrosión), el cobre (conductor) y sus aleaciones latón (Cu-Zn) y bronce (Cu-Sn), y el titanio (ligero y muy resistente). La industria química del valle de Escombreras, en Cartagena, necesita aceros resistentes a la corrosión y a altas temperaturas.</p>
<div class="box trap"><b>Cuidado</b> Con el diámetro en mm, la sección sale en mm² y la tensión, en N/mm² = MPa: no mezcles metros y milímetros.</div>'''),
    ],
    reel='t-t1-materiales', sim=('tension', 'Tensión en una barra', 'Elige el material, el diámetro de la barra y la carga: calcula la tensión, el alargamiento y si la barra trabaja con seguridad.'),
    ejemplos=[
        dict(t='Tensión', enun=r'''<p>Una barra de acero de 10 mm de diámetro soporta una carga de tracción de 15 kN. Calcula la tensión.</p>''',
             sol=r'''<p>S = π·d²/4 = π·10²/4 = 78,54 mm². σ = F/S = 15 000/78,54 = <b>191 MPa</b>.</p>'''),
        dict(t='Alargamiento', enun=r'''<p>La barra anterior mide 2 m y E = 210 GPa. ¿Cuánto se alarga?</p>''',
             sol=r'''<p>ε = σ/E = 191/210 000 = 9,09·10⁻⁴. ΔL = ε·L₀ = 9,09·10⁻⁴ · 2000 mm = <b>1,82 mm</b>.</p>'''),
        dict(t='Diámetro mínimo', enun=r'''<p>Un tirante de acero (límite elástico 275 MPa) debe soportar 40 kN con coeficiente de seguridad 2. Calcula el diámetro mínimo.</p>''',
             sol=r'''<p>σ<sub>adm</sub> = 275/2 = 137,5 MPa. S = F/σ<sub>adm</sub> = 40 000/137,5 = 290,9 mm². d = √(4S/π) = √(4·290,9/π) = <b>19,2 mm</b> (se elegiría 20 mm).</p>'''),
    ],
    test=[
        dict(q='1 MPa equivale a…', o=[
            ('1 N/mm²', True, '10⁶ N/m² = 1 N/mm².'),
            ('1 N/m²', False, 'Eso es 1 Pa.'),
            ('1 kN/m²', False, '1 kPa.'),
            ('1 N/cm²', False, '0,01 MPa.')]),
        dict(q='¿Qué red tiene el aluminio?', o=[
            ('FCC', True, 'Por eso es tan dúctil.'),
            ('BCC', False, 'Fe α, Cr.'),
            ('HC', False, 'Mg, Zn.'),
            ('Amorfa', False, 'Es cristalino.')]),
        dict(q='La tenacidad es…', o=[
            ('La energía que absorbe un material antes de romperse', True, 'Se mide con el péndulo Charpy.'),
            ('La resistencia a ser rayado', False, 'Dureza.'),
            ('La capacidad de estirarse en hilos', False, 'Ductilidad.'),
            ('Recuperar la forma', False, 'Elasticidad.')]),
        dict(q='Un acero tiene…', o=[
            ('Menos de 2,11 % de carbono', True, 'Por encima, fundición.'),
            ('Más de 2,11 % de carbono', False, 'Fundición.'),
            ('Al menos 10,5 % de carbono', False, 'Eso es el cromo del inoxidable.'),
            ('Nada de carbono', False, 'Hierro puro.')]),
    ],
    trucos=['Trabaja en N y mm: la tensión sale en MPa.', 'Si piden diámetro mínimo, redondea siempre hacia arriba.', 'Relaciona propiedad y estructura: enlace metálico = conductor y dúctil.'],
    errores=['Usar el radio en lugar del diámetro en π·d²/4.', 'Olvidar dividir el límite entre el coeficiente de seguridad.', 'Confundir dureza y tenacidad.'],
    videos=[('-0h0iSaoyZ0', 'Estructura cristalina de los metales', 'Instituto de Enseñanza Zoco (Córdoba)')],
    mas=r'''<p>La web <a href="https://www.doitpoms.ac.uk/tlplib/index.php" rel="noopener" target="_blank">DoITPoMS (Universidad de Cambridge)</a> tiene animaciones sobre redes cristalinas y propiedades de los materiales (en inglés).</p>''',
)
