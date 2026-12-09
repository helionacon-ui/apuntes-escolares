from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Sensor', ['mide: luz,', 'distancia, temp.'], C2), ('Controlador', ['placa programable:', 'decide'], AC), ('Actuador', ['motor, LED,', 'zumbador, relé'], C4),
                ('Realimentación', ['el sensor comprueba', 'el resultado'], C6)], label='Sistema de control en lazo cerrado', bw=100)
    rows = [('Lazo abierto', 'no comprueba el resultado: tostadora con temporizador', AC), ('Lazo cerrado', 'mide y corrige: termostato, nivel del depósito', C2),
            ('Entradas', 'sensores: pulsador, LDR, ultrasonidos, NTC', C3), ('Salidas', 'actuadores: motores, servos, LED, relés', C4),
            ('Robot', 'sensores + control programable + actuadores', C5)]
    f2 = tabla(rows, x2=110, size=12, label='Control y robótica')
    return [('Lazo cerrado', f1, 'La realimentación permite corregir: si la temperatura baja, se enciende la calefacción.'),
            ('Tipos de control', f2, 'Un robot es un sistema de control en lazo cerrado que se puede reprogramar.')]


T = dict(
    n=8, id='control', titulo='Sistemas de control y robótica', bloque='Pensamiento computacional, programación y robótica', saberes=['C2'],
    objetivo='Distinguir sistemas de control en lazo abierto y cerrado, identificar sensores y actuadores, y programar una placa microcontroladora para que un robot o sistema reaccione a su entorno.',
    flash=[
        'Sistema de control: entrada → controlador → salida.',
        'Lazo abierto: no comprueba el resultado. Lazo cerrado: realimentación.',
        'Sensores (entradas) y actuadores (salidas).',
        'Microcontrolador: ordenador pequeño en una placa (Arduino, micro:bit…).',
        'Entradas y salidas digitales (0/1) y analógicas (valores intermedios).',
    ],
    cero=[
        'Muchos aparatos funcionan solos: la nevera, el semáforo, el ascensor.',
        'Miden algo, deciden y actúan.',
        'Un robot hace lo mismo, pero puedes cambiar su programa.',
    ],
    fondo=[
        ('Lazo abierto y cerrado', r'''<p>En un sistema en <b>lazo abierto</b> la salida no influye en la decisión: la lavadora sigue su programa aunque la ropa ya esté limpia. En <b>lazo cerrado</b> un sensor mide el resultado y el controlador corrige: el termostato enciende la calefacción cuando la temperatura baja de la consigna y la apaga al superarla. Para que no encienda y apague sin parar se usa una <b>histéresis</b>.</p>'''),
        ('Microcontroladores', r'''<p>Un <b>microcontrolador</b> es un pequeño ordenador con entradas y salidas. Se programa en bloques o en texto. Las entradas <b>digitales</b> solo valen 0 o 1 (pulsador); las <b>analógicas</b> dan un número en un rango (LDR, potenciómetro). Las salidas pueden encender un LED, mover un <b>servomotor</b> a un ángulo o activar un <b>relé</b> que controla un aparato de más potencia.</p>'''),
        ('Robótica', r'''<p>Un <b>robot</b> combina sensores, un controlador programable y actuadores. Un robot sigue-líneas usa dos sensores infrarrojos: si el izquierdo ve la línea negra, gira a la izquierda; si el derecho, a la derecha. Un robot que evita obstáculos usa ultrasonidos: si la distancia es menor de 15 cm, retrocede y gira. En la industria de la Región hay robots en conserveras, en el puerto de Cartagena y en almacenes de fruta.</p>
<div class="box trap"><b>Cuidado</b> Un motor no se conecta directamente a un pin de la placa: necesita un driver o un transistor.</div>'''),
    ],
    reel='te1-t8-control', sim=('termostato', 'Termostato con histéresis', 'Cambia la consigna, la histéresis y la temperatura exterior: observa cuántas veces se enciende el calefactor y cuánta energía gasta.'),
    ejemplos=[
        dict(t='Clasificar', enun='¿Lazo abierto o cerrado? a) Riego por temporizador. b) Riego con sensor de humedad.',
             sol='<p>a) Abierto: riega a la hora aunque llueva. b) Cerrado: mide la humedad y decide.</p><p class="sol-ok">El sensor cierra el lazo.</p>'),
        dict(t='Programa', enun='Escribe el pseudocódigo de un robot que evita obstáculos.',
             sol='<p>Repetir siempre: leer distancia; si distancia &lt; 15 cm → parar, retroceder, girar; si no → avanzar.</p><p class="sol-ok">Bucle + condicional.</p>'),
        dict(t='Entradas', enun='Clasifica: pulsador, LDR, LED, servomotor, sensor de ultrasonidos, zumbador.',
             sol='<p>Entradas: pulsador, LDR, ultrasonidos. Salidas: LED, servomotor, zumbador.</p><p class="sol-ok">Sensores y actuadores.</p>'),
    ],
    test=[
        dict(q='Un sistema en lazo cerrado…', o=[
            ('mide el resultado y corrige', True, 'Realimentación.'),
            ('nunca se apaga', False, 'No.'),
            ('no tiene sensores', False, 'Los necesita.'),
            ('solo usa temporizador', False, 'Eso es lazo abierto.')]),
        dict(q='Un servomotor es…', o=[
            ('un actuador', True, 'Salida.'),
            ('un sensor', False, 'No mide.'),
            ('un controlador', False, 'No decide.'),
            ('una pila', False, 'No.')]),
        dict(q='Una entrada digital puede valer…', o=[
            ('0 o 1', True, 'Dos estados.'),
            ('cualquier número', False, 'Eso analógica.'),
            ('solo 5', False, 'No.'),
            ('nada', False, 'No.')]),
        dict(q='La histéresis en un termostato sirve para…', o=[
            ('que no encienda y apague continuamente', True, 'Margen alrededor de la consigna.'),
            ('calentar más', False, 'No.'),
            ('medir la humedad', False, 'No.'),
            ('ahorrar pilas', False, 'No directamente.')]),
    ],
    trucos=['¿Hay sensor que mide la salida? → lazo cerrado.', 'Sensor = entrada; actuador = salida.', 'Prueba cada sensor por separado.'],
    errores=['Conectar un motor directo al pin.', 'Confundir controlador con actuador.', 'Olvidar el bucle principal.'],
    videos=[('zJ5TP_kkT2E', 'Tipos de sistemas de control automático', 'Guillermo A. Pennesi')],
    mas=r'''<p>Diseña en un simulador sin registro un robot sigue-líneas y prueba distintos circuitos.</p>''',
)
