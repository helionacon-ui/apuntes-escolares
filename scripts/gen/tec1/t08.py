from svgs import *
from ._fig import tabla


def balance():
    W = 440
    b = arrow_defs()
    datos = [('Absorbida  V·I', 120, AC), ('Pérdidas en el cobre  Ri·I²', 10, C4), ('Electromagnética  E′·I', 110, C3), ('Pérdidas mecánicas y en el hierro', 8, C5), ('Útil (en el eje)', 102, C6)]
    for k, (n, v, c) in enumerate(datos):
        y = 10 + k * 30
        b += f'<rect x="10" y="{y}" width="{v * 2.6:.0f}" height="22" rx="4" fill="{c}" opacity=".75"/>' + txt(v * 2.6 + 18, y + 16, f'{n}: {v} W', FG, 11.5, 'start')
    b += txt(10, 175, 'η = 102 / 120 = 85 %', C6, 13, 'start', True)
    return svg(W + 120, 186, b, 'Balance de potencias de un motor')


def figs():
    rows = [('Resistencia', 'limita la corriente; código de colores', AC), ('LDR / NTC', 'R cambia con la luz / la temperatura', C2),
            ('Condensador', 'almacena carga: C en faradios; temporiza', C3), ('Diodo', 'deja pasar la corriente en un sentido', C4),
            ('LED', 'diodo que emite luz; siempre con resistencia', C5), ('Transistor', 'interruptor o amplificador: Ic = β · Ib', C6),
            ('Relé', 'una bobina acciona un contacto', MU)]
    return [('Balance de potencias', balance(), 'Motor de 24 V que absorbe 5 A con Ri = 0,4 Ω: E′ = 24 − 0,4 · 5 = 22 V. La diferencia entre lo que entra y lo que sale se convierte en calor.'),
            ('Componentes electrónicos', tabla(rows, x2=128, size=12, label='Componentes electrónicos básicos'), 'Con estos componentes se construyen los circuitos de control: un sensor (LDR), un transistor que amplifica y un relé que mueve una carga grande.')]


