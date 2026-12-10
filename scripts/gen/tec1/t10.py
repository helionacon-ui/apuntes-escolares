from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Sensor', ['mide: T, luz,', 'humedad'], C2), ('Controlador', ['microcontrolador', 'lee y decide'], AC), ('Red', ['wifi, LoRa,', 'móvil'], C3),
                ('Servidor', ['guarda y', 'analiza datos'], C5), ('Usuario', ['app, panel,', 'alertas'], C6)], 'Arquitectura IoT', bw=96, gap=20, h=62, size=11)
    rows = [('Phishing', 'mensaje falso que pide datos → no pinches, verifica', C4), ('Malware', 'programa dañino → actualiza, no instales lo dudoso', C5),
            ('Contraseña débil', 'adivinable → larga, única y con gestor', C3), ('Wifi abierta', 'pueden espiar → evita datos sensibles', C2),
            ('Dispositivo IoT', 'clave de fábrica → cámbiala y actualiza', AC), ('Pérdida de datos', 'avería o secuestro → copias de seguridad', C6)]
    f2 = tabla(rows, x2=140, size=12, label='Amenazas y defensas')
    return [('Internet de las cosas', f1, 'Un sistema IoT capta datos del mundo físico, los envía por una red y permite consultarlos o actuar a distancia.'),
            ('Ciberseguridad básica', f2, 'La mayoría de los ataques aprovechan descuidos humanos, no fallos técnicos sofisticados.')]


