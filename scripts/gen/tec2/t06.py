from svgs import *
from ._fig import tabla


def figs():
    rows = [('1. Admisión', 'pistón baja, válvula de admisión abierta: entra mezcla (Otto) o aire (diésel)', AC),
            ('2. Compresión', 'válvulas cerradas, pistón sube y comprime', C2),
            ('3. Explosión-expansión', 'chispa (Otto) o inyección en aire caliente (diésel): único tiempo motor', C4),
            ('4. Escape', 'pistón sube, válvula de escape abierta: salen los gases', C3)]
    f1 = tabla(rows, x2=150, size=12, label='Motor de cuatro tiempos')
    P = Plot(440, 280, (0, 9), (0, 44), pad=40)
    P.axes(xt=[1, 4, 8], yt=[10, 20, 30, 40], xl='V', yl='p')
    P.curve(lambda v: 8 ** 1.4 / v ** 1.4, 1, 8, c=C2)
    P.curve(lambda v: 40 / v ** 1.4, 1, 8, c=C4)
    P.seg(1, 8 ** 1.4, 1, 40, C5, 3)
    P.seg(8, 1, 8, 40 / 8 ** 1.4, AC, 3)
    P.dot(8, 1, FG, 4, label='1', dx=6, dy=-4)
    P.dot(1, 8 ** 1.4, FG, 4, label='2', dx=6, dy=4)
    P.dot(1, 40, FG, 4, label='3', dx=6, dy=-4)
    P.dot(8, 40 / 8 ** 1.4, FG, 4, label='4', dx=6, dy=-4)
    P.label(1.4, 30, 'aporte de calor (chispa)', C5, 12, 'start')
    P.label(4.6, 9, 'expansión', C4, 12, 'start')
    P.label(1, -3.5, 'PMS', MU, 11)
    P.label(8, -3.5, 'PMI', MU, 11)
    f2 = P.render('Ciclo Otto ideal')
    return [('Los cuatro tiempos', f1, 'En el motor de cuatro tiempos cada cilindro da una carrera de trabajo cada dos vueltas del cigüeñal; en el de dos tiempos, una cada vuelta.'),
            ('Ciclo Otto ideal', f2, 'Dos adiabáticas (compresión y expansión) y dos isocoras (combustión y escape). Su rendimiento solo depende de la relación de compresión.')]


