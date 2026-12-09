from svgs import *
from ._fig import tabla, caja


def lazo():
    b = arrow_defs()
    b += txt(10, 58, 'consigna', C4, 11.5, 'start', True) + line(10, 66, 66, 66, C4, 1.6, arrow=True)
    b += f'<circle cx="80" cy="66" r="13" fill="none" stroke="{FG}" stroke-width="1.6"/>' + txt(80, 71, 'Σ', FG, 13) + txt(62, 86, '+', FG, 12) + txt(92, 96, '−', FG, 14, 'middle', True)
    b += line(93, 66, 118, 66, MU, 1.6, arrow=True) + txt(106, 58, 'error', MU, 10)
    b += caja(120, 42, 100, 48, 'Controlador', ['decide'], AC)
    b += line(220, 66, 246, 66, MU, 1.6, arrow=True)
    b += caja(248, 42, 96, 48, 'Actuador', ['calefactor'], C3)
    b += line(344, 66, 370, 66, MU, 1.6, arrow=True)
    b += caja(372, 42, 96, 48, 'Proceso', ['habitación'], C6)
    b += line(468, 66, 510, 66, C6, 1.6, arrow=True) + txt(506, 58, 'salida', C6, 11.5, 'end', True)
    b += line(490, 66, 490, 140, MU, 1.6) + line(490, 140, 344, 140, MU, 1.6, arrow=True)
    b += caja(248, 116, 96, 48, 'Sensor', ['termómetro'], C2)
    b += line(248, 140, 80, 140, MU, 1.6) + line(80, 140, 80, 81, MU, 1.6, arrow=True) + txt(160, 134, 'realimentación', MU, 10.5)
    return svg(516, 172, b, 'Sistema de control en lazo cerrado')


def figs():
    rows = [('Sensores', 'temperatura (NTC), luz (LDR), distancia (ultrasonidos, infrarrojos)', C2), ('', 'final de carrera, humedad, movimiento (PIR), presión', C2),
            ('Actuadores', 'motores CC, servomotores, paso a paso, relés', C3), ('', 'electroválvulas, cilindros neumáticos, LED, zumbadores', C3),
            ('Controladores', 'microcontrolador, autómata programable (PLC)', AC)]
    return [('Lazo cerrado', lazo(), 'El sensor mide la salida y el controlador la compara con la consigna: si hay error, corrige. En lazo abierto no hay sensor ni comparación.'),
            ('Sensores, actuadores y controladores', tabla(rows, x2=118, size=11.5, label='Sensores, actuadores y controladores'), 'Un sensor convierte una magnitud física en una señal eléctrica; un actuador hace lo contrario: convierte una orden en una acción.')]


