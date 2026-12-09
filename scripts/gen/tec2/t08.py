from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    b += f'<rect x="60" y="40" width="260" height="70" fill="none" stroke="{FG}" stroke-width="2.5"/>'
    b += f'<rect x="150" y="42" width="16" height="66" fill="{AC}" opacity=".6"/>'
    b += f'<rect x="166" y="70" width="210" height="12" fill="{AC}" opacity=".45" stroke="{AC}"/>'
    b += txt(105, 80, 'cámara 1', MU, 12) + txt(240, 64, 'cámara 2', MU, 12)
    b += line(90, 140, 90, 112, C4, 3, arrow=True) + txt(90, 156, 'aire: avance', C4, 12, 'middle', True)
    b += line(290, 140, 290, 112, C2, 3, arrow=True) + txt(290, 156, 'aire: retroceso', C2, 12, 'middle', True)
    b += line(380, 76, 430, 76, C6, 3, arrow=True) + txt(405, 66, 'F', C6, 14, 'middle', True)
    b += txt(160, 30, 'émbolo D', AC, 12, 'middle', True) + txt(300, 100, 'vástago d', AC, 12, 'middle', True)
    f1 = svg(460, 168, b, 'Cilindro de doble efecto')
    rows = [('Compresor y FRL', 'produce y prepara el aire (filtro, regulador, lubricador)', AC), ('Válvula 3/2', '3 vías, 2 posiciones: gobierna cilindros de simple efecto', C2),
            ('Válvula 5/2', '5 vías, 2 posiciones: gobierna cilindros de doble efecto', C3), ('Selectora (O)', 'salida si llega aire por una u otra entrada', C4),
            ('Simultánea (Y)', 'salida solo si llega aire por las dos entradas', C5), ('Reg. de caudal', 'controla la velocidad del vástago', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Componentes neumáticos')
    return [('Cilindro de doble efecto', f1, 'En el retroceso el aire empuja sobre la corona (área del émbolo menos la del vástago): la fuerza es menor.'),
            ('Componentes', f2, 'Las válvulas se nombran por vías/posiciones: 5/2 = cinco orificios y dos posiciones.')]


T = dict(
    n=8, id='neumatica', titulo='Neumática e hidráulica', bloque='Sistemas mecánicos', saberes=['C3'],
    objetivo='Identificar los componentes neumáticos e hidráulicos y sus símbolos, interpretar circuitos sencillos con funciones lógicas, y calcular fuerzas de cilindros, consumos de aire, velocidades, caudales y presiones.',
    flash=[
        'p = F/A; 1 bar = 10⁵ Pa ≈ 1 kp/cm²; 1 MPa = 10 bar.',
        'Avance: F = p·π·D²/4; retroceso: F = p·π·(D² − d²)/4 (multiplicado por el rendimiento si se da).',
        'Consumo de aire (a presión atmosférica): V = (A_av + A_ret)·L·(p + p_atm)/p_atm por ciclo.',
        'Hidráulica: principio de Pascal F₁/A₁ = F₂/A₂; caudal Q = v·A; potencia P = p·Q.',
        'Lógica neumática: selectora = O; simultaneidad = Y.',
    ],
    cero=[
        'La neumática usa aire comprimido para mover cilindros; la hidráulica, aceite.',
        'La fuerza depende de la presión y de la superficie del émbolo.',
        'Las válvulas son como interruptores: dejan pasar o cortan el aire.',
    ],
    fondo=[
        ('Producción y preparación del aire', r'''<p>Un <b>compresor</b> aspira aire atmosférico y lo comprime en un <b>depósito</b> (6-10 bar en la industria). Antes de usarlo, la <b>unidad de mantenimiento FRL</b> lo filtra, regula la presión y, si hace falta, lo lubrica. La presión que dan los manómetros es <b>relativa</b> (sobre la atmosférica); la <b>absoluta</b> = relativa + 1,013 bar. El aire es compresible: sistemas rápidos y limpios pero poco precisos y de fuerzas moderadas. La <b>hidráulica</b> usa aceite incompresible, con presiones de 100-300 bar: grúas, prensas, excavadoras, frenos.</p>'''),
        ('Cilindros y válvulas', r'''<p>Cilindro de <b>simple efecto</b>: el aire empuja en un sentido y un muelle lo devuelve. De <b>doble efecto</b>: el aire empuja en los dos sentidos; en el retroceso actúa sobre la corona circular. Las <b>válvulas distribuidoras</b> se designan por vías y posiciones (2/2, 3/2, 4/2, 5/2) y por el accionamiento (pulsador, palanca, rodillo, pilotaje neumático, solenoide) y el retorno (muelle). Otras válvulas: <b>antirretorno</b>, <b>selectora</b> (función O), <b>simultaneidad</b> (función Y), <b>reguladora de caudal unidireccional</b> (velocidad), <b>temporizador</b>. Los <b>finales de carrera</b> (válvulas de rodillo) detectan la posición del vástago para automatizar ciclos.</p>'''),
        ('Cálculos', r'''<p><b>Fuerza</b> teórica de avance F = p·A = p·π·D²/4 y de retroceso F = p·π·(D² − d²)/4; la real se obtiene multiplicando por el rendimiento o restando el rozamiento. <b>Consumo de aire</b> por ciclo (doble efecto) a presión de trabajo: V = (A<sub>av</sub> + A<sub>ret</sub>)·L; para expresarlo como aire aspirado a presión atmosférica se multiplica por la relación de compresión (p<sub>rel</sub> + p<sub>atm</sub>)/p<sub>atm</sub>; si hay n ciclos por minuto, el caudal es n veces ese volumen. <b>Hidráulica</b>: Pascal (F₁/A₁ = F₂/A₂), velocidad del vástago v = Q/A y potencia P = p·Q.</p>'''),
        ('Circuitos', r'''<p>El mando de un cilindro de doble efecto con una válvula 5/2 accionada por dos pulsadores es el circuito básico. Para que una prensa solo baje si el operario pulsa con las dos manos (seguridad) se usa una válvula de <b>simultaneidad</b>; para poder mandarla desde dos puntos, una <b>selectora</b>. Los ciclos automáticos usan finales de carrera y se describen con diagramas espacio-fase. Hoy se combinan con electroválvulas y autómatas programables (<b>electroneumática</b>).</p>
<div class="box trap"><b>Cuidado</b> Usa la presión relativa para la fuerza y la absoluta para pasar el consumo a aire libre. Y en el retroceso resta el área del vástago.</div>'''),
    ],
    reel='t-t8-neumatica', sim=('cilindro', 'Cilindro neumático', 'Ajusta diámetros, presión, carrera y ciclos por minuto: calcula fuerzas de avance y retroceso y consumo de aire.'),
    ejemplos=[
        dict(t='Fuerzas', enun=r'''<p>Un cilindro de doble efecto tiene émbolo de 50 mm y vástago de 20 mm, y trabaja a 6 bar. Calcula las fuerzas teóricas de avance y retroceso.</p>''',
             sol=r'''<p>p = 6 bar = 0,6 MPa (N/mm²). A<sub>av</sub> = π·50²/4 = 1963,5 mm² → F = 0,6·1963,5 = <b>1178 N</b>. A<sub>ret</sub> = π·(50² − 20²)/4 = 1649,3 mm² → F = <b>990 N</b>.</p>'''),
        dict(t='Consumo de aire', enun=r'''<p>Si la carrera es 200 mm y hace 10 ciclos por minuto, calcula el consumo de aire en litros por minuto a presión atmosférica (p<sub>atm</sub> = 1,013 bar).</p>''',
             sol=r'''<p>V por ciclo = (1963,5 + 1649,3)·200 = 722 560 mm³ = 0,7226 L (a 6 bar). Relación (6 + 1,013)/1,013 = 6,92 → 5,00 L de aire libre por ciclo. Caudal = 10·5,00 = <b>50 L/min</b>.</p>'''),
        dict(t='Hidráulica', enun=r'''<p>En una prensa hidráulica el émbolo pequeño tiene 5 cm² y el grande 200 cm². ¿Qué fuerza se obtiene con 100 N? Si una bomba da 10 L/min a un cilindro de 50 mm, ¿a qué velocidad sale el vástago?</p>''',
             sol=r'''<p>F₂ = F₁·A₂/A₁ = 100·200/5 = <b>4000 N</b>. A = π·5²/4 = 19,63 cm²; v = Q/A = 10 000 cm³/min / 19,63 cm² = 509 cm/min ≈ <b>8,5 cm/s</b>.</p>'''),
    ],
    test=[
        dict(q='Una válvula 5/2 tiene…', o=[
            ('5 vías y 2 posiciones', True, 'Para cilindros de doble efecto.'),
            ('5 posiciones y 2 vías', False, 'Al revés.'),
            ('5 bar y 2 L', False, 'No.'),
            ('5 cilindros', False, 'No.')]),
        dict(q='La función lógica Y en neumática se consigue con…', o=[
            ('La válvula de simultaneidad', True, 'Salida si las dos entradas tienen aire.'),
            ('La válvula selectora', False, 'Función O.'),
            ('La antirretorno', False, 'No.'),
            ('El regulador de caudal', False, 'Velocidad.')]),
        dict(q='La fuerza de retroceso es menor que la de avance porque…', o=[
            ('El vástago reduce el área sobre la que actúa el aire', True, 'Corona circular.'),
            ('La presión es menor', False, 'Es la misma.'),
            ('El muelle frena', False, 'En doble efecto no hay muelle.'),
            ('El aire se enfría', False, 'No.')]),
        dict(q='1 bar equivale a…', o=[
            ('10⁵ Pa', True, '0,1 MPa.'),
            ('1 Pa', False, 'No.'),
            ('1 MPa', False, '10 bar.'),
            ('1000 Pa', False, 'No.')]),
    ],
    trucos=['Trabaja con p en MPa y áreas en mm²: la fuerza sale en N.', 'Retroceso: (D² − d²), no (D − d)².', 'Consumo: suma avance y retroceso.'],
    errores=['Usar (D − d)² en la corona.', 'Olvidar pasar a aire libre con la presión absoluta.', 'Confundir selectora y simultaneidad.'],
    videos=[('H_teYN8R3c8', 'Control de un cilindro de doble efecto con válvula 5/2 y retorno por muelle', 'Docencia')],
    mas=r'''<p>Repasa la simbología de válvulas y cilindros en el artículo <a href="https://es.wikipedia.org/wiki/Neum%C3%A1tica" rel="noopener" target="_blank">Neumática</a> de Wikipedia y prueba los cálculos con el simulador de esta página.</p>''',
)
