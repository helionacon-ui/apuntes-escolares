import math
from svgs import *
from ._fig import tabla


def biela():
    r, L, th = 50, 140, math.radians(50)
    ox, oy = 80, 90
    ax, ay = ox + r * math.cos(th), oy - r * math.sin(th)
    x = r * math.cos(th) + math.sqrt(L * L - (r * math.sin(th)) ** 2)
    bx = ox + x
    b = arrow_defs()
    b += f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="none" stroke="{MU}" stroke-dasharray="4 3"/>'
    b += line(ox, oy, ax, ay, C4, 5) + line(ax, ay, bx, oy, AC, 4)
    b += f'<rect x="{ox + L - r - 24}" y="{oy - 18}" width="{2 * r + 48}" height="36" fill="none" stroke="{MU}" stroke-width="1"/>'
    b += f'<rect x="{bx - 18}" y="{oy - 14}" width="36" height="28" rx="3" fill="{C6}" fill-opacity=".3" stroke="{C6}" stroke-width="1.6"/>'
    b += f'<circle cx="{ox}" cy="{oy}" r="5" fill="{FG}"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="{FG}"/><circle cx="{bx:.1f}" cy="{oy}" r="4" fill="{FG}"/>'
    b += txt(ox - 8, oy + 70, 'manivela r', C4, 12, 'start', True) + txt((ax + bx) / 2, ay - 6, 'biela L', AC, 12, 'middle', True)
    b += txt(bx, oy + 34, 'émbolo', C6, 12, 'middle', True)
    b += line(ox + L - r, oy + 48, ox + L + r, oy + 48, FG, 1.2, arrow=True) + line(ox + L + r, oy + 48, ox + L - r, oy + 48, FG, 1.2, arrow=True) + txt(ox + L, oy + 64, 'carrera = 2r', FG, 11.5)
    return svg(int(ox + L + r + 60), oy + 80, b, 'Mecanismo biela-manivela')


def figs():
    rows = [('Piñón-cremallera', 'giro ↔ lineal (dirección del coche)', AC), ('Tornillo-tuerca', 'giro → lineal lento y con fuerza (gato)', C3),
            ('Biela-manivela', 'giro ↔ alternativo (motor, compresor)', C4), ('Leva y excéntrica', 'giro → alternativo con perfil a medida', C5),
            ('Trinquete', 'deja girar en un solo sentido', C2), ('Rodamientos', 'soportan ejes con poco rozamiento', C6),
            ('Acoplamientos', 'unen ejes; embragues y frenos', MU)]
    return [('Biela-manivela', biela(), 'La manivela gira y el émbolo va y viene. En un motor el movimiento es al revés: el émbolo empuja y la manivela (cigüeñal) gira.'),
            ('Transformación, soporte y unión', tabla(rows, x2=158, size=12, label='Mecanismos de transformación y soporte'), 'Los rodamientos, acoplamientos, embragues y frenos no transforman el movimiento: lo guían, lo conectan o lo detienen.')]


