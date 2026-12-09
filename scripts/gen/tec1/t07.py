from svgs import *
from ._fig import tabla


def res_h(x, y, n, c):
    return f'<rect x="{x - 24}" y="{y - 8}" width="48" height="16" fill="var(--bg,#fff)" stroke="{c}" stroke-width="2"/>' + txt(x, y - 14, n, c, 12, 'middle', True)


def res_v(x, y, n, c):
    return f'<rect x="{x - 8}" y="{y - 24}" width="16" height="48" fill="var(--bg,#fff)" stroke="{c}" stroke-width="2"/>' + txt(x + 14, y + 4, n, c, 12, 'start', True)


def circuito():
    b = arrow_defs()
    b += line(40, 40, 360, 40, FG, 2) + line(40, 160, 360, 160, FG, 2) + line(40, 40, 40, 88, FG, 2) + line(40, 112, 40, 160, FG, 2)
    b += line(250, 40, 250, 160, FG, 2) + line(360, 40, 360, 160, FG, 2)
    b += line(26, 88, 54, 88, FG, 3) + line(32, 112, 48, 112, FG, 3) + txt(20, 92, '+', C4, 13, 'end', True) + txt(64, 104, '12 V', C4, 12, 'start', True)
    b += res_h(140, 40, 'R₁ = 4 Ω', AC) + res_v(250, 100, 'R₂ = 6 Ω', C2) + res_v(360, 100, 'R₃ = 12 Ω', C3)
    b += f'<circle cx="250" cy="40" r="4" fill="{FG}"/><circle cx="250" cy="160" r="4" fill="{FG}"/>'
    b += line(70, 30, 100, 30, C4, 1.4, arrow=True) + txt(85, 24, 'I = 1,5 A', C4, 11, 'middle', True)
    return svg(430, 180, b, 'Circuito mixto')


def figs():
    rows = [('Ley de Ohm', 'V = I · R', AC), ('Serie', 'R = R₁ + R₂ + … · misma I', C2), ('Paralelo', '1/R = 1/R₁ + 1/R₂ + … · misma V', C3),
            ('1.ª de Kirchhoff', 'en un nudo: Σ I entrantes = Σ I salientes', C4), ('2.ª de Kirchhoff', 'en una malla: Σ fem = Σ I · R', C5),
            ('Potencia y energía', 'P = V · I = I² · R · E = P · t (kWh)', C6)]
    return [('Circuito mixto', circuito(), 'R₂ y R₃ en paralelo equivalen a 6 · 12 / 18 = 4 Ω; en serie con R₁ dan 8 Ω. I = 12 / 8 = 1,5 A.'),
            ('Leyes de los circuitos', tabla(rows, x2=150, size=12, label='Leyes de los circuitos de continua'), 'Con estas seis fórmulas se resuelve cualquier circuito de corriente continua de este curso.')]


