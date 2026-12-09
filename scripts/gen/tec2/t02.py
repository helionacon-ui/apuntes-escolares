from svgs import *
from ._fig import tabla


def figs():
    P = Plot(440, 260, (0, 0.25), (0, 520), pad=40)
    P.axes(xt=[0.05, 0.1, 0.15, 0.2], yt=[100, 200, 300, 400, 500], xl='ε', yl='σ (MPa)')

    def f(e):
        if e <= 0.0013:
            return 210000 * e
        if e <= 0.02:
            return 273 + (e - 0.0013) * 400
        if e <= 0.15:
            return 280 + 170 * (1 - ((0.15 - e) / 0.13) ** 2)
        return 450 - 2600 * (e - 0.15) ** 1.3 * 6
    P.curve(f, 0, 0.2, c=AC)
    P.dot(0.0013, 273, c=C4, label='límite elástico', dx=6, dy=-10, size=12)
    P.dot(0.15, 450, c=C5, label='carga máxima (σR)', dx=-60, dy=-12, size=12)
    P.dot(0.2, f(0.2), c=FG, label='rotura', dx=-20, dy=-10, size=12)
    P.label(0.03, 120, 'zona elástica: σ = E·ε', C2, 12, 'start')
    f1 = P.render('Diagrama tensión-deformación del acero')
    rows = [('Tracción', 'probeta estirada: E, límite elástico, σR, alargamiento', AC), ('Brinell', 'bola de acero: HB = 2F / [πD(D − √(D² − d²))]', C2),
            ('Vickers', 'pirámide de diamante: HV = 1,854·F/d²', C3), ('Rockwell', 'profundidad de huella; lectura directa (HRC, HRB)', C4),
            ('Charpy', 'péndulo: resiliencia = m·g·(h − h′)/S', C5), ('Fatiga', 'cargas repetidas por debajo del límite elástico', C6)]
    f2 = tabla(rows, x2=100, size=12, label='Ensayos')
    return [('El ensayo de tracción', f1, 'Hasta el límite elástico la recta cumple la ley de Hooke; después, la deformación es permanente hasta la rotura.'),
            ('Ensayos de materiales', f2, 'En Brinell y Vickers la fuerza se expresa en kilopondios (kp = kgf) y las longitudes en mm.')]


