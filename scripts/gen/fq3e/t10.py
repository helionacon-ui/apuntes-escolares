from svgs import *
from ._fig import tabla


def figs():
    rows = [('Carga eléctrica', 'q, en culombios (C); positiva o negativa', AC), ('Intensidad', 'I = q / t, en amperios (A)', C2), ('Voltaje', 'V, en voltios (V): «empuje» de la pila', C3),
            ('Resistencia', 'R, en ohmios (Ω): dificultad al paso', C4), ('Ley de Ohm', 'V = I · R', C5), ('Potencia', 'P = V · I, en vatios (W)', C6), ('Energía', 'E = P · t (kWh en la factura)', MU)]
    f1 = tabla(rows, x2=135, size=12.5, label='Magnitudes eléctricas')
    rows2 = [('Serie', 'una sola trayectoria; R total = R₁ + R₂; misma I', AC), ('Paralelo', 'varias ramas; mismo V; si una se funde, las otras siguen', C2),
             ('Conductores', 'metales: cobre, aluminio', C3), ('Aislantes', 'plástico, vidrio, madera seca', C4), ('Seguridad', 'diferencial, toma de tierra, nunca con las manos mojadas', C5)]
    f2 = tabla(rows2, x2=110, size=12.5, label='Circuitos y seguridad')
    return [('Magnitudes', f1, 'La corriente es un flujo de electrones; el voltaje es lo que los impulsa.'),
            ('Circuitos', f2, 'En las casas, los aparatos se conectan en paralelo.')]


T = dict(
    n=10, id='electricidad', titulo='La electricidad', bloque='La interacción', saberes=['F1', 'C2'],
    objetivo='Explicar la carga eléctrica y la electrización, describir el circuito eléctrico y sus magnitudes, aplicar la ley de Ohm en circuitos en serie y en paralelo, y calcular el consumo eléctrico con criterios de ahorro y seguridad.',
    flash=[
        'Cargas iguales se repelen y opuestas se atraen.',
        'Circuito: generador, conductores, receptores, interruptor.',
        'Ley de Ohm: V = I · R.',
        'Serie: R = R₁ + R₂. Paralelo: 1/R = 1/R₁ + 1/R₂.',
        'Energía consumida: E = P · t; en kWh en la factura.',
    ],
    cero=[
        'La electricidad es el movimiento de cargas eléctricas, normalmente electrones.',
        'Para que circule la corriente, el circuito debe estar cerrado.',
        'Un aparato de más vatios consume más energía en el mismo tiempo.',
    ],
    fondo=[
        ('Cargas y electrización', r'''<p>Al frotar un globo con el pelo, pasan electrones al globo: queda cargado negativamente y atrae trocitos de papel. Los cuerpos se electrizan por <b>frotamiento</b>, <b>contacto</b> o <b>inducción</b>. La fuerza entre cargas crece con su valor y disminuye mucho con la distancia (ley de Coulomb). El rayo es una enorme descarga entre nube y suelo.</p>'''),
        ('Ley de Ohm y circuitos', r'''<p>Una bombilla de 6 Ω conectada a 12 V deja pasar \(I=\frac{12}{6}=2\) A. En <b>serie</b>, las resistencias se suman y la corriente es la misma en todas: si una bombilla se funde, se apagan todas. En <b>paralelo</b>, cada rama recibe el mismo voltaje: dos resistencias de 6 Ω en paralelo equivalen a 3 Ω. Se mide la intensidad con un <b>amperímetro</b> (en serie) y el voltaje con un <b>voltímetro</b> (en paralelo).</p>'''),
        ('Potencia, consumo y seguridad', r'''<p>Un horno de 2000 W encendido 1,5 h consume \(2\ \text{kW}\cdot1,5\ \text{h}=3\) kWh; a 0,15 €/kWh cuestan 0,45 €. Las bombillas LED consumen mucho menos que las incandescentes para la misma luz. Seguridad: no sobrecargar enchufes, no tocar aparatos con las manos mojadas, y respetar el <b>diferencial</b> y la <b>toma de tierra</b>, que protegen de descargas.</p>
<div class="box trap"><b>Cuidado</b> El amperímetro se conecta en serie y el voltímetro en paralelo; al revés pueden estropearse.</div>'''),
    ],
    reel='fq3-t10-electricidad', sim=('circuito', 'Circuito serie y paralelo', 'Elige el tipo de conexión, la pila y las resistencias: verás la intensidad, el voltaje en cada una y la potencia.'),
    ejemplos=[
        dict(t='Ohm', enun='Por una resistencia de 220 Ω conectada a 230 V, ¿qué intensidad circula?',
             sol=r'''<p>\(I=\frac{230}{220}\).</p><p class="sol-ok">≈ 1,05 A.</p>'''),
        dict(t='Serie y paralelo', enun='Dos resistencias de 4 Ω y 12 Ω. Calcula la resistencia equivalente en serie y en paralelo.',
             sol=r'''<p>Serie: \(4+12\). Paralelo: \(\frac1R=\frac14+\frac1{12}=\frac4{12}\).</p><p class="sol-ok">16 Ω y 3 Ω.</p>'''),
        dict(t='Consumo', enun='Un aire acondicionado de 1200 W funciona 6 h al día durante los 30 días de agosto en Murcia. ¿Cuántos kWh consume? ¿Cuánto cuesta a 0,15 €/kWh?',
             sol=r'''<p>\(1,2\cdot6\cdot30=216\) kWh; \(216\cdot0,15\).</p><p class="sol-ok">216 kWh y 32,40 €.</p>'''),
    ],
    test=[
        dict(q='La ley de Ohm es…', o=[
            ('V = I · R', True, 'Voltaje = intensidad × resistencia.'),
            ('P = V · I', False, 'Es la potencia.'),
            ('E = P · t', False, 'Es la energía.'),
            ('F = k · Δl', False, 'Es la ley de Hooke.')]),
        dict(q='En un circuito en serie, si una bombilla se funde…', o=[
            ('se apagan todas', True, 'Solo hay un camino.'),
            ('las demás siguen', False, 'Eso pasa en paralelo.'),
            ('brillan más', False, 'No.'),
            ('nada cambia', False, 'No.')]),
        dict(q='El voltímetro se conecta…', o=[
            ('en paralelo', True, 'Mide la diferencia entre dos puntos.'),
            ('en serie', False, 'Así va el amperímetro.'),
            ('a la toma de tierra', False, 'No.'),
            ('sin circuito', False, 'No.')]),
        dict(q='Un material aislante es…', o=[
            ('el plástico', True, 'Por eso recubre los cables.'),
            ('el cobre', False, 'Es conductor.'),
            ('el aluminio', False, 'Es conductor.'),
            ('el agua salada', False, 'Conduce.')]),
    ],
    trucos=['Triángulo de Ohm: tapa la magnitud que buscas.', 'Serie suma; paralelo reduce.', 'Pasa los W a kW y los minutos a horas para los kWh.'],
    errores=['Conectar el amperímetro en paralelo.', 'Sumar resistencias en paralelo.', 'Confundir potencia (W) con energía (kWh).'],
    videos=[('J3_Q3nFjm7U', 'Circuito en serie: ejercicios resueltos de la ley de Ohm', 'CursoTutorial')],
    mas=r'''<p>Haz un inventario de los aparatos de tu casa con su potencia (viene en la etiqueta) y estima su consumo mensual. ¿Cuál gasta más? Propón tres medidas de ahorro.</p>''',
)