T = dict(
    n=8, id='maquinas', titulo='Máquinas eléctricas de continua y componentes electrónicos', bloque='Sistemas eléctricos y electrónicos', saberes=['D2', 'D1'],
    objetivo='Explicar cómo funcionan los motores y generadores de corriente continua, hacer su balance de potencias y su rendimiento, y usar resistencias, LDR, condensadores, diodos, LED, transistores y relés en circuitos sencillos de control.',
    flash=[
        'Motor CC: una corriente en un campo magnético sufre una fuerza (F = B · I · L) → par de giro.',
        'Fuerza contraelectromotriz: V = E′ + Ri · I. Arranque: E′ = 0 → corriente muy alta.',
        'P absorbida = V · I; P cobre = Ri · I²; P útil = P absorbida − pérdidas; η = P útil / P absorbida.',
        'LED: R = (V fuente − V LED) / I LED.',
        'Transistor: Ic = β · Ib; en corte no conduce, en saturación es un interruptor cerrado.',
    ],
    cero=[
        'Un motor eléctrico convierte energía eléctrica en giro; un generador hace lo contrario.',
        'Funcionan gracias a la relación entre electricidad y magnetismo.',
        'Los componentes electrónicos (diodos, transistores…) son las piezas con las que se controlan los circuitos.',
    ],
    fondo=[
        ('Principio del motor y del generador', r'''<p>Un conductor con corriente dentro de un campo magnético sufre una fuerza (<b>F = B · I · L</b>); en una espira, las fuerzas sobre los dos lados forman un par que la hace girar. El <b>colector</b> (delgas y escobillas) invierte la corriente cada media vuelta para que el giro continúe. El motor de continua tiene un <b>estátor</b> (imanes o bobinas inductoras que crean el campo) y un <b>rotor</b> o inducido (bobinas que giran). Si se hace girar el rotor desde fuera, aparece una tensión inducida (ley de Faraday): es un <b>generador</b> o dinamo.</p>'''),
        ('Fuerza contraelectromotriz y potencias', r'''<p>Al girar, el inducido del motor genera una tensión opuesta, la <b>fuerza contraelectromotriz</b> E′, proporcional a la velocidad. Se cumple <b>V = E′ + Ri · I</b>, donde Ri es la resistencia del inducido. En el <b>arranque</b> el motor está quieto, E′ = 0 y la corriente es V / Ri, muchas veces la nominal: por eso se usan arrancadores o controladores. Balance: P absorbida = V · I; pérdidas en el cobre = Ri · I²; P electromagnética = E′ · I; a esta se le restan las pérdidas mecánicas y en el hierro para obtener la <b>P útil</b> en el eje, y η = P útil / P absorbida. Según cómo se conecten inductor e inducido, los motores son de excitación independiente, serie (mucho par al arrancar), derivación o compuesta; hoy son muy comunes los de imanes permanentes y los <b>sin escobillas</b> (drones, patinetes).</p>
<div class="box trap"><b>Cuidado</b> E′ no es la tensión de la fuente: es la que genera el propio motor al girar, siempre algo menor que V.</div>'''),
        ('Componentes pasivos y diodos', r'''<p>Las <b>resistencias</b> limitan la corriente; su valor se lee con el código de colores. Las <b>LDR</b> bajan su resistencia con la luz y las <b>NTC</b> con la temperatura: son sensores. El <b>condensador</b> almacena carga (Q = C · V) y se carga a través de una resistencia en un tiempo del orden de τ = R · C: sirve para temporizar y filtrar. El <b>diodo</b> solo conduce en un sentido (de ánodo a cátodo) y se usa para rectificar y proteger. El <b>LED</b> es un diodo que emite luz; necesita una resistencia en serie: R = (V fuente − V LED) / I.</p>'''),
        ('Transistores y relés', r'''<p>El <b>transistor</b> bipolar tiene base, colector y emisor; una pequeña corriente de base controla una corriente de colector mayor: <b>Ic = β · Ib</b>. Trabaja en <b>corte</b> (no conduce: interruptor abierto), en zona <b>activa</b> (amplificador) o en <b>saturación</b> (interruptor cerrado). Un circuito típico: una LDR y una resistencia forman un divisor de tensión; al oscurecer sube la tensión en la base, el transistor satura y enciende un LED o activa un <b>relé</b>, cuyo contacto puede gobernar una carga de mucha más potencia aislada del circuito de control.</p>'''),
    ],
    reel='tec1-t8-maquinas', sim=('motorcc', 'Motor de corriente continua', 'Ajusta la tensión, la corriente que pide la carga y la resistencia del inducido: obtén E′, las pérdidas, la potencia útil y el rendimiento.'),
    ejemplos=[
        dict(t='Balance de un motor', enun=r'''<p>Un motor de 24 V absorbe 5 A; su inducido tiene 0,4 Ω y las pérdidas mecánicas y en el hierro son 8 W. Calcula E′, potencias y rendimiento.</p>''',
             sol=r'''<p>E′ = 24 − 0,4 · 5 = <b>22 V</b>. P absorbida = 24 · 5 = 120 W; P cobre = 0,4 · 25 = 10 W; P electromagnética = 22 · 5 = 110 W; P útil = 110 − 8 = <b>102 W</b>. η = 102 / 120 = <b>85 %</b>.</p>'''),
        dict(t='Corriente de arranque', enun=r'''<p>¿Qué corriente absorbe ese motor en el instante de arrancar? ¿Qué resistencia habría que añadir en serie para limitarla a 15 A?</p>''',
             sol=r'''<p>En el arranque E′ = 0: I = 24 / 0,4 = <b>60 A</b>, doce veces la nominal. Para 15 A: R total = 24 / 15 = 1,6 Ω → resistencia de arranque = 1,6 − 0,4 = <b>1,2 Ω</b>, que se va quitando cuando el motor coge velocidad.</p>'''),
        dict(t='Resistencia de un LED', enun=r'''<p>Un LED rojo (2 V, 20 mA) se conecta a la salida de 5 V de una placa de microcontrolador. ¿Qué resistencia necesita? ¿Qué potencia disipa?</p>''',
             sol=r'''<p>R = (5 − 2) / 0,020 = <b>150 Ω</b> (se usa el valor comercial de 150 Ω o el siguiente, 220 Ω, que da algo menos de brillo). P = (5 − 2) · 0,020 = <b>0,06 W</b>: basta con una resistencia de ¼ W.</p>'''),
    ],
    test=[
        dict(q='La fuerza contraelectromotriz de un motor…', o=[
            ('Crece con la velocidad de giro', True, 'La genera el propio giro.'),
            ('Es máxima en el arranque', False, 'En el arranque es cero.'),
            ('Es igual a la tensión de alimentación', False, 'Es algo menor: V = E′ + Ri·I.'),
            ('No depende del motor', False, 'Sí.')]),
        dict(q='¿Por qué la corriente de arranque de un motor CC es tan alta?', o=[
            ('Porque E′ = 0 y solo la limita Ri', True, 'I = V / Ri.'),
            ('Porque la tensión sube al arrancar', False, 'No.'),
            ('Porque el colector se cortocircuita', False, 'No.'),
            ('No es alta', False, 'Lo es.')]),
        dict(q='Un diodo LED necesita una resistencia en serie para…', o=[
            ('Limitar la corriente', True, 'Si no, se quema.'),
            ('Aumentar el brillo', False, 'Lo reduce un poco.'),
            ('Cambiar el color', False, 'No.'),
            ('Invertir la polaridad', False, 'No.')]),
        dict(q='Un transistor en saturación se comporta como…', o=[
            ('Un interruptor cerrado', True, 'Conduce al máximo.'),
            ('Un interruptor abierto', False, 'Eso es en corte.'),
            ('Un condensador', False, 'No.'),
            ('Un amplificador lineal', False, 'Eso es la zona activa.')]),
    ],
    trucos=['Empieza el balance por V = E′ + Ri·I: con E′ salen las demás potencias.', 'Comprueba que P absorbida = P cobre + P electromagnética.', 'En los LED, si dudas entre dos resistencias comerciales, elige la mayor.'],
    errores=['Confundir E′ con la tensión de la red.', 'Olvidar las pérdidas mecánicas al calcular la potencia útil.', 'Conectar un LED al revés: no luce (polaridad).'],
    videos=[('5hYUdnMnwss', '¿Cómo funciona un motor de corriente continua?', 'Tecnología con CLASE')],
    mas=r'''<p>Desmonta mentalmente un patinete eléctrico: batería (continua), controlador electrónico (transistores que trocean la tensión) y motor sin escobillas en la rueda, que en las frenadas actúa como generador y recarga un poco la batería. Busca en su ficha técnica la tensión, la potencia y la capacidad de la batería en Wh.</p>''',
)
