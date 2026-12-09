from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('Metales', 'enlace metálico: conductores, dúctiles, tenaces', AC), ('Cerámicos', 'enlace iónico/covalente: duros, frágiles, refractarios', C4),
            ('Polímeros', 'cadenas largas: ligeros, aislantes, poco rígidos', C2), ('Compuestos', 'matriz + refuerzo: fibra de vidrio o carbono', C3),
            ('Madera', 'natural, anisótropa: resiste más a lo largo de la fibra', C6), ('Textiles', 'fibras naturales o sintéticas, flexibles', C5)]
    f1 = tabla(rows, x2=120, size=12, label='Familias de materiales')
    cab = ['Mide', 'Probeta', 'Resultado']
    filas = [('Tracción', ['resistencia', 'barra', 'σ–ε, E, Re']), ('Brinell', ['dureza', 'bola', 'HB']), ('Vickers', ['dureza', 'pirámide', 'HV']),
             ('Rockwell', ['dureza', 'cono/bola', 'HRC']), ('Charpy', ['tenacidad', 'entalla', 'J (resiliencia)']), ('Fatiga', ['ciclos', 'giratoria', 'curva de Wöhler'])]
    f2 = rejilla(cab, filas, w0=74, cw=100, rh=24, size=11.5, label='Ensayos de materiales')
    return [('Familias de materiales', f1, 'El tipo de enlace entre átomos explica buena parte de las propiedades de cada familia.'),
            ('Ensayos', f2, 'Los ensayos destructivos rompen o marcan la probeta; los no destructivos (ultrasonidos, rayos X, líquidos penetrantes) revisan la pieza sin dañarla.')]


