from svgs import *
from ._fig import tabla


def figs():
    E = [('Precámbrico', 4540, 541, MU), ('Paleozoico', 541, 252, C3), ('Mesozoico', 252, 66, C4), ('Cenozoico', 66, 0, C6)]
    b = ''
    X = lambda ma: 20 + (4540 - ma) / 4540 * 460
    for n, a, z, c in E:
        b += f'<rect x="{X(a):.1f}" y="40" width="{X(z) - X(a):.1f}" height="34" fill="{c}" opacity=".3" stroke="{c}"/>'
    b += txt(X(2500), 62, 'Precámbrico (≈ 88 % del tiempo)', MU, 12, 'middle', True)
    for ma, t, c, dy in [(541, 'Paleozoico', C3, 100), (252, 'Mesozoico', C4, 118), (66, 'Cenozoico', C6, 136)]:
        b += line(X(ma), 74, X(ma), dy - 10, c, 1) + txt(X(ma) - 4, dy, f'{t} ({ma} Ma)', c, 11, 'end', True)
    b += txt(20, 30, '4540 Ma', FG, 11, 'start') + txt(480, 30, 'hoy', FG, 11, 'end')
    f1 = svg(500, 150, b, 'Eones y eras a escala')
    rows = [('Superposición', 'abajo, lo más antiguo', AC), ('Fósil guía', 'vivió poco tiempo y en muchos sitios', C4), ('Datación radiométrica', 'semivida de isótopos', C3),
            ('Carbono-14', 'semivida 5730 años, hasta unos 50 000', C2), ('Extinciones masivas', 'cinco; la del Pérmico, la mayor', C5)]
    f2 = tabla(rows, x2=180, size=13, label='Herramientas para leer el tiempo')
    return [('Tiempo geológico', f1, 'Si la historia de la Tierra fuera un día, los humanos aparecerían en los últimos segundos.'),
            ('Datación', f2, 'Datación relativa (qué es antes) y absoluta (cuántos años).')]


