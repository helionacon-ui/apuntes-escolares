from svgs import *
from ._fig import pt, poly, tabla


def _inter(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a = x1 * y2 - y1 * x2
    b = x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)


def figs():
    yh, yt, P, D = 60, 225, (230, 60), (400, 60)
    A, B = (110, yt), (210, yt)
    b = line(10, yh, 430, yh, C6, 1.6) + txt(14, yh - 6, 'LH', C6, 12, 'start', True)
    b += line(10, yt, 430, yt, FG, 1.6) + txt(14, yt + 16, 'LT', FG, 12, 'start', True)
    b += line(*A, *P, MU, 1, '4 3') + line(*B, *P, MU, 1, '4 3') + line(*A, *D, C4, 1, '4 3')
    B2 = _inter(A, D, B, P)
    A2 = (A[0] + (B2[1] - yt) * 0 + (P[0] - A[0]) * (B2[1] - yt) / (P[1] - yt), B2[1])
    b += poly([A, B, B2, A2], AC, 2.2, AC, .15)
    # cubo: altura 100 en el plano del cuadro, se fuga hacia P
    h = 100
    A3, B3 = (A[0], yt - h), (B[0], yt - h)
    k = (B2[1] - yt) / (P[1] - yt)
    A4 = (A3[0] + (P[0] - A3[0]) * k, A3[1] + (P[1] - A3[1]) * k)
    B4 = (B3[0] + (P[0] - B3[0]) * k, B3[1] + (P[1] - B3[1]) * k)
    b += poly([A, B, B3, A3], C4, 2, C4, .08) + poly([A3, B3, B4, A4], C4, 2, C4, .12) + poly([B, B2, B4, B3], C4, 2, C4, .05)
    b += line(*A3, *P, MU, .8, '2 4') + line(*B3, *P, MU, .8, '2 4')
    b += pt(*P, 'P (punto principal)', C6, -6, -10, anchor='end') + pt(*D, 'D (punto de distancia)', C4, -4, -10, anchor='end')
    b += txt(220, 252, 'Las profundidades se miden con la diagonal hacia D', MU, 11, 'middle')
    f1 = svg(440, 262, b, 'Perspectiva cónica frontal de un cubo con punto principal y punto de distancia')
    rows = [('Punto de vista V', 'ojo del observador', AC), ('Plano del cuadro', 'donde se dibuja; LT en el suelo', C4),
            ('Línea de horizonte', 'a la altura de los ojos', C6), ('Punto principal P', 'fuga de las perpendiculares al cuadro', C3),
            ('Puntos de distancia', 'fuga de las rectas a 45°; distancia VP', C5), ('Puntos de fuga', 'uno para cada dirección horizontal', MU)]
    f2 = tabla(rows, x2=150, size=11.5, label='Elementos de la perspectiva cónica')
    return [('Perspectiva frontal', f1, 'Las aristas perpendiculares al cuadro fugan a P; las diagonales a 45° fugan al punto de distancia D y dan la profundidad real.'),
            ('Elementos', f2, 'Rectas paralelas que no son paralelas al cuadro concurren en un mismo punto de fuga sobre el horizonte (si son horizontales).')]