T = dict(
    n=6, id='motores', titulo='Motores de combustión interna alternativos', bloque='Sistemas mecánicos', saberes=['C2'],
    objetivo='Explicar el funcionamiento de los motores de cuatro y dos tiempos de gasolina y diésel, y calcular cilindrada, relación de compresión, par, potencia, rendimiento del ciclo ideal y consumo.',
    flash=[
        'Cilindrada unitaria Vu = (π·D²/4)·L; total VT = z·Vu (z = número de cilindros).',
        'Relación de compresión rc = (Vu + Vc)/Vc (Vc = volumen de la cámara de combustión).',
        'Potencia P = M·ω, con ω = 2π·n/60 (n en rpm).',
        'Otto (chispa, rc ≈ 8-12) y diésel (autoinflamación, rc ≈ 14-22).',
        'Rendimiento Otto ideal: η = 1 − 1/rc^(γ−1), γ ≈ 1,4.',
    ],
    cero=[
        'Un motor de coche quema combustible dentro de los cilindros y empuja los pistones.',
        'El movimiento de vaivén del pistón se convierte en giro con la biela y el cigüeñal.',
        'Cuanto más se comprime la mezcla antes de quemarla, más rendimiento.',
    ],
    fondo=[
        ('Partes y conceptos', r'''<p>El <b>pistón</b> se mueve dentro del cilindro entre el punto muerto superior (<b>PMS</b>) y el inferior (<b>PMI</b>); la distancia es la <b>carrera</b> L y el diámetro del cilindro, el <b>calibre</b> D. La <b>biela</b> y el <b>cigüeñal</b> transforman el movimiento alternativo en rotación; el <b>árbol de levas</b> abre las válvulas. <b>Cilindrada unitaria</b>: Vu = π·D²/4·L; <b>total</b>: VT = z·Vu. <b>Volumen de la cámara</b> Vc: el que queda con el pistón en el PMS. <b>Relación de compresión</b>: rc = (Vu + Vc)/Vc.</p>'''),
        ('Ciclos de cuatro y dos tiempos', r'''<p><b>Cuatro tiempos</b>: admisión, compresión, explosión-expansión y escape, en dos vueltas del cigüeñal. <b>Dos tiempos</b>: el ciclo se completa en una vuelta; las lumbreras del cilindro sustituyen a las válvulas y el cárter hace de bomba; es más simple y ligero, pero contamina más. <b>Otto</b> (gasolina): mezcla aire-combustible encendida por la bujía. <b>Diésel</b>: se comprime solo aire hasta una temperatura que inflama el gasóleo inyectado; mayor relación de compresión y mayor rendimiento, motores más robustos. En un motor de 4T con z cilindros a n rpm hay z·n/2 explosiones por minuto.</p>'''),
        ('Par, potencia y rendimiento', r'''<p>El <b>par motor</b> M (N·m) es el momento que entrega el cigüeñal; la <b>potencia</b> es P = M·ω = M·2πn/60. Las curvas características muestran que el par máximo y la potencia máxima se dan a regímenes distintos. El <b>rendimiento</b> del ciclo Otto ideal es η = 1 − 1/rc^(γ−1): con rc = 10, η ≈ 60 %; los motores reales rondan el 25-35 % (gasolina) y el 35-45 % (diésel) por pérdidas de calor, rozamiento y combustión incompleta. El <b>consumo específico</b> (g/kWh) indica cuánto combustible gasta el motor por unidad de energía útil.</p>'''),
        ('Motores y medio ambiente', r'''<p>Los gases de escape contienen CO₂, CO, óxidos de nitrógeno (NOx), hidrocarburos sin quemar y partículas. Los catalizadores, los filtros de partículas y la normativa europea de emisiones los reducen. La electrificación (híbridos, eléctricos) y los combustibles renovables son las alternativas actuales; en Murcia, el tranvía es un ejemplo de transporte urbano eléctrico.</p>
<div class="box trap"><b>Cuidado</b> En la relación de compresión se usa la cilindrada unitaria (de un cilindro), no la total.</div>'''),
    ],
    reel='t-t6-motores', sim=('motor', 'Calcula un motor', 'Elige el calibre, la carrera, el número de cilindros, la relación de compresión, el par y las revoluciones: calcula cilindrada, cámara, potencia y rendimiento ideal.'),
    ejemplos=[
        dict(t='Cilindrada', enun=r'''<p>Un motor de 4 cilindros tiene 80 mm de diámetro y 90 mm de carrera. Calcula la cilindrada unitaria y total. Si rc = 10, ¿cuánto vale la cámara de combustión?</p>''',
             sol=r'''<p>Vu = π·8²/4·9 = 50,27·9 = <b>452,4 cm³</b>. VT = 4·452,4 = <b>1810 cm³</b>. rc = (Vu + Vc)/Vc → Vc = Vu/(rc − 1) = 452,4/9 = <b>50,3 cm³</b>.</p>'''),
        dict(t='Potencia', enun=r'''<p>Ese motor da un par de 150 N·m a 4000 rpm. Calcula la potencia en kW y en CV.</p>''',
             sol=r'''<p>ω = 2π·4000/60 = 418,9 rad/s. P = 150·418,9 = 62 830 W = <b>62,8 kW</b> = 62 830/736 = <b>85,4 CV</b>.</p>'''),
        dict(t='Rendimiento', enun=r'''<p>Calcula el rendimiento del ciclo Otto ideal con rc = 10 y el número de explosiones por minuto del motor a 3000 rpm.</p>''',
             sol=r'''<p>η = 1 − 1/10^0,4 = 1 − 0,398 = <b>0,602 (60,2 %)</b>. Explosiones: 4 cilindros · 3000/2 = <b>6000 por minuto</b>.</p>'''),
    ],
    test=[
        dict(q='En un motor de cuatro tiempos, el único tiempo que produce trabajo es…', o=[
            ('La explosión-expansión', True, 'Los demás consumen.'),
            ('La admisión', False, 'No.'),
            ('La compresión', False, 'Consume trabajo.'),
            ('El escape', False, 'No.')]),
        dict(q='rc = (Vu + Vc)/Vc. Si Vu = 450 cm³ y Vc = 50 cm³…', o=[
            ('rc = 10', True, '500/50.'),
            ('rc = 9', False, 'Sería Vu/Vc.'),
            ('rc = 8', False, 'No.'),
            ('rc = 11', False, 'No.')]),
        dict(q='El motor diésel enciende el combustible…', o=[
            ('Por compresión del aire (autoinflamación)', True, 'No tiene bujía.'),
            ('Con una bujía', False, 'Otto.'),
            ('Con un calentador continuo', False, 'Solo arranque en frío.'),
            ('Con una chispa en el escape', False, 'No.')]),
        dict(q='1 CV equivale a…', o=[
            ('736 W', True, 'Caballo de vapor.'),
            ('1000 W', False, 'Es 1 kW.'),
            ('746 W', False, 'Es el HP inglés.'),
            ('100 W', False, 'No.')]),
    ],
    trucos=['Trabaja en cm: la cilindrada sale en cm³.', 'Vc = Vu/(rc − 1).', 'Potencia: pasa rpm a rad/s multiplicando por 2π/60.'],
    errores=['Usar la cilindrada total para la relación de compresión.', 'Olvidar dividir entre 2 las explosiones en 4T.', 'Mezclar CV y kW.'],
    videos=[('3oTQexMAj-I', 'Motor de 4 tiempos y motor de 2 tiempos', 'El Inge Teddy')],
    mas=r'''<p>El artículo <a href="https://es.wikipedia.org/wiki/Ciclo_de_cuatro_tiempos" rel="noopener" target="_blank">Ciclo de cuatro tiempos</a> de Wikipedia incluye una animación del motor.</p>''',
)
