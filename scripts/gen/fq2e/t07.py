from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 240, (0, 6), (0, 12), pad=34)
    P.axes(xt=[1, 2, 3, 4, 5], yt=[2, 4, 6, 8, 10])
    P.curve(lambda x: 2 * x, a=0, b=5, c=AC)
    P.curve(lambda x: 1 * x, a=0, b=5.8, c=C4)
    P.label(5, 10.6, 'muelle duro (k = 2 N/cm)', AC, 12, 'end')
    P.label(5.8, 4.6, 'muelle blando (k = 1 N/cm)', C4, 12, 'end')
    P.label(5.9, .8, 'Δl (cm)', MU, 11, 'end'); P.label(.2, 11.6, 'F (N)', MU, 11, 'start')
    f1 = P.render('Ley de Hooke: la fuerza es proporcional al alargamiento')
    rows = [('Peso', 'P = m · g (g ≈ 9,8 N/kg en la Tierra)', AC), ('Normal', 'la superficie empuja, perpendicular a ella', C2), ('Rozamiento', 'se opone al deslizamiento', C3),
            ('Elástica', 'F = k · Δl (ley de Hooke)', C4), ('Resultante', 'suma vectorial de todas las fuerzas', C5)]
    f2 = tabla(rows, x2=120, size=12.5, label='Fuerzas frecuentes')
    return [('Fuerzas que deforman', f1, 'Hasta su límite de elasticidad, el muelle recupera su forma al quitar la fuerza.'),
            ('Tipos de fuerzas', f2, 'Las fuerzas se miden en newtons (N) con un dinamómetro.')]


T = dict(
    n=7, id='fuerzas', titulo='Las fuerzas y sus efectos', bloque='La interacción', saberes=['D2'],
    objetivo='Reconocer las fuerzas como interacciones que deforman o cambian el movimiento, representarlas como vectores, calcular resultantes sencillas, aplicar la ley de Hooke y distinguir masa y peso.',
    flash=[
        'Fuerza: interacción que deforma un cuerpo o cambia su movimiento. Unidad: newton (N).',
        'Es un vector: módulo, dirección, sentido y punto de aplicación.',
        'Ley de Hooke: F = k · Δl.',
        'Peso: P = m · g; la masa no cambia, el peso depende del planeta.',
        'Resultante: misma dirección y sentido, se suman; sentido contrario, se restan.',
    ],
    cero=[
        'Empujar, tirar, atraer o repeler: todo eso son fuerzas.',
        'Las fuerzas siempre aparecen entre dos cuerpos.',
        'Un objeto en reposo puede tener fuerzas encima que se compensan.',
    ],
    fondo=[
        ('Fuerzas y vectores', r'''<p>Una fuerza se dibuja como una flecha. Si dos personas tiran de una cuerda hacia el mismo lado con 200 N y 150 N, la <b>resultante</b> es 350 N; si tiran en sentidos opuestos, 50 N hacia el lado del más fuerte. Si son perpendiculares, se usa Pitágoras: \(\sqrt{30^2+40^2}=50\) N. Si la resultante es cero, el cuerpo sigue en reposo o con velocidad constante.</p>'''),
        ('Ley de Hooke', r'''<p>Un muelle se alarga de forma proporcional a la fuerza: \(F=k\,\Delta l\). La constante \(k\) indica su rigidez. Si un muelle se alarga 4 cm con 2 N, \(k=0,5\) N/cm, y con 3 N se alargará 6 cm. Así funciona el <b>dinamómetro</b>. Si se supera el <b>límite de elasticidad</b>, el muelle queda deformado.</p>'''),
        ('Masa, peso y rozamiento', r'''<p>La <b>masa</b> (kg) es la cantidad de materia; el <b>peso</b> (N) es la fuerza con que un planeta la atrae: \(P=m\,g\). Una persona de 60 kg pesa unos 588 N en la Tierra y 98 N en la Luna (\(g\approx1,6\) N/kg). El <b>rozamiento</b> se opone al deslizamiento: permite caminar y frenar, pero desgasta y calienta las piezas de las máquinas.</p>
<div class="box trap"><b>Cuidado</b> Decir «peso 60 kilos» es hablar de masa; el peso se mide en newtons.</div>'''),
    ],
    reel='fq2-t7-fuerzas', sim=('muelle', 'Muelle y dinamómetro', 'Cuelga masas de un muelle y cambia su constante y el planeta: verás el peso, el alargamiento y si se supera el límite elástico.'),
    ejemplos=[
        dict(t='Hooke', enun='Un muelle se alarga 5 cm al colgarle 10 N. ¿Cuánto se alargará con 16 N?',
             sol=r'''<p>\(k=\frac{10}{5}=2\) N/cm; \(\Delta l=\frac{16}{2}\).</p><p class="sol-ok">8 cm.</p>'''),
        dict(t='Peso', enun='Un astronauta tiene 80 kg de masa. ¿Cuánto pesa en la Tierra (g = 9,8 N/kg) y en Marte (g = 3,7 N/kg)?',
             sol=r'''<p>\(P=80\cdot9,8\) y \(P=80\cdot3,7\).</p><p class="sol-ok">784 N y 296 N; su masa sigue siendo 80 kg.</p>'''),
        dict(t='Resultante', enun='Un barco del puerto de Cartagena es remolcado por dos lanchas con 3000 N hacia el norte y 4000 N hacia el este. ¿Resultante?',
             sol=r'''<p>Perpendiculares: \(\sqrt{3000^2+4000^2}\).</p><p class="sol-ok">5000 N hacia el noreste.</p>'''),
    ],
    test=[
        dict(q='La unidad de fuerza en el SI es…', o=[
            ('el newton', True, 'N.'),
            ('el kilogramo', False, 'Es de masa.'),
            ('el julio', False, 'Es de energía.'),
            ('el vatio', False, 'Es de potencia.')]),
        dict(q='Si viajas a la Luna, tu masa…', o=[
            ('no cambia', True, 'Cambia el peso.'),
            ('disminuye', False, 'Es el peso lo que disminuye.'),
            ('aumenta', False, 'No.'),
            ('desaparece', False, 'No.')]),
        dict(q='Dos fuerzas de 10 N en sentidos opuestos dan una resultante de…', o=[
            ('0 N', True, 'Se compensan.'),
            ('20 N', False, 'Se restan.'),
            ('10 N', False, 'No.'),
            ('100 N', False, 'No.')]),
        dict(q='En la ley de Hooke, k representa…', o=[
            ('la rigidez del muelle', True, 'N/m o N/cm.'),
            ('la masa', False, 'No.'),
            ('la gravedad', False, 'No.'),
            ('el alargamiento', False, 'Es Δl.')]),
    ],
    trucos=['Dibuja siempre las fuerzas como flechas.', 'Masa en kg, peso en N.', 'Hooke: doble fuerza, doble alargamiento.'],
    errores=['Confundir masa y peso.', 'Sumar fuerzas opuestas.', 'Olvidar las unidades de k.'],
    videos=[('bloqtMUkn5Q', 'Las fuerzas: leyes de Newton', 'AntonioProfe')],
    mas=r'''<p>Construye un dinamómetro casero con una goma elástica y una regla. Calíbralo con objetos de masa conocida y comprueba si cumple la ley de Hooke.</p>''',
)