T = dict(
    n=2, id='ensayos', titulo='Ensayos de materiales', bloque='Materiales', saberes=['B1'],
    objetivo='Interpretar el diagrama tensión-deformación y calcular el módulo de Young, el límite elástico, la carga de rotura y el alargamiento; calcular durezas Brinell y Vickers y la resiliencia con el péndulo de Charpy.',
    flash=[
        'Tracción: σ = F/S₀, ε = ΔL/L₀, E = σ/ε en la zona elástica (ley de Hooke).',
        'Puntos del diagrama: límite de proporcionalidad, límite elástico, carga máxima (σR), rotura.',
        'Brinell: HB = 2F / [πD(D − √(D² − d²))], F en kp, D y d en mm.',
        'Vickers: HV = 1,854·F/d², d = media de las diagonales en mm.',
        'Charpy: resiliencia ρ = m·g·(h − h′)/S, en J/cm² (o J/m²).',
    ],
    cero=[
        'Para conocer un material se le hacen pruebas: se estira, se raya, se golpea.',
        'El ensayo de tracción estira una probeta hasta romperla y registra la fuerza y el alargamiento.',
        'El resultado es una gráfica: primero una recta (elástica) y después una curva (plástica).',
    ],
    fondo=[
        ('El ensayo de tracción', r'''<p>Una <b>probeta</b> normalizada de sección S₀ y longitud L₀ se estira en una máquina universal mientras se miden la fuerza F y el alargamiento ΔL. Se representa la tensión σ = F/S₀ frente a la deformación ε = ΔL/L₀. Zonas: <b>elástica</b> (recta: σ = E·ε; al quitar la carga la probeta recupera su longitud), <b>plástica</b> (deformación permanente; en algunos aceros aparece un escalón de fluencia), carga máxima o <b>resistencia a la tracción</b> σR y, tras la <b>estricción</b> (la sección se reduce en una zona), la <b>rotura</b>. El <b>alargamiento</b> A % = (Lf − L₀)/L₀ · 100 mide la ductilidad.</p>'''),
        ('Ensayos de dureza', r'''<p><b>Brinell</b>: una bola de acero templado de diámetro D se presiona con una fuerza F y se mide el diámetro d de la huella; la dureza es la fuerza entre el área del casquete: HB = 2F / [πD(D − √(D² − d²))] (F en kp, longitudes en mm). Se usa en materiales blandos o medios. <b>Vickers</b>: un penetrador de diamante en forma de pirámide cuadrada (136°); se miden las diagonales de la huella y HV = 1,854·F/d². Sirve para materiales muy duros y piezas finas. <b>Rockwell</b>: mide la profundidad de la huella y da la dureza en lectura directa (HRC con cono de diamante; HRB con bola). La forma de escribir el resultado indica las condiciones: «250 HB 10/3000» significa bola de 10 mm y 3000 kp.</p>'''),
        ('Resiliencia y fatiga', r'''<p>El <b>péndulo de Charpy</b> rompe de un golpe una probeta entallada. La energía absorbida es la diferencia de energía potencial del péndulo: E = m·g·(h − h′), y la <b>resiliencia</b>, esa energía dividida entre la sección de la entalla: ρ = E/S. Un material tenaz absorbe mucha energía; uno frágil, poca. Muchos aceros se vuelven frágiles a baja temperatura (transición dúctil-frágil), algo esencial en barcos. La <b>fatiga</b> es la rotura por cargas repetidas aunque sean menores que el límite elástico: ejes, alas de avión, bicicletas.</p>'''),
        ('Ensayos no destructivos', r'''<p>Permiten revisar piezas sin dañarlas: líquidos penetrantes (grietas superficiales), partículas magnéticas, ultrasonidos (defectos internos, espesores), rayos X y gammagrafía (soldaduras). Se usan en soldaduras de cascos de barcos, tuberías y depósitos de las industrias del puerto de Cartagena.</p>
<div class="box trap"><b>Cuidado</b> En la fórmula de Brinell la fuerza va en kp: si te la dan en newtons, divide entre 9,8. Y el diámetro de la huella siempre es menor que el de la bola.</div>'''),
    ],
    reel='t-t2-ensayos', sim=('traccion', 'Ensayo de tracción', 'Mueve el punto por la curva de tracción de distintos materiales y lee la tensión, la deformación y la zona en la que estás.'),
    ejemplos=[
        dict(t='Módulo de Young', enun=r'''<p>Una probeta de 10 mm de diámetro y 50 mm de longitud se alarga 0,06 mm con una carga de 20 kN, dentro de la zona elástica. Calcula σ, ε y E.</p>''',
             sol=r'''<p>S₀ = π·10²/4 = 78,54 mm². σ = 20 000/78,54 = <b>254,6 MPa</b>. ε = 0,06/50 = <b>1,2·10⁻³</b>. E = σ/ε = 254,6/0,0012 = 212 200 MPa ≈ <b>212 GPa</b> (acero).</p>'''),
        dict(t='Brinell', enun=r'''<p>Con una bola de 10 mm y una carga de 3000 kp se obtiene una huella de 4 mm de diámetro. Calcula la dureza Brinell.</p>''',
             sol=r'''<p>√(D² − d²) = √(100 − 16) = 9,165 mm. Área = πD(D − 9,165)/2 = π·10·0,835/2 = 13,11 mm². HB = 3000/13,11 = <b>229</b> (con la fórmula: 2·3000/(π·10·0,835) = 228,8). Se escribe 229 HB 10/3000.</p>'''),
        dict(t='Vickers y Charpy', enun=r'''<p>a) Calcula HV si F = 30 kp y d = 0,4 mm. b) Un péndulo de 20 kg cae desde 1 m y sube hasta 0,4 m tras romper una probeta de 0,8 cm² de sección. Calcula la resiliencia.</p>''',
             sol=r'''<p>a) HV = 1,854·30/0,4² = <b>348 HV</b>. b) E = 20·9,8·(1 − 0,4) = 117,6 J; ρ = 117,6/0,8 = <b>147 J/cm²</b>.</p>'''),
    ],
    test=[
        dict(q='En la zona elástica se cumple…', o=[
            ('σ = E·ε', True, 'Ley de Hooke.'),
            ('σ = F·S', False, 'σ = F/S.'),
            ('ε = E·σ', False, 'Al revés.'),
            ('σ = constante', False, 'Eso es la fluencia.')]),
        dict(q='La resiliencia se mide con…', o=[
            ('El péndulo de Charpy', True, 'Energía de rotura por impacto.'),
            ('Una bola de acero', False, 'Brinell.'),
            ('Una pirámide de diamante', False, 'Vickers.'),
            ('Ultrasonidos', False, 'Ensayo no destructivo.')]),
        dict(q='La estricción aparece…', o=[
            ('Después de la carga máxima', True, 'La sección se reduce en una zona.'),
            ('En la zona elástica', False, 'No.'),
            ('Antes del límite elástico', False, 'No.'),
            ('Nunca en metales', False, 'Sí aparece en los dúctiles.')]),
        dict(q='El ensayo Vickers usa…', o=[
            ('Un penetrador piramidal de diamante', True, '136° entre caras.'),
            ('Una bola de acero', False, 'Brinell.'),
            ('Un péndulo', False, 'Charpy.'),
            ('Un cono de acero', False, 'No.')]),
    ],
    trucos=['Calcula primero la sección y guárdala: la usarás en todos los apartados.', 'E del acero ≈ 200-210 GPa: si te sale muy distinto, revisa unidades.', 'Resiliencia: energía (J) entre sección de la entalla (cm²).'],
    errores=['Dividir por la sección final en vez de la inicial.', 'Olvidar que ε no tiene unidades.', 'Meter la fuerza en N en la fórmula de Brinell.'],
    videos=[('jIxwVfTuK6Q', 'Ensayo de tracción: diagrama tensión-deformación', 'Universitat Politècnica de València')],
    mas=r'''<p>El simulador de ensayo de tracción de <a href="https://www.doitpoms.ac.uk/tlplib/index.php" rel="noopener" target="_blank">DoITPoMS</a> permite comparar curvas de distintos metales (en inglés).</p>''',
)