T = dict(
    n=10, id='iot', titulo='Internet de las cosas, datos y ciberseguridad', bloque='Sistemas informáticos', saberes=['E2'],
    objetivo='Describir la arquitectura de un sistema de internet de las cosas, calcular volúmenes de datos y velocidades de transmisión, conocer cómo se almacenan y analizan los datos y aplicar medidas básicas de ciberseguridad y protección de la privacidad.',
    flash=[
        'IoT: sensores + controlador + red + servidor + aplicación.',
        '1 byte = 8 bits; 1 kB = 1000 B (1 KiB = 1024 B). Velocidad de red en bits por segundo.',
        'Tiempo de transmisión = tamaño (bits) / velocidad (bit/s).',
        'Contraseña: entropía ≈ longitud · log₂(número de símbolos posibles) bits.',
        'Defensas: actualizar, contraseñas largas y únicas, doble factor, copias de seguridad, desconfiar de mensajes urgentes.',
    ],
    cero=[
        'Cada vez más objetos están conectados a internet: relojes, enchufes, coches, farolas.',
        'Recogen datos que pueden ayudar mucho, pero también se pueden usar mal.',
        'La ciberseguridad es el conjunto de hábitos y técnicas para proteger dispositivos y datos.',
    ],
    fondo=[
        ('Arquitectura del IoT', r'''<p>Un sistema de <b>internet de las cosas</b> tiene cinco piezas: <b>sensores</b> que miden magnitudes físicas, un <b>controlador</b> (un microcontrolador o un ordenador pequeño) que lee los datos y a veces actúa, una <b>red</b> que los transmite (wifi y Bluetooth para distancias cortas; LoRa o redes móviles para sensores lejanos con poca batería), un <b>servidor</b> o «nube» que los almacena y procesa, y una <b>aplicación</b> donde las personas los consultan o reciben alertas. Ejemplos: riego que se activa según la humedad del suelo (muy útil en la agricultura del Campo de Cartagena), contadores eléctricos que envían la lectura, boyas que miden la temperatura del agua del mar, estaciones de calidad del aire.</p>'''),
        ('Datos: medir, transmitir y analizar', r'''<p>La información se representa en <b>bits</b>; 8 bits forman un <b>byte</b>. En almacenamiento, 1 kB = 1000 bytes (y 1 KiB = 1024 bytes). Las <b>velocidades de red</b> se dan en bits por segundo (Mbit/s), por eso una conexión de 100 Mbit/s descarga como mucho 12,5 MB por segundo. Un sensor que manda 20 bytes cada minuto genera unos 28,8 kB al día; mil sensores, 28,8 MB. Los datos se guardan en <b>bases de datos</b>, se limpian (quitar errores y lecturas imposibles), se <b>visualizan</b> en gráficas y se analizan para encontrar patrones; la <b>inteligencia artificial</b> aprende de grandes cantidades de datos para predecir o clasificar.</p>
<div class="box trap"><b>Cuidado</b> Mb (megabit) no es MB (megabyte): hay un factor 8 entre ellos.</div>'''),
        ('Ciberseguridad', r'''<p>Las amenazas más comunes son el <b>phishing</b> (mensajes que se hacen pasar por un banco, una tienda o un profesor para robar contraseñas), el <b>malware</b> (virus, troyanos, ransomware que cifra los archivos y pide un rescate) y el acceso a cuentas con <b>contraseñas débiles</b> o repetidas. Medidas básicas: mantener el sistema y las aplicaciones actualizados, usar contraseñas largas y distintas en cada servicio (mejor con un gestor de contraseñas), activar la <b>verificación en dos pasos</b>, hacer <b>copias de seguridad</b>, desconfiar de mensajes urgentes y no conectar desde wifis abiertas a servicios sensibles. En los dispositivos IoT hay que cambiar la contraseña de fábrica: muchos ataques usan cámaras y routers con la clave original.</p>'''),
        ('Privacidad y uso responsable', r'''<p>Los datos personales (nombre, ubicación, imágenes, hábitos) están protegidos por el <b>Reglamento General de Protección de Datos</b> europeo: hace falta consentimiento y una finalidad clara, y en España la edad para consentir por uno mismo el tratamiento de datos en servicios digitales es 14 años. Un buen diseño tecnológico recoge solo los datos necesarios (<b>minimización</b>), los protege con cifrado y los borra cuando ya no sirven. Antes de instalar una aplicación o conectar un aparato, mira qué permisos pide y si los necesita de verdad.</p>'''),
    ],
    reel='tec1-t10-iot', sim=('clave', 'Fuerza de una contraseña', 'Elige la longitud y los tipos de caracteres (sin escribir ninguna contraseña real): calcula la entropía y cuánto tardaría un ataque de fuerza bruta.'),
    ejemplos=[
        dict(t='Volumen de datos', enun=r'''<p>Una estación de calidad del aire mide 5 magnitudes cada 10 segundos y guarda cada medida en 4 bytes, más 8 bytes de fecha y hora por lectura. ¿Cuántos datos genera al día y al año?</p>''',
             sol=r'''<p>Por lectura: 5 · 4 + 8 = 28 bytes. Lecturas al día: 86 400 / 10 = 8640. Al día: 8640 · 28 = 241 920 bytes ≈ <b>242 kB</b>. Al año: ≈ 242 kB · 365 ≈ <b>88 MB</b>.</p>'''),
        dict(t='Tiempo de transmisión', enun=r'''<p>¿Cuánto se tarda en subir un vídeo de 450 MB con una conexión de subida de 30 Mbit/s (suponiendo que se aprovecha entera)?</p>''',
             sol=r'''<p>450 MB = 450 · 8 = 3600 Mbit. t = 3600 / 30 = <b>120 s</b> = 2 minutos. En la práctica algo más, porque la red nunca rinde al 100 %.</p>'''),
        dict(t='Entropía de una contraseña', enun=r'''<p>Compara una contraseña de 8 caracteres con minúsculas, mayúsculas y cifras (62 símbolos) con una frase de 4 palabras elegidas al azar de una lista de 7776 palabras.</p>''',
             sol=r'''<p>8 caracteres: 8 · log₂ 62 ≈ 8 · 5,95 = <b>47,6 bits</b>. Frase: 4 · log₂ 7776 ≈ 4 · 12,9 = <b>51,7 bits</b>, y es más fácil de recordar. Con 5 palabras se llega a unos 64,6 bits. La longitud pesa más que la complejidad.</p>'''),
    ],
    test=[
        dict(q='Una conexión de 80 Mbit/s descarga como máximo…', o=[
            ('10 MB por segundo', True, '80 / 8.'),
            ('80 MB por segundo', False, 'Bits no son bytes.'),
            ('640 MB por segundo', False, 'Has multiplicado.'),
            ('1 MB por segundo', False, 'No.')]),
        dict(q='Un correo «de tu banco» con prisa y un enlace para «verificar tu cuenta» es probablemente…', o=[
            ('Phishing', True, 'No pinches: entra tú en la web oficial.'),
            ('Un aviso legítimo', False, 'Los bancos no piden claves por correo.'),
            ('Ransomware', False, 'Eso cifra archivos.'),
            ('Una actualización', False, 'No.')]),
        dict(q='¿Qué aumenta más la seguridad de una contraseña?', o=[
            ('Hacerla más larga', True, 'Cada carácter multiplica las combinaciones.'),
            ('Cambiar una letra por un número parecido', False, 'Los ataques ya lo prueban.'),
            ('Usar tu fecha de nacimiento', False, 'Es fácil de adivinar.'),
            ('Usar la misma en todas partes', False, 'Si se filtra una, caen todas.')]),
        dict(q='En un sistema IoT, el microcontrolador…', o=[
            ('Lee los sensores y decide o envía', True, 'Es el cerebro local.'),
            ('Es la red de comunicación', False, 'No.'),
            ('Es la base de datos', False, 'Eso está en el servidor.'),
            ('Solo sirve para pantallas', False, 'No.')]),
    ],
    trucos=['Pasa todo a bits o todo a bytes antes de dividir.', 'Un día tiene 86 400 s; un año, unos 31,5 millones.', 'Para estimar una contraseña: longitud × bits por carácter (cifras 3,3; minúsculas 4,7; 62 símbolos 5,95).'],
    errores=['Confundir Mbit/s con MB/s.', 'Creer que una contraseña corta con símbolos raros es mejor que una frase larga.', 'Dejar la contraseña de fábrica de un dispositivo conectado.'],
    videos=[('XxUGocjv8C4', 'Qué es el internet de las cosas', 'Explainerstv')],
    mas=r'''<p>La web del <a href="https://www.incibe.es/menores" rel="noopener" target="_blank">INCIBE</a> (Instituto Nacional de Ciberseguridad) tiene guías para jóvenes y una línea de ayuda gratuita, el 017, para consultas sobre seguridad en internet.</p>''',
)