T = dict(
    n=4, id='historia-tierra', titulo='La historia de la Tierra y de la vida', bloque='Historia de la Tierra y de la vida', saberes=['C1'],
    objetivo='Comprender el tiempo geológico, aplicar métodos de datación relativa y absoluta, interpretar fósiles y describir los grandes acontecimientos de la historia de la vida.',
    flash=[
        'Edad de la Tierra: unos 4540 millones de años (Ma).',
        'Principio de superposición: los estratos inferiores son más antiguos.',
        'Datación radiométrica: tras cada semivida queda la mitad del isótopo.',
        'Eras: Precámbrico, Paleozoico, Mesozoico, Cenozoico.',
        'Extinción del final del Cretácico (66 Ma): impacto de un asteroide.',
    ],
    cero=[
        'Las rocas son un libro que cuenta la historia de la Tierra.',
        'Los fósiles muestran cómo ha cambiado la vida.',
        'El tiempo geológico es enorme: se mide en millones de años.',
    ],
    fondo=[
        ('Datación relativa', r'''<p>Ordena los acontecimientos sin dar fechas. <b>Superposición</b>: en una serie sin deformar, los estratos de abajo son más antiguos. <b>Horizontalidad original</b>: si están plegados, se deformaron después. <b>Relaciones de corte</b>: una falla o un dique es posterior a lo que corta. Los <b>fósiles guía</b> (trilobites, ammonites) permiten correlacionar estratos de lugares distintos.</p>'''),
        ('Datación absoluta', r'''<p>Usa la desintegración de isótopos radiactivos: tras una <b>semivida</b> queda la mitad del isótopo original. Edad \(t = T_{1/2} \cdot \log_2(N_0/N)\). El <b>carbono-14</b> (semivida 5730 años) sirve para restos orgánicos de hasta unos 50 000 años; el potasio-argón o el uranio-plomo, para rocas de millones de años.</p>'''),
        ('Historia de la vida', r'''<p><b>Precámbrico</b>: primeras células (más de 3500 Ma), cianobacterias que oxigenan la atmósfera, primeros eucariotas y pluricelulares. <b>Paleozoico</b> (541-252 Ma): explosión cámbrica, peces, colonización de la tierra por plantas y animales, bosques de helechos, anfibios y reptiles; termina con la mayor extinción (Pérmico). <b>Mesozoico</b> (252-66 Ma): dinosaurios, primeros mamíferos, aves y plantas con flor; termina con el impacto de un asteroide (cráter de Chicxulub). <b>Cenozoico</b>: diversificación de mamíferos, glaciaciones y evolución humana.</p>'''),
        ('Fósiles en la Región', r'''<p>En la Región de Murcia hay yacimientos importantes: la <b>Cueva Victoria</b> (Cartagena), con fauna de hace unos 800 000 años y posibles restos humanos de esa época, y la <b>Sima de las Palomas</b> (Torre-Pacheco), con neandertales.</p>
<div class="box trap"><b>Cuidado</b> El carbono-14 no sirve para datar dinosaurios: sus restos tienen decenas de millones de años.</div>'''),
    ],
    reel='bg1-t4-historia', sim=('datacion', 'Reloj radiactivo', 'Elige un isótopo y la fracción que queda: el simulador calcula la edad de la muestra y dibuja la curva de desintegración.'),
    ejemplos=[
        dict(t='Semivida', enun='Un hueso conserva el 25 % del carbono-14 original. ¿Qué edad tiene?',
             sol=r'''<p>25 % = \(\tfrac14 = (\tfrac12)^2\): han pasado 2 semividas.</p><p class="sol-ok">\(2 \cdot 5730 = 11\,460\) años.</p>'''),
        dict(t='Corte geológico', enun='Un dique volcánico atraviesa tres estratos y está cubierto por un cuarto. Ordena los hechos.',
             sol=r'''<p class="sol-ok">Se depositan los tres estratos → intrusión del dique → erosión → depósito del cuarto estrato.</p>'''),
        dict(t='Fósil guía', enun='¿Por qué los ammonites son buenos fósiles guía del Mesozoico?',
             sol=r'''<p class="sol-ok">Evolucionaron rápido (cada especie duró poco), fueron abundantes y se extendieron por todos los mares.</p>'''),
    ],
    test=[
        dict(q='La Tierra tiene unos…', o=[('4540 millones de años', True, 'Datación de meteoritos.'), ('6000 años', False, 'No.'), ('13 800 Ma', False, 'Edad del universo.'), ('541 Ma', False, 'Inicio del Paleozoico.')]),
        dict(q='Tras tres semividas queda…', o=[('1/8', True, '(1/2)³.'), ('1/3', False, 'No.'), ('1/6', False, 'No.'), ('0', False, 'No.')]),
        dict(q='Los dinosaurios vivieron en el…', o=[('Mesozoico', True, '252-66 Ma.'), ('Paleozoico', False, 'No.'), ('Cenozoico', False, 'No.'), ('Precámbrico', False, 'No.')]),
        dict(q='La mayor extinción masiva fue la del…', o=[('Pérmico', True, 'Fin del Paleozoico.'), ('Cretácico', False, 'La de los dinosaurios.'), ('Cuaternario', False, 'No.'), ('Cámbrico', False, 'No.')]),
    ],
    trucos=['Semivida: divide entre dos tantas veces como semividas.', 'Eras: Pre-Paleo-Meso-Ceno: «antes, antigua, media, reciente».', 'Corte: lo que corta es más moderno.'],
    errores=['Usar carbono-14 para rocas de millones de años.', 'Pensar que humanos y dinosaurios coincidieron.', 'Olvidar que el Precámbrico es la mayor parte del tiempo.'],
    videos=[('E5OoB53Z0Y0', 'Eones, eras, periodos y épocas en 13 minutos', 'MultiChannel')],
    mas=r'''<p>Investiga qué se ha encontrado en la Cueva Victoria de Cartagena y por qué es importante para la llegada de los humanos a Europa.</p>''',
)
