from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    b += line(40, 200, 240, 200, AC, 3, arrow=True) + txt(140, 222, 'R = 40 Ω', AC, 13, 'middle', True)
    b += line(240, 200, 240, 45, C2, 3, arrow=True) + txt(248, 125, 'X = X_L − X_C = 31 Ω', C2, 13, 'start', True)
    b += line(40, 200, 240, 45, C4, 3, arrow=True) + txt(125, 110, 'Z = 50,6 Ω', C4, 13, 'end', True)
    b += f'<path d="M 90 200 A 50 50 0 0 0 80 175" fill="none" stroke="{FG}" stroke-width="1.5"/>' + txt(100, 188, 'φ = 37,8°', FG, 12, 'start')
    f1 = svg(480, 240, b, 'Triángulo de impedancias')
    rows = [('Potencia activa P', 'P = V·I·cos φ = I²·R (W): la que se convierte en trabajo o calor', AC), ('Potencia reactiva Q', 'Q = V·I·sen φ = I²·X (var): la de bobinas y condensadores', C2),
            ('Potencia aparente S', 'S = V·I = √(P² + Q²) (VA)', C4), ('Factor de potencia', 'cos φ = P/S = R/Z', C3), ('Corrección', 'condensador en paralelo: C = (Q₁ − Q₂)/(V²·ω)', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Potencias')
    return [('Triángulo de impedancias', f1, 'Circuito RLC serie con R = 40 Ω, L = 0,2 H y C = 100 μF a 230 V y 50 Hz: es inductivo porque X_L > X_C.'),
            ('Potencias en alterna', f2, 'Las compañías eléctricas penalizan un factor de potencia bajo: se corrige con condensadores.')]


T = dict(
    n=9, id='alterna', titulo='Circuitos de corriente alterna', bloque='Sistemas eléctricos', saberes=['D1'],
    objetivo='Calcular reactancias, impedancia, intensidad, desfase y potencias activa, reactiva y aparente en circuitos RL, RC y RLC serie, la frecuencia de resonancia y la corrección del factor de potencia.',
    flash=[
        'v(t) = V₀·sen(ωt); valor eficaz V = V₀/√2; ω = 2πf (en España f = 50 Hz, V = 230 V).',
        'X_L = ω·L; X_C = 1/(ω·C). Serie: Z = √(R² + (X_L − X_C)²); I = V/Z.',
        'Desfase: tg φ = (X_L − X_C)/R; inductivo (φ > 0, I retrasada) o capacitivo (φ < 0).',
        'P = V·I·cos φ (W); Q = V·I·sen φ (var); S = V·I (VA); S² = P² + Q².',
        'Resonancia: X_L = X_C → f₀ = 1/(2π√(LC)); Z = R mínima, I máxima.',
    ],
    cero=[
        'La corriente de los enchufes cambia de sentido 100 veces por segundo (50 ciclos).',
        'Bobinas y condensadores se oponen a la alterna de forma distinta según la frecuencia.',
        'Esa oposición total se llama impedancia y se calcula como un triángulo rectángulo.',
    ],
    fondo=[
        ('Magnitudes de la alterna', r'''<p>La tensión alterna senoidal es v(t) = V₀·sen(ωt + φ), con <b>valor máximo</b> V₀, <b>frecuencia</b> f (Hz), <b>periodo</b> T = 1/f y <b>pulsación</b> ω = 2πf. Los aparatos de medida dan el <b>valor eficaz</b> V = V₀/√2 (230 V en la red española, con V₀ ≈ 325 V). Las magnitudes se representan como <b>fasores</b> (vectores que giran) o como números complejos: Z = R + jX.</p>'''),
        ('Receptores R, L y C', r'''<p><b>Resistencia</b>: la intensidad está en fase con la tensión; consume potencia activa. <b>Bobina</b>: reactancia inductiva X_L = ωL (Ω); la intensidad se retrasa 90°; crece con la frecuencia. <b>Condensador</b>: reactancia capacitiva X_C = 1/(ωC); la intensidad se adelanta 90°; disminuye con la frecuencia. Ni la bobina ni el condensador ideales consumen energía: la almacenan y la devuelven (potencia reactiva).</p>'''),
        ('Circuito RLC serie', r'''<p>Impedancia Z = √(R² + (X_L − X_C)²), intensidad I = V/Z y desfase φ = arctg[(X_L − X_C)/R]. Si X_L > X_C el circuito es <b>inductivo</b> (la intensidad va retrasada); si X_C > X_L, <b>capacitivo</b>. Las tensiones en cada elemento son V_R = I·R, V_L = I·X_L y V_C = I·X_C, y se suman como vectores, no aritméticamente. <b>Resonancia</b>: cuando X_L = X_C, la impedancia es mínima (Z = R), la intensidad es máxima y el circuito se comporta como resistivo: f₀ = 1/(2π√(LC)). Es la base de la sintonía de radios.</p>'''),
        ('Potencias y factor de potencia', r'''<p><b>Activa</b> P = V·I·cos φ = I²R, en vatios: la útil. <b>Reactiva</b> Q = V·I·sen φ = I²X, en voltamperios reactivos. <b>Aparente</b> S = V·I, en voltamperios: la que debe soportar la instalación. Forman el <b>triángulo de potencias</b> (S² = P² + Q²). El <b>factor de potencia</b> cos φ = P/S. Motores y fluorescentes son inductivos y bajan el cos φ; para corregirlo se conectan <b>condensadores en paralelo</b> que aportan reactiva capacitiva: C = (Q₁ − Q₂)/(V²·ω), siendo Q₂ = P·tg φ₂ la reactiva deseada.</p>
<div class="box trap"><b>Cuidado</b> Las tensiones de un RLC no se suman: V_L puede ser mayor que la tensión de la red. Suma siempre en el triángulo.</div>'''),
    ],
    reel='t-t9-alterna', sim=('rlc', 'Circuito RLC serie', 'Ajusta R, L, C y la frecuencia: observa el triángulo de impedancias, la intensidad, el desfase y las potencias.'),
    ejemplos=[
        dict(t='RLC serie', enun=r'''<p>Un circuito serie con R = 40 Ω, L = 0,2 H y C = 100 μF se conecta a 230 V y 50 Hz. Calcula Z, I, cos φ y las potencias.</p>''',
             sol=r'''<p>ω = 314,2 rad/s. X_L = 314,2·0,2 = 62,83 Ω; X_C = 1/(314,2·10⁻⁴) = 31,83 Ω; X = 31,0 Ω. Z = √(40² + 31²) = <b>50,6 Ω</b>. I = 230/50,6 = <b>4,54 A</b>. cos φ = 40/50,6 = <b>0,79</b> (inductivo, φ = 37,8°). P = I²R = <b>826 W</b>; Q = I²X = <b>640 var</b>; S = V·I = <b>1045 VA</b>.</p>'''),
        dict(t='Corrección', enun=r'''<p>¿Qué condensador en paralelo haría que el factor de potencia del circuito anterior fuese 1?</p>''',
             sol=r'''<p>Hay que compensar toda la reactiva Q = 640 var: C = Q/(V²·ω) = 640/(230²·314,2) = 3,85·10⁻⁵ F = <b>38,5 μF</b>.</p>'''),
        dict(t='Resonancia', enun=r'''<p>Calcula la frecuencia de resonancia del circuito anterior y la intensidad a esa frecuencia.</p>''',
             sol=r'''<p>f₀ = 1/(2π√(0,2·10⁻⁴)) = <b>35,6 Hz</b>. En resonancia Z = R = 40 Ω e I = 230/40 = <b>5,75 A</b> (máxima).</p>'''),
    ],
    test=[
        dict(q='Al aumentar la frecuencia, la reactancia de una bobina…', o=[
            ('Aumenta', True, 'X_L = ωL.'),
            ('Disminuye', False, 'Eso le pasa al condensador.'),
            ('No cambia', False, 'Depende de ω.'),
            ('Se anula', False, 'No.')]),
        dict(q='El factor de potencia es…', o=[
            ('cos φ = P/S', True, 'También R/Z en serie.'),
            ('Q/P', False, 'Es tg φ.'),
            ('S/P', False, 'Inverso.'),
            ('V·I', False, 'Es S.')]),
        dict(q='En resonancia de un RLC serie…', o=[
            ('X_L = X_C y Z = R', True, 'Intensidad máxima.'),
            ('Z es máxima', False, 'Es mínima.'),
            ('La intensidad es nula', False, 'Es máxima.'),
            ('cos φ = 0', False, 'cos φ = 1.')]),
        dict(q='La potencia reactiva se mide en…', o=[
            ('var', True, 'Voltamperio reactivo.'),
            ('W', False, 'Activa.'),
            ('VA', False, 'Aparente.'),
            ('J', False, 'Energía.')]),
    ],
    trucos=['Calcula primero ω = 2πf y guárdalo.', 'Dibuja el triángulo de impedancias: Z, R y X de un vistazo.', 'Comprueba S² = P² + Q².'],
    errores=['Olvidar pasar los μF a F.', 'Sumar aritméticamente V_R, V_L y V_C.', 'Usar valores máximos en vez de eficaces en las potencias.'],
    videos=[('T4urOQ73yZ4', 'Triángulos de impedancia y de potencia en corriente alterna monofásica', 'Ireneo Herguido Anguita')],
    mas=r'''<p>El simulador <a href="https://phet.colorado.edu/es/simulations/circuit-construction-kit-ac" rel="noopener" target="_blank">Kit de construcción de circuitos: CA (PhET)</a> permite montar circuitos con bobinas y condensadores.</p>''',
)