T = dict(
    n=7, id='continua', titulo='Circuitos de corriente continua', bloque='Sistemas eléctricos y electrónicos', saberes=['D1'],
    objetivo='Resolver circuitos de corriente continua en serie, en paralelo y mixtos con la ley de Ohm y las leyes de Kirchhoff, calcular potencias y energías, interpretar esquemas normalizados y medir con el polímetro.',
    flash=[
        'V = I · R. Tensión en voltios (V), intensidad en amperios (A), resistencia en ohmios (Ω).',
        'Serie: se suman las resistencias; la intensidad es la misma. Paralelo: se suman las inversas; la tensión es la misma.',
        'Dos en paralelo: R = R₁ · R₂ / (R₁ + R₂).',
        'Kirchhoff: lo que entra en un nudo sale; en una malla, las subidas de tensión igualan a las caídas.',
        'P = V · I = I² · R = V² / R. Energía E = P · t; 1 kWh = 3,6 MJ.',
    ],
    cero=[
        'La corriente eléctrica es un movimiento de cargas que necesita un camino cerrado: el circuito.',
        'La pila empuja (tensión), los cables conducen y los receptores (bombillas, motores) usan la energía.',
        'La resistencia mide cuánto le cuesta a la corriente atravesar un elemento.',
    ],
    fondo=[
        ('Magnitudes y ley de Ohm', r'''<p>La <b>intensidad</b> I es la carga que pasa por segundo (A); la <b>tensión</b> o diferencia de potencial V es la energía por unidad de carga que el generador da o el receptor consume (V); la <b>resistencia</b> R mide la oposición al paso de corriente (Ω). En un conductor, R = ρ · L / S: crece con la longitud y disminuye con la sección (por eso los cables de la vitrocerámica son más gruesos). La <b>ley de Ohm</b>, V = I · R, relaciona las tres. En corriente continua la corriente circula siempre en el mismo sentido: pilas, baterías, placas solares, cargadores.</p>'''),
        ('Serie, paralelo y mixtos', r'''<p>En <b>serie</b> la corriente solo tiene un camino: la intensidad es la misma y las tensiones se reparten (V = V₁ + V₂); R total = R₁ + R₂ + … Si un elemento se abre, todo se apaga. En <b>paralelo</b> todos los elementos tienen la misma tensión y la corriente se reparte (I = I₁ + I₂); 1/R = 1/R₁ + 1/R₂ + …, y la resistencia total es menor que la menor. Así están conectados los enchufes de casa. Un circuito <b>mixto</b> se resuelve por pasos: se reduce a una resistencia equivalente, se calcula la intensidad total y se «deshace» el camino calculando tensiones e intensidades de cada parte.</p>'''),
        ('Leyes de Kirchhoff', r'''<p><b>Ley de los nudos</b>: la suma de las intensidades que entran en un nudo es igual a la suma de las que salen (la carga no se acumula). <b>Ley de las mallas</b>: en cualquier recorrido cerrado, la suma de las fuerzas electromotrices es igual a la suma de las caídas de tensión I · R. Se usan cuando el circuito tiene varias fuentes o no se puede reducir: se asigna un sentido a cada intensidad, se plantean las ecuaciones y se resuelve el sistema. Si una intensidad sale negativa, el sentido real es el contrario.</p>
<div class="box trap"><b>Cuidado</b> En paralelo no se suman las resistencias: 6 Ω y 12 Ω en paralelo dan 4 Ω, menos que la menor de las dos.</div>'''),
        ('Potencia, energía y medida', r'''<p>La <b>potencia</b> de un elemento es P = V · I; en una resistencia, P = I² · R = V² / R, y se convierte en calor (efecto Joule: estufas, fusibles, y también pérdidas en los cables). La <b>energía</b> es E = P · t; la compañía eléctrica la cobra en kWh. El <b>polímetro</b> mide tensión (en paralelo con el elemento), intensidad (en serie, abriendo el circuito) y resistencia (con el circuito sin alimentar). Los esquemas usan símbolos normalizados y se pueden simular antes de montarlos para comprobar valores sin riesgo.</p>'''),
    ],
    reel='tec1-t7-continua', sim=('circuito', 'Circuito mixto', 'Cambia la tensión y las tres resistencias: el simulador calcula la resistencia equivalente, todas las intensidades, tensiones y potencias.'),
    ejemplos=[
        dict(t='Circuito mixto', enun=r'''<p>En el circuito de la figura (12 V; R₁ = 4 Ω en serie con R₂ = 6 Ω ∥ R₃ = 12 Ω) calcula intensidades, tensiones y potencia total.</p>''',
             sol=r'''<p>R₂₃ = 6 · 12 / 18 = 4 Ω; R = 8 Ω. I = 12 / 8 = <b>1,5 A</b>. V₁ = 1,5 · 4 = <b>6 V</b>; V₂₃ = 12 − 6 = <b>6 V</b>. I₂ = 6 / 6 = <b>1 A</b>; I₃ = 6 / 12 = <b>0,5 A</b> (1 + 0,5 = 1,5 ✓). P = 12 · 1,5 = <b>18 W</b>.</p>'''),
        dict(t='Kirchhoff con dos pilas', enun=r'''<p>Dos baterías, E₁ = 12 V y E₂ = 6 V, alimentan una resistencia común R₃ = 4 Ω; cada una tiene en serie una resistencia R₁ = 2 Ω y R₂ = 2 Ω. Calcula la corriente en R₃.</p>''',
             sol=r'''<p>Nudo: I₃ = I₁ + I₂. Malla 1: 12 = 2 I₁ + 4 I₃. Malla 2: 6 = 2 I₂ + 4 I₃. Sumando las dos mallas: 18 = 2 (I₁ + I₂) + 8 I₃ = 10 I₃ → <b>I₃ = 1,8 A</b>. Entonces I₁ = (12 − 7,2) / 2 = 2,4 A e I₂ = (6 − 7,2) / 2 = <b>−0,6 A</b>: la batería de 6 V se está cargando.</p>'''),
        dict(t='Energía y coste', enun=r'''<p>Un calefactor de 1500 W funciona 3 horas al día durante 30 días. Si el kWh cuesta 0,15 € (precio orientativo), ¿cuánto cuesta? ¿Qué intensidad consume a 230 V?</p>''',
             sol=r'''<p>E = 1,5 kW × 3 h × 30 = <b>135 kWh</b>. Coste ≈ 135 × 0,15 = <b>20,25 €</b>. I = P / V = 1500 / 230 = <b>6,5 A</b>.</p>'''),
    ],
    test=[
        dict(q='Dos resistencias de 10 Ω en paralelo equivalen a…', o=[
            ('5 Ω', True, '10 · 10 / 20.'),
            ('20 Ω', False, 'Eso es en serie.'),
            ('10 Ω', False, 'No.'),
            ('100 Ω', False, 'No.')]),
        dict(q='En un circuito en serie, lo que es igual en todos los elementos es…', o=[
            ('La intensidad', True, 'Hay un solo camino.'),
            ('La tensión', False, 'Eso es en paralelo.'),
            ('La potencia', False, 'Depende de cada R.'),
            ('La resistencia', False, 'No.')]),
        dict(q='Para medir la intensidad con un polímetro hay que conectarlo…', o=[
            ('En serie, abriendo el circuito', True, 'La corriente tiene que pasar por él.'),
            ('En paralelo', False, 'Así se mide la tensión.'),
            ('Con el circuito sin alimentar', False, 'Así se mide la resistencia.'),
            ('A la toma de tierra', False, 'No.')]),
        dict(q='Una bombilla de 60 W encendida 10 horas consume…', o=[
            ('0,6 kWh', True, '60 W · 10 h = 600 Wh.'),
            ('600 kWh', False, 'Son Wh, no kWh.'),
            ('6 kWh', False, 'No.'),
            ('60 kWh', False, 'No.')]),
    ],
    trucos=['Comprueba siempre que las intensidades cuadran en los nudos.', 'Reduce el circuito de dentro afuera: primero los paralelos internos.', 'Si una intensidad sale negativa en Kirchhoff, no está mal: va en sentido contrario.'],
    errores=['Sumar resistencias que están en paralelo.', 'Usar la tensión total en un elemento que solo tiene una parte.', 'Confundir potencia (W) con energía (Wh).'],
    videos=[('pJSzX0bsOBw', 'Leyes de Kirchhoff, método de mallas: ejercicio resuelto', 'Física para todos')],
    mas=r'''<p>Monta circuitos virtuales con la simulación <a href="https://phet.colorado.edu/es/simulations/circuit-construction-kit-dc" rel="noopener" target="_blank">Kit de construcción de circuitos (CC)</a> de PhET, que funciona en el navegador sin registrarse: comprueba el ejemplo de la figura con su amperímetro y su voltímetro.</p>''',
)