T = dict(
    n=11, id='automaticos', titulo='Sistemas automáticos y robótica', bloque='Sistemas automáticos', saberes=['F1'],
    objetivo='Distinguir los sistemas de control en lazo abierto y cerrado, identificar sus bloques, elegir sensores y actuadores, programar un microcontrolador con entradas y salidas digitales y analógicas, y conocer los fundamentos de la robótica.',
    flash=[
        'Lazo abierto: la acción no depende del resultado (tostadora con temporizador).',
        'Lazo cerrado: un sensor realimenta la salida y se corrige el error (termostato).',
        'Bloques: consigna, comparador, controlador, actuador, proceso, sensor.',
        'Control todo o nada con histéresis: enciende por debajo de un umbral y apaga por encima de otro.',
        'Microcontrolador: entradas digitales (0/1), analógicas (conversor A/D) y salidas digitales o PWM.',
    ],
    cero=[
        'Un sistema automático hace su trabajo sin que una persona esté pendiente.',
        'Para eso necesita «sentir» (sensores), «pensar» (controlador) y «actuar» (actuadores).',
        'Un robot es un sistema automático que además se mueve y se puede reprogramar.',
    ],
    fondo=[
        ('Lazo abierto y lazo cerrado', r'''<p>En un sistema en <b>lazo abierto</b> la orden se da sin comprobar el resultado: una lavadora con un programa de tiempos o un riego con temporizador que riega aunque esté lloviendo. Es sencillo y barato, pero no corrige perturbaciones. En <b>lazo cerrado</b> un <b>sensor</b> mide la salida y se <b>realimenta</b>: el comparador calcula el <b>error</b> (consigna − medida) y el controlador actúa para reducirlo. Ejemplos: el termostato de un aire acondicionado, el control de crucero de un coche, el piloto automático de un barco. Es más preciso y se adapta a perturbaciones (abrir una ventana, una cuesta, el viento).</p>'''),
        ('Tipos de control', r'''<p>El control <b>todo o nada</b> enciende o apaga el actuador; para que no esté conmutando sin parar se usa <b>histéresis</b>: por ejemplo, encender la calefacción por debajo de 20 °C y apagarla por encima de 22 °C. El control <b>proporcional</b> actúa más cuanto mayor es el error, y los controladores <b>PID</b> añaden términos que eliminan el error que queda (integral) y anticipan los cambios (derivativo). Un buen sistema de control es <b>estable</b> (no oscila sin fin), <b>rápido</b> y <b>preciso</b>.</p>
<div class="box trap"><b>Cuidado</b> Que un sistema tenga un sensor no lo hace de lazo cerrado: tiene que medir la salida que se quiere controlar y usar esa medida para corregirla.</div>'''),
        ('Sensores, actuadores y microcontroladores', r'''<p>Los <b>sensores</b> pueden ser digitales (pulsador, final de carrera, sensor de movimiento PIR: dan 0 o 1) o analógicos (LDR, NTC, potenciómetro: dan una tensión variable que un <b>conversor A/D</b> de 10 bits transforma en un número de 0 a 1023). Los <b>actuadores</b> más usados son motores de continua (con un driver de potencia), <b>servomotores</b> (giran a un ángulo concreto), motores <b>paso a paso</b> (giran un ángulo fijo por pulso), relés, electroválvulas y cilindros neumáticos. Un <b>microcontrolador</b> es un pequeño ordenador en un chip con entradas y salidas; se programa con bloques o con texto, normalmente con una estructura de configuración (<code>setup</code>) y un bucle que se repite siempre (<code>loop</code>): leer sensores, decidir, actuar. Las salidas <b>PWM</b> encienden y apagan muy rápido para regular el brillo de un LED o la velocidad de un motor. En la industria se usan <b>autómatas programables</b> (PLC).</p>'''),
        ('Robótica', r'''<p>Un <b>robot</b> es una máquina programable con sensores, actuadores y cierto grado de autonomía. Los <b>brazos robóticos</b> industriales se describen por sus <b>grados de libertad</b> (cada articulación que puede moverse independientemente; seis permiten situar y orientar la herramienta en cualquier posición de su espacio de trabajo) y por su <b>efector final</b> (pinza, ventosa, soplete). Los robots móviles usan ruedas u orugas y sensores para orientarse: un seguidor de línea con infrarrojos, un aspirador con sensores de choque y de distancia. La <b>robótica colaborativa</b> trabaja junto a personas con sensores de fuerza que paran el movimiento ante un contacto.</p>'''),
    ],
    reel='tec1-t11-automaticos', sim=('termostato', 'Termostato con histéresis', 'Ajusta la consigna, la histéresis y la temperatura exterior: observa cómo el control todo o nada mantiene la habitación y cuántas veces conmuta.'),
    ejemplos=[
        dict(t='Identificar bloques', enun=r'''<p>Un invernadero del Campo de Cartagena tiene un sistema que abre las ventanas cuando la temperatura interior supera 28 °C. Identifica los bloques y el tipo de lazo.</p>''',
             sol=r'''<p>Consigna: 28 °C. Sensor: sonda de temperatura interior. Controlador: compara y decide (un microcontrolador o un autómata). Actuador: motor que abre las ventanas. Proceso: el aire del invernadero. Como se mide la misma temperatura que se quiere controlar, es <b>lazo cerrado</b>.</p>'''),
        dict(t='Lectura analógica', enun=r'''<p>Un sensor de temperatura da 10 mV/°C y se conecta a una entrada analógica de 10 bits con referencia de 5 V. Si la lectura es 51, ¿qué temperatura hay?</p>''',
             sol=r'''<p>Cada unidad vale 5 / 1023 ≈ 4,89 mV. Tensión = 51 · 4,89 ≈ 249 mV. Temperatura = 249 / 10 ≈ <b>25 °C</b>.</p>'''),
        dict(t='Programa de control', enun=r'''<p>Escribe en pseudocódigo el bucle de un termostato con histéresis: consigna 21 °C, ±1 °C.</p>''',
             sol=r'''<p><code>repetir siempre:</code><br><code>&nbsp;&nbsp;T ← leer_sensor()</code><br><code>&nbsp;&nbsp;si T &lt; 20: encender calefactor</code><br><code>&nbsp;&nbsp;si T &gt; 22: apagar calefactor</code><br><code>&nbsp;&nbsp;esperar 1 s</code><br>Entre 20 y 22 °C no se hace nada: el calefactor sigue como estaba. Eso es la histéresis.</p>'''),
    ],
    test=[
        dict(q='¿Cuál es un sistema en lazo abierto?', o=[
            ('Una tostadora con temporizador', True, 'No mide lo tostado que está el pan.'),
            ('Un termostato', False, 'Mide la temperatura.'),
            ('El control de crucero', False, 'Mide la velocidad.'),
            ('Una cisterna con boya', False, 'La boya mide el nivel: lazo cerrado.')]),
        dict(q='En un lazo cerrado, el error es…', o=[
            ('La diferencia entre la consigna y la medida', True, 'Lo que hay que corregir.'),
            ('Un fallo del sensor', False, 'No.'),
            ('La salida del actuador', False, 'No.'),
            ('El ruido eléctrico', False, 'No.')]),
        dict(q='La histéresis en un termostato sirve para…', o=[
            ('Evitar que conmute continuamente', True, 'Dos umbrales separados.'),
            ('Calentar más rápido', False, 'No.'),
            ('Medir mejor', False, 'No.'),
            ('Ahorrar sensores', False, 'No.')]),
        dict(q='Un servomotor se usa cuando se necesita…', o=[
            ('Girar a un ángulo concreto', True, 'Lleva su propio control de posición.'),
            ('Girar sin parar a mucha velocidad', False, 'Mejor un motor CC.'),
            ('Medir la luz', False, 'Eso es un sensor.'),
            ('Almacenar energía', False, 'No.')]),
    ],
    trucos=['Pregunta clave: ¿se mide lo mismo que se quiere controlar? Si sí, lazo cerrado.', 'Dibuja siempre el diagrama de bloques antes de programar.', 'En las lecturas analógicas, calcula primero cuántos mV vale cada unidad.'],
    errores=['Llamar lazo cerrado a cualquier sistema con un sensor.', 'Poner los dos umbrales de la histéresis iguales.', 'Conectar un motor directamente a una salida del microcontrolador sin driver.'],
    videos=[('zJ5TP_kkT2E', 'Tipos de sistemas de control automático', 'Guillermo A. Pennesi')],
    mas=r'''<p>Si en tu instituto hay placas de microcontrolador, monta el termostato del ejemplo con una NTC o un sensor de temperatura y un LED que haga de calefactor. Mide cuántas veces conmuta en diez minutos con histéresis de 0,5 °C y de 2 °C.</p>''',
)