T = dict(
    n=6, id='transformacion', titulo='Transformación del movimiento, soportes y uniones', bloque='Sistemas mecánicos', saberes=['C1'],
    objetivo='Reconocer los mecanismos que convierten giro en desplazamiento lineal o alternativo y al revés, calcular avances y carreras, y conocer los elementos que sostienen, unen, embragan y frenan los ejes de una máquina.',
    flash=[
        'Piñón-cremallera: avance = z · paso por vuelta (o π · d por vuelta).',
        'Tornillo-tuerca: avance por vuelta = paso (× número de entradas).',
        'Biela-manivela: carrera = 2 · r (diámetro de la manivela).',
        'Leva: el perfil decide cómo sube y baja el seguidor.',
        'Rodamientos (bolas, rodillos) reducen el rozamiento; embrague conecta o separa ejes; freno disipa energía.',
    ],
    cero=[
        'Muchas máquinas tienen un motor que gira, pero necesitan algo que suba, baje o empuje.',
        'Los mecanismos de transformación convierten un movimiento en otro.',
        'Además, todo eje que gira necesita apoyarse y unirse a otros: para eso están los soportes y acoplamientos.',
    ],
    fondo=[
        ('De giro a lineal', r'''<p>El <b>piñón-cremallera</b> convierte el giro en desplazamiento recto (y al revés): por cada vuelta, la cremallera avanza tantos dientes como tenga el piñón; en distancia, π · d (d = diámetro primitivo). Se usa en la dirección de los coches y en puertas correderas. El <b>tornillo-tuerca</b> (husillo) avanza un <b>paso</b> por vuelta: muy lento, pero con mucha fuerza y sin retroceder solo (gato del coche, tornillo de banco, ejes de las impresoras 3D y las fresadoras CNC). Si el tornillo tiene varias entradas, el avance es paso × entradas.</p>'''),
        ('De giro a alternativo', r'''<p>En la <b>biela-manivela</b> la manivela gira y la biela empuja un émbolo que va y viene entre dos puntos muertos; la <b>carrera</b> es 2r. Funciona en los dos sentidos: en un motor de combustión el pistón empuja y el <b>cigüeñal</b> gira. La posición del émbolo es x = r · cos θ + √(L² − r² · sen² θ), así que su velocidad no es constante. La <b>leva</b> es una pieza de perfil especial que, al girar, empuja un seguidor; con el perfil se diseña el movimiento (en los motores abre y cierra las válvulas). La <b>excéntrica</b> es una rueda con el eje desplazado. El <b>trinquete</b> deja girar en un sentido y bloquea el otro.</p>'''),
        ('Soportes y uniones', r'''<p>Los ejes que giran se apoyan en <b>cojinetes</b>: casquillos de fricción o <b>rodamientos</b> de bolas o de rodillos, que sustituyen el rozamiento por deslizamiento por rodadura. Para unir ejes se usan <b>acoplamientos</b> rígidos o elásticos (admiten pequeñas desalineaciones) y juntas cardán (ejes en ángulo). Las piezas se fijan al eje con <b>chavetas</b>, estrías o pasadores. El <b>embrague</b> conecta y desconecta un eje motor de otro conducido sin parar el motor (de fricción en los coches). El <b>freno</b> convierte energía cinética en calor; en los vehículos eléctricos, el freno regenerativo la devuelve a la batería.</p>'''),
        ('Diseñar un sistema mecánico', r'''<p>Se parte del movimiento que se necesita (velocidad, recorrido, fuerza), se elige la cadena de mecanismos y se calcula cada eslabón: una reducción con engranajes para bajar las rpm del motor y un husillo o una cremallera para pasar a lineal. Después se comprueba con un simulador o un prototipo y se añaden soportes, protecciones y lubricación. Ejemplo cercano: las grúas del puerto de Cartagena combinan motores eléctricos, reductores, tambores con cable y frenos.</p>
<div class="box trap"><b>Cuidado</b> El paso de un tornillo es la distancia entre dos filetes; el avance por vuelta coincide con él solo si el tornillo tiene una entrada.</div>'''),
    ],
    reel='tec1-t6-transformacion', sim=('biela', 'Biela-manivela', 'Gira la manivela y cambia su radio y la longitud de la biela: observa la posición del émbolo, la carrera y la curva de desplazamiento.'),
    ejemplos=[
        dict(t='Piñón-cremallera', enun=r'''<p>Un piñón de 20 dientes y paso 6,28 mm mueve una cremallera. ¿Cuánto avanza en 3 vueltas? Si gira a 30 rpm, ¿a qué velocidad avanza?</p>''',
             sol=r'''<p>Avance por vuelta = 20 × 6,28 = 125,6 mm. En 3 vueltas: <b>376,8 mm</b>. Velocidad = 125,6 mm × 30 / 60 s = <b>62,8 mm/s</b>.</p>'''),
        dict(t='Husillo de una impresora 3D', enun=r'''<p>El eje Z de una impresora usa un husillo de paso 2 mm y 4 entradas, movido por un motor paso a paso de 200 pasos por vuelta. ¿Cuánto sube la cama en cada paso?</p>''',
             sol=r'''<p>Avance por vuelta = 2 × 4 = 8 mm. Por paso: 8 / 200 = <b>0,04 mm</b>. Por eso las alturas de capa «buenas» son múltiplos de 0,04 mm.</p>'''),
        dict(t='Carrera de un compresor', enun=r'''<p>Un compresor tiene una manivela de 30 mm y un cilindro de 50 mm de diámetro. ¿Cuál es la carrera y qué volumen barre en cada vuelta?</p>''',
             sol=r'''<p>Carrera = 2 × 30 = <b>60 mm</b>. Volumen = π · 50² / 4 × 60 = 117 810 mm³ ≈ <b>118 cm³</b> por vuelta.</p>'''),
    ],
    test=[
        dict(q='¿Qué mecanismo usa la dirección de un coche?', o=[
            ('Piñón-cremallera', True, 'El volante gira y las ruedas se orientan por un desplazamiento lateral.'),
            ('Biela-manivela', False, 'Es del motor.'),
            ('Trinquete', False, 'No.'),
            ('Leva', False, 'No.')]),
        dict(q='En una biela-manivela con manivela de 40 mm, la carrera es…', o=[
            ('80 mm', True, '2r.'),
            ('40 mm', False, 'Ese es el radio.'),
            ('Igual a la biela', False, 'No depende de la biela.'),
            ('126 mm', False, 'Eso sería 2πr.')]),
        dict(q='¿Para qué sirve un rodamiento?', o=[
            ('Para sostener un eje con poco rozamiento', True, 'Rodadura en vez de deslizamiento.'),
            ('Para cambiar de giro a lineal', False, 'No transforma movimiento.'),
            ('Para frenar', False, 'No.'),
            ('Para aumentar el par', False, 'No.')]),
        dict(q='Un tornillo de una entrada y paso 1,5 mm da 10 vueltas. La tuerca avanza…', o=[
            ('15 mm', True, '10 × 1,5.'),
            ('1,5 mm', False, 'Eso es una vuelta.'),
            ('150 mm', False, 'No.'),
            ('47 mm', False, 'No es π · d.')]),
    ],
    trucos=['Avance lineal por vuelta: cremallera z · p; husillo p · entradas.', 'Para pasar de mm/vuelta a mm/s, multiplica por rpm/60.', 'Dibuja la biela-manivela en los dos puntos muertos para ver la carrera.'],
    errores=['Pensar que el émbolo de una biela-manivela se mueve a velocidad constante.', 'Olvidar las entradas del husillo.', 'Confundir embrague (conecta ejes) con freno (para el eje).'],
    videos=[('kIuuEjwC6pA', 'Mecanismos de transformación de movimiento', 'Elena Zubi')],
    mas=r'''<p>Busca un juguete o un electrodoméstico viejo que ya no funcione y, con permiso y con cuidado, desmóntalo: lo normal es encontrar engranajes, algún piñón-cremallera o una leva. Dibuja la cadena desde el motor hasta lo que se mueve.</p>''',
)
