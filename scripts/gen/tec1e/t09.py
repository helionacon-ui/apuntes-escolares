from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Dispositivo', ['sensor de', 'humedad'], C2), ('Red', ['wifi o', 'radio'], C3), ('Nube / servidor', ['guarda datos', 'y aplica reglas'], AC), ('App', ['avisos y', 'control remoto'], C4)],
               label='Arquitectura del internet de las cosas', bw=100)
    rows = [('Confort', 'climatización, persianas, iluminación', AC), ('Seguridad', 'alarmas, cámaras, detectores de humo o agua', C4), ('Energía', 'enchufes inteligentes, horarios de bajo precio', C6),
            ('Accesibilidad', 'control por voz para personas con movilidad reducida', C2), ('Riesgos', 'contraseñas por defecto, privacidad de los datos', C5)]
    f2 = tabla(rows, x2=110, size=12, label='Domótica: usos y riesgos')
    return [('IoT', f1, 'Los objetos se conectan para enviar datos y recibir órdenes.'),
            ('Domótica', f2, 'Automatizar la vivienda mejora confort y ahorro, pero exige cuidar la seguridad.')]


T = dict(
    n=9, id='iot', titulo='Internet de las cosas y domótica', bloque='Pensamiento computacional, programación y robótica', saberes=['C3'],
    objetivo='Explicar qué es el internet de las cosas, describir los elementos de una instalación domótica y diseñar reglas de automatización valorando su utilidad y sus riesgos.',
    flash=[
        'IoT: objetos con sensores conectados a internet.',
        'Elementos: dispositivo, red, servidor o nube, aplicación.',
        'Domótica: automatización de la vivienda (confort, seguridad, energía).',
        'Reglas SI… ENTONCES… con condiciones Y / O.',
        'Seguridad: cambiar contraseñas por defecto y actualizar.',
    ],
    cero=[
        'Hoy hay bombillas, enchufes y relojes conectados.',
        'Envían datos y se pueden controlar desde el móvil.',
        'Programar la casa es como programar un robot quieto.',
    ],
    fondo=[
        ('Internet de las cosas', r'''<p>El <b>IoT</b> conecta objetos cotidianos a internet: un sensor de humedad en un campo de lechugas del Campo de Cartagena envía datos a un servidor, que decide cuándo regar y avisa al agricultor en el móvil. Elementos: <b>dispositivo</b> (sensor y actuador), <b>conectividad</b> (wifi, bluetooth, radio de largo alcance), <b>plataforma</b> que guarda y procesa los datos y <b>aplicación</b> para el usuario.</p>'''),
        ('Domótica', r'''<p>La <b>domótica</b> automatiza la vivienda. Sensores (presencia, temperatura, apertura de ventanas, humo, inundación) y actuadores (relés, motores de persiana, válvulas) se coordinan mediante <b>reglas</b>: SI es de noche Y hay alguien en la sala, ENTONCES enciende la luz. Ventajas: confort, ahorro energético, seguridad y accesibilidad para personas mayores o con discapacidad.</p>'''),
        ('Riesgos', r'''<p>Cada dispositivo conectado es una posible puerta de entrada. Hay que cambiar la <b>contraseña por defecto</b>, actualizar el software, usar una red separada si es posible y pensar qué datos se comparten (una cámara o un altavoz pueden registrar información privada).</p>
<div class="box trap"><b>Cuidado</b> «Inteligente» no significa seguro: muchos ataques usan cámaras y routers con la contraseña de fábrica.</div>'''),
    ],
    reel='te1-t9-iot', sim=('domotica', 'Reglas de una casa domótica', 'Cambia el estado de los sensores (luz, presencia, temperatura, ventana) y comprueba qué reglas se cumplen y qué hacen los actuadores.'),
    ejemplos=[
        dict(t='Regla', enun='Escribe una regla para ahorrar agua en el riego de un jardín de Murcia.',
             sol='<p>SI la humedad del suelo &lt; 30 % Y no se prevé lluvia Y es de noche ENTONCES riega 10 minutos.</p><p class="sol-ok">Condiciones unidas por Y.</p>'),
        dict(t='Elementos', enun='En una alarma de inundación, identifica sensor, actuador y red.',
             sol='<p>Sensor de agua en el suelo; actuador: válvula que corta el agua y sirena; red: wifi que envía el aviso al móvil.</p><p class="sol-ok">Entrada, salida, comunicación.</p>'),
        dict(t='Seguridad', enun='¿Qué tres medidas tomarías al instalar una cámara conectada?',
             sol='<p>Cambiar la contraseña de fábrica, actualizar el software y no orientarla hacia zonas privadas.</p><p class="sol-ok">Seguridad y privacidad.</p>'),
    ],
    test=[
        dict(q='IoT significa…', o=[
            ('internet de las cosas', True, 'Internet of Things.'),
            ('interfaz de ordenadores', False, 'No.'),
            ('impresora de objetos', False, 'No.'),
            ('inteligencia total', False, 'No.')]),
        dict(q='Un detector de humo en una casa domótica es…', o=[
            ('un sensor', True, 'Entrada.'),
            ('un actuador', False, 'No actúa.'),
            ('la nube', False, 'No.'),
            ('una aplicación', False, 'No.')]),
        dict(q='Lo primero al instalar un dispositivo conectado es…', o=[
            ('cambiar la contraseña por defecto', True, 'Es la puerta más común de ataque.'),
            ('pintarlo', False, 'No.'),
            ('desactivar las actualizaciones', False, 'Al revés.'),
            ('compartir la clave', False, 'Nunca.')]),
        dict(q='La regla «SI A Y B ENTONCES C» se cumple cuando…', o=[
            ('se cumplen A y B a la vez', True, 'Y lógico.'),
            ('se cumple A o B', False, 'Eso es O.'),
            ('no se cumple ninguna', False, 'No.'),
            ('siempre', False, 'No.')]),
    ],
    trucos=['IoT = sensor + red + nube + app.', 'Regla = condición + acción.', 'Contraseña de fábrica: cámbiala.'],
    errores=['Confundir Y con O en las reglas.', 'Pensar que la domótica solo es comodidad.', 'Olvidar la privacidad.'],
    videos=[('XxUGocjv8C4', 'Qué es el internet de las cosas', 'Explainerstv')],
    mas=r'''<p>Diseña las reglas domóticas de tu aula ideal para ahorrar energía en verano.</p>''',
)