T = dict(
    n=11, id='conica', titulo='Perspectiva cónica', bloque='Sistemas de representación', saberes=['B6'],
    objetivo='Conocer los elementos de la perspectiva cónica y dibujar figuras planas y sólidos sencillos en perspectiva frontal y oblicua por el método de los puntos de fuga y de las visuales.',
    flash=[
        'Elementos: punto de vista V, plano del cuadro, plano geometral, LT, LH a la altura del ojo, punto principal P.',
        'Rectas paralelas no paralelas al cuadro fugan al mismo punto; si son horizontales, el punto está en la LH.',
        'Perspectiva frontal (un punto de fuga): caras paralelas al cuadro sin deformar; profundidades con el punto de distancia.',
        'Perspectiva oblicua (dos puntos de fuga): ninguna cara horizontal es paralela al cuadro.',
        'Alturas: se miden en verdadera magnitud solo en el plano del cuadro (en la LT) y se fugan desde allí.',
    ],
    cero=[
        'La perspectiva cónica es la que ve una cámara o el ojo: lo lejano parece más pequeño y las vías del tren se juntan en el horizonte.',
        'Los pintores del Renacimiento descubrieron sus reglas geométricas para pintar espacios creíbles.',
        'Con un horizonte, uno o dos puntos de fuga y unas reglas de medida se dibuja cualquier objeto como lo vería un observador.',
    ],
    fondo=[
        ('Elementos', r'''<p>El observador mira desde el <b>punto de vista V</b> a través de un plano vertical, el <b>cuadro</b>, sobre el que se proyecta cónicamente (desde V) el objeto. El suelo es el <b>plano geometral</b>; su intersección con el cuadro es la <b>línea de tierra</b> LT. La <b>línea de horizonte</b> LH está a la altura del ojo. El <b>punto principal</b> P es el pie de la perpendicular desde V al cuadro. La distancia VP es la <b>distancia principal</b>; llevándola sobre la LH a ambos lados de P se obtienen los <b>puntos de distancia</b> D y D′, que son los puntos de fuga de las rectas horizontales a 45° con el cuadro. Para que la imagen no se deforme, el objeto debe quedar dentro del <b>cono de visión</b> (unos 60°).</p>'''),
        ('Métodos', r'''<p>La regla básica: la perspectiva de una recta pasa por su <b>traza</b> en el cuadro y por su <b>punto de fuga</b> (intersección con el cuadro de la paralela por V). <b>Método de los puntos de fuga</b>: se hallan los puntos de fuga de las direcciones principales del objeto (en la frontal, P; en la oblicua, F₁ y F₂ sobre la LH, separados por un ángulo de 90° visto desde V) y se trazan las rectas desde sus trazas. <b>Método de las visuales</b> (o del arquitecto): se dibuja la planta, el punto de vista en planta y el cuadro; las visuales desde V a cada punto cortan al cuadro y dan la posición horizontal en la perspectiva; las alturas se obtienen con los puntos de fuga. <b>Medidas</b>: las alturas solo están en verdadera magnitud en el plano del cuadro; se levantan sobre la LT y se fugan. Las profundidades se miden con los puntos de distancia o con <b>puntos métricos</b>.</p>'''),
        ('Circunferencias y elección de la posición', r'''<p>Una circunferencia se dibuja inscrita en un cuadrado en perspectiva, con ocho puntos (cuatro de tangencia y cuatro en las diagonales): resulta una elipse, aunque su centro no coincide con el centro de la perspectiva del cuadrado. Para elegir la posición: horizonte bajo (vista de hormiga) para objetos grandes; alto (vista de pájaro) para ver las cubiertas. Un punto de vista demasiado cercano deforma la imagen.</p>
<div class="box trap"><b>Cuidado</b> Una altura medida fuera del cuadro se ve reducida: llévala siempre primero a la LT.</div>'''),
    ],
    reel='d-t11-conica', sim=('fuga', 'Mesa de perspectiva', 'Mueve la línea de horizonte y la distancia del observador: el simulador dibuja un cubo en perspectiva frontal y muestra cómo cambian la profundidad aparente y la deformación.'),
    ejemplos=[
        dict(t='Construye', enun=r'''<p>Dibuja en perspectiva frontal un cuadrado horizontal de lado 40 mm apoyado en la LT.</p>''',
             sol=r'''<p>1) Lado delantero AB de 40 mm sobre la LT. 2) Une A y B con P: aristas de profundidad. 3) Une A con D (punto de distancia): es la diagonal a 45°. 4) Su corte con BP es el vértice trasero B′; por él traza la paralela a la LT hasta AP: A′. El cuadrado ABB′A′ tiene la profundidad correcta.</p>'''),
        dict(t='Razona', enun=r'''<p>¿Por qué las rectas verticales siguen siendo verticales en perspectiva cónica con cuadro vertical?</p>''',
             sol=r'''<p>Porque son <b>paralelas al cuadro</b>: su punto de fuga está en el infinito y sus perspectivas son paralelas entre sí. Si el cuadro se inclinara (perspectiva de tres puntos), las verticales fugarían.</p>'''),
        dict(t='Razona', enun=r'''<p>Si el observador se aleja del cuadro, ¿qué pasa con D?</p>''',
             sol=r'''<p>La distancia PD es igual a la distancia principal VP: al alejarse, D se aleja de P y la profundidad aparente del cuadrado <b>disminuye</b> (se ve más «aplastado»), con menos deformación.</p>'''),
    ],
    test=[
        dict(q='Las rectas perpendiculares al cuadro fugan en…', o=[('El punto principal', True, 'P.'), ('El punto de distancia', False, 'Esas son las de 45°.'), ('El infinito', False, 'Eso es para las paralelas al cuadro.'), ('V', False, 'No.')]),
        dict(q='La LH está a la altura…', o=[('De los ojos del observador', True, 'Por definición.'), ('Del suelo', False, 'Es la LT.'), ('Del objeto', False, 'No.'), ('Del cuadro', False, 'No.')]),
        dict(q='Las alturas reales se miden…', o=[('En el plano del cuadro', True, 'Y luego se fugan.'), ('En cualquier punto', False, 'No.'), ('En la LH', False, 'No.'), ('En P', False, 'No.')]),
        dict(q='La distancia PD es igual a…', o=[('La distancia principal VP', True, 'Rectas a 45°.'), ('La altura del observador', False, 'No.'), ('El lado del cuadrado', False, 'No.'), ('Cero', False, 'No.')]),
    ],
    trucos=['Primero LT, LH, P y puntos de fuga; después el objeto.', 'Usa la diagonal hacia D para cualquier profundidad en la frontal.', 'Comprueba: todas las aristas paralelas deben ir al mismo punto de fuga.'],
    errores=['Medir alturas detrás del cuadro sin fugarlas.', 'Colocar los puntos de fuga fuera de la LH para rectas horizontales.', 'Poner el punto de vista demasiado cerca y deformar el objeto.'],
    videos=[('K7RBjyJtTdk', 'Perspectiva cónica frontal (un punto de fuga)', 'JR Profe Dibujo Manilva')],
    mas=r'''<p>Mira una fotografía de la calle Mayor de Cartagena o de la Gran Vía de Murcia tomada desde el centro de la calzada: los bordes de las aceras y las cornisas fugan a un mismo punto. Comprueba con una regla dónde está la línea de horizonte.</p>''',
)