T = dict(
    n=3, id='materiales', titulo='Materiales: propiedades, ensayos y selección', bloque='Materiales y fabricación', saberes=['B1'],
    objetivo='Relacionar la estructura interna de los materiales con sus propiedades, interpretar los ensayos de tracción, dureza y resiliencia, calcular tensiones y alargamientos sencillos y elegir el material adecuado para una pieza con criterios técnicos, económicos y ambientales.',
    flash=[
        'Tensión σ = F / S (en MPa = N/mm²). Deformación unitaria ε = ΔL / L₀.',
        'Zona elástica: ley de Hooke σ = E · ε (E es el módulo de Young).',
        'Límite elástico: a partir de él la deformación es permanente. Resistencia a la tracción: tensión máxima.',
        'Dureza: resistencia a ser rayado o penetrado (Brinell, Vickers, Rockwell). Tenacidad: energía antes de romper (Charpy).',
        'Elegir material = propiedades necesarias + fabricación posible + coste + reciclado.',
    ],
    cero=[
        'Cada material se comporta distinto: el acero aguanta cargas enormes, el vidrio se rompe de un golpe, el plástico se dobla.',
        'Esas diferencias vienen de cómo están unidos sus átomos.',
        'Para comparar materiales se hacen ensayos normalizados: estirar, rayar o golpear una probeta.',
    ],
    fondo=[
        ('Estructura y propiedades', r'''<p>Los <b>metales</b> tienen enlace metálico (una «nube» de electrones compartidos): conducen la electricidad y el calor y se deforman sin romperse (son <b>dúctiles</b> y <b>maleables</b>). Sus átomos se ordenan en redes cristalinas, y las <b>aleaciones</b> (acero = hierro + carbono; latón = cobre + cinc) mejoran sus propiedades. Los <b>cerámicos</b> y vidrios, con enlaces iónicos o covalentes, son duros, aislantes y aguantan altas temperaturas, pero son <b>frágiles</b>. Los <b>polímeros</b> son cadenas largas de carbono: termoplásticos (se ablandan con el calor y se reciclan fundiéndolos), termoestables (no se funden) y elastómeros (elásticos como la goma). Los <b>materiales compuestos</b> combinan una matriz y un refuerzo.</p>'''),
        ('Propiedades que importan', r'''<p><b>Mecánicas</b>: resistencia, elasticidad, plasticidad, dureza, tenacidad (lo contrario de fragilidad), fatiga (rotura por cargas repetidas). <b>Térmicas</b>: conductividad, dilatación, temperatura de fusión. <b>Eléctricas</b>: conductores, semiconductores y aislantes. <b>Químicas</b>: resistencia a la corrosión y a la oxidación (clave junto al mar: en el puerto de Cartagena el acero se pinta o se galvaniza, y en los barcos se usan aceros y aleaciones resistentes al agua salada). <b>Ecológicas</b>: si es reciclable, renovable, tóxico, y cuánta energía costó producirlo.</p>'''),
        ('El ensayo de tracción', r'''<p>Se estira una probeta normalizada hasta romperla y se registra la fuerza y el alargamiento. Con ellos se dibuja la curva <b>tensión-deformación</b>: σ = F / S₀ y ε = ΔL / L₀. Primero hay una zona <b>elástica</b> recta, donde σ = E · ε (ley de Hooke) y la probeta recupera su longitud al descargar; la pendiente es el <b>módulo de Young</b> E (unos 210 GPa en el acero, unos 70 GPa en el aluminio). Al superar el <b>límite elástico</b> empieza la zona <b>plástica</b>: la deformación ya es permanente. La tensión máxima es la <b>resistencia a la tracción</b>; después la probeta se estrecha (estricción) y rompe. En el diseño se trabaja con una <b>tensión admisible</b> = límite elástico / coeficiente de seguridad.</p>
<div class="box trap"><b>Cuidado</b> Trabaja en N y mm²: así la tensión sale directamente en MPa. Si usas m², recuerda que 1 MPa = 10⁶ Pa.</div>'''),
        ('Dureza, resiliencia y selección', r'''<p>En los ensayos de <b>dureza</b> se clava un penetrador con una carga conocida y se mide la huella: bola de acero o metal duro (<b>Brinell</b>, HB = carga / área de la huella), pirámide de diamante (<b>Vickers</b>) o cono (<b>Rockwell</b>, lectura directa). El ensayo <b>Charpy</b> rompe de un golpe de péndulo una probeta con entalla: la energía absorbida mide la <b>tenacidad</b>. Para <b>seleccionar</b> un material se listan las exigencias (cargas, temperatura, ambiente, peso, aspecto), se descartan los que no cumplen y se comparan los restantes por coste, facilidad de fabricación y ciclo de vida.</p>'''),
    ],
    reel='tec1-t3-materiales', sim=('traccion', 'Ensayo de tracción', 'Elige un material y avanza el ensayo: el punto recorre la curva tensión-deformación y se indica en qué zona está la probeta.'),
    ejemplos=[
        dict(t='Tensión y alargamiento', enun=r'''<p>Un tirante de acero de 10 mm de diámetro y 2 m de longitud soporta 12 kN. Con E = 210 GPa, calcula la tensión y el alargamiento.</p>''',
             sol=r'''<p>S = π · 10² / 4 = 78,5 mm². σ = 12 000 / 78,5 = <b>153 MPa</b>. ε = σ / E = 153 / 210 000 = 7,3·10⁻⁴. ΔL = ε · L = 7,3·10⁻⁴ × 2000 = <b>1,46 mm</b>.</p>'''),
        dict(t='Dimensionar', enun=r'''<p>Ese mismo acero tiene un límite elástico de 275 MPa. Con un coeficiente de seguridad de 2, ¿qué diámetro mínimo necesita el tirante para 12 kN?</p>''',
             sol=r'''<p>σ admisible = 275 / 2 = 137,5 MPa. S = F / σadm = 12 000 / 137,5 = 87,3 mm². d = √(4S/π) = <b>10,5 mm</b>: el de 10 mm se queda corto con ese margen; se elegiría uno de 12 mm.</p>'''),
        dict(t='Seleccionar', enun=r'''<p>Hay que elegir el material de unas barandillas para el paseo marítimo de un puerto: ambiente salino, exterior, necesitan resistencia y poco mantenimiento. ¿Acero al carbono pintado, acero inoxidable o PVC?</p>''',
             sol=r'''<p>El PVC no tiene resistencia suficiente para una barandilla de seguridad. El acero al carbono pintado es barato, pero se oxida en cuanto se daña la pintura y exige mantenimiento. El <b>acero inoxidable</b> de grado adecuado para ambiente marino (con molibdeno, tipo 316) resiste la corrosión con poco mantenimiento y es reciclable: es la mejor opción aunque cueste más al principio.</p>'''),
    ],
    test=[
        dict(q='En la zona elástica de la curva tensión-deformación…', o=[
            ('La probeta recupera su longitud al descargar', True, 'Ley de Hooke.'),
            ('La deformación es permanente', False, 'Eso es la zona plástica.'),
            ('La probeta se estrecha', False, 'Eso es la estricción.'),
            ('La tensión baja', False, 'Sube proporcionalmente.')]),
        dict(q='Un material frágil es el que…', o=[
            ('Rompe con poca deformación plástica', True, 'Como el vidrio o la fundición.'),
            ('Es poco duro', False, 'Puede ser muy duro.'),
            ('Pesa poco', False, 'No tiene relación.'),
            ('Se oxida fácilmente', False, 'No.')]),
        dict(q='¿Qué ensayo mide la energía que absorbe un material al romper de un golpe?', o=[
            ('Charpy', True, 'Péndulo y probeta con entalla.'),
            ('Brinell', False, 'Mide dureza.'),
            ('Tracción', False, 'Estira lentamente.'),
            ('Vickers', False, 'Mide dureza.')]),
        dict(q='Una fuerza de 5000 N sobre una sección de 50 mm² produce una tensión de…', o=[
            ('100 MPa', True, '5000 / 50 N/mm².'),
            ('250 000 MPa', False, 'Has multiplicado.'),
            ('0,01 MPa', False, 'Al revés.'),
            ('10 MPa', False, 'No.')]),
    ],
    trucos=['N/mm² = MPa: trabaja siempre en esas unidades.', 'Para una sección circular, S = π·d²/4, no π·d².', 'Si el ejercicio da coeficiente de seguridad, divide primero el límite elástico.'],
    errores=['Usar el radio como si fuera el diámetro en la fórmula del área.', 'Olvidar pasar los GPa a MPa (× 1000).', 'Confundir dureza (resistir el rayado) con tenacidad (resistir el golpe).'],
    videos=[('jIxwVfTuK6Q', 'Ensayo de tracción: diagrama tensión-deformación', 'Universitat Politècnica de València')],
    mas=r'''<p>Mira tu entorno con ojos de ingeniería: ¿por qué las bicicletas buenas son de aluminio o de fibra de carbono, las sartenes de acero o aluminio con mango de plástico termoestable, y las tuberías de casa de cobre o de plástico? Escribe para cada objeto qué propiedad decidió su material.</p>''',
)
