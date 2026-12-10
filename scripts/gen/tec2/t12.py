from svgs import *
from ._fig import tabla


def figs():
    rows = [('Sensores', 'LDR (luz), NTC (temperatura), humedad, ultrasonidos, final de carrera', AC), ('Controlador', 'microcontrolador, autómata programable (PLC), ordenador', C2),
            ('Actuadores', 'motores, servos, relés, electroválvulas, resistencias, LED', C3), ('Comunicación', 'cable, wifi, bluetooth, LoRa: internet de las cosas', C4),
            ('Programación', 'diagramas de flujo, bloques, C, Python, ladder (PLC)', C5), ('Datos e IA', 'registrar, analizar y predecir; aprendizaje automático', C6)]
    f1 = tabla(rows, x2=120, size=12, label='Sistemas automáticos programados')
    rows2 = [('Extracción', 'materias primas y energía', AC), ('Fabricación', 'procesos, residuos, transporte', C2), ('Uso', 'consumo de energía y mantenimiento', C3),
             ('Fin de vida', 'reutilizar, reparar, reciclar, valorizar', C4), ('Ecodiseño', 'menos material, desmontable, duradero', C6)]
    f2 = tabla(rows2, x2=110, size=12, label='Análisis de ciclo de vida')
    return [('Automatización programada', f1, 'Un sistema automático lee sensores, decide con un programa y actúa: el mismo esquema sirve para un robot o un invernadero.'),
            ('Ciclo de vida', f2, 'El impacto ambiental de un producto se evalúa desde la extracción de materias primas hasta su fin de vida.')]


T = dict(
    n=12, id='automatizacion', titulo='Automatización, tecnologías emergentes y sostenibilidad', bloque='Sistemas automáticos', saberes=['F1', 'E1', 'G1', 'A1'],
    objetivo='Diseñar el algoritmo de un sistema automático con sensores y actuadores, conocer los autómatas programables, el internet de las cosas y la inteligencia artificial, y evaluar la eficiencia energética y el ciclo de vida de productos y proyectos.',
    flash=[
        'Sistema automático: sensores → controlador programado → actuadores.',
        'Autómata programable (PLC): controlador industrial robusto, programado en ladder o bloques.',
        'Internet de las cosas (IoT): objetos con sensores conectados que envían datos a la red.',
        'IA: sistemas que aprenden patrones a partir de datos; importan la calidad de los datos y los sesgos.',
        'Ahorro = potencia ahorrada × horas × precio; amortización = inversión / ahorro anual.',
    ],
    cero=[
        'Automatizar es hacer que una máquina actúe sola según lo que mide.',
        'El «cerebro» es un programa: si pasa esto, haz aquello.',
        'Ser sostenible es diseñar pensando en la energía y en qué pasará con el producto al final de su vida.',
    ],
    fondo=[
        ('Sensores, controladores y actuadores', r'''<p>Los <b>sensores</b> convierten una magnitud física en una señal eléctrica: analógicos (LDR, NTC, potenciómetro, sensor de humedad del suelo) o digitales (pulsador, final de carrera, infrarrojos, ultrasonidos). El <b>controlador</b> ejecuta el programa: placas con microcontrolador en prototipos y educación; <b>autómatas programables (PLC)</b> en la industria, resistentes al ruido eléctrico, con entradas y salidas modulares y programados en lenguaje de contactos (ladder), listas de instrucciones o bloques. Los <b>actuadores</b> producen la acción: motores de corriente continua, servomotores y motores paso a paso, relés, electroválvulas, bombas.</p>'''),
        ('Programar un sistema automático', r'''<p>Se describe el funcionamiento con un <b>diagrama de flujo</b> o un pseudocódigo: lectura de sensores, comparaciones con umbrales (con histéresis para evitar que el actuador se encienda y apague continuamente), acciones y repetición en un bucle. Ejemplo de un invernadero: si la temperatura supera 28 °C, abrir ventanas y activar ventiladores; si baja de 24 °C, cerrarlas; si la humedad del suelo es menor del 30 %, regar durante un tiempo; si no hay luz suficiente, encender la iluminación. En la industria, los <b>GRAFCET</b> describen secuencias por etapas y transiciones.</p>'''),
        ('Tecnologías emergentes', r'''<p>El <b>internet de las cosas</b> conecta sensores y actuadores a la red para vigilar y controlar a distancia (riego inteligente, contadores eléctricos, ciudades inteligentes). El <b>big data</b> almacena y analiza grandes cantidades de datos. La <b>inteligencia artificial</b> y el <b>aprendizaje automático</b> entrenan modelos con datos para clasificar o predecir (detección de plagas en cultivos, mantenimiento predictivo de máquinas). Plantean retos éticos: privacidad, sesgos de los datos, seguridad, consumo energético y responsabilidad de las decisiones. La <b>fabricación aditiva</b> (impresión 3D) y la robótica colaborativa completan la llamada industria 4.0.</p>'''),
        ('Sostenibilidad y eficiencia', r'''<p>El <b>análisis de ciclo de vida</b> mide el impacto de un producto desde la extracción hasta el residuo. El <b>ecodiseño</b> reduce material y energía, facilita la reparación y el reciclaje. La <b>eficiencia energética</b> se mide con etiquetas (de A a G) y se calcula comparando consumos: E = P·t; ahorro = ΔP·t·precio; <b>periodo de amortización</b> = inversión/ahorro anual. Las energías renovables, como la fotovoltaica, que en la Región de Murcia aprovecha una de las mayores radiaciones solares de España, reducen las emisiones de CO₂.</p>
<div class="box trap"><b>Cuidado</b> Sin histéresis, un control por umbral único hace que el actuador «tiemble» (se encienda y apague muchas veces seguidas) cuando la medida ronda el umbral.</div>'''),
    ],
    reel='t-t12-automatizacion', sim=('invernadero', 'Invernadero automático', 'Cambia la temperatura, la humedad del suelo y la luz y observa qué decide el programa de control.'),
    ejemplos=[
        dict(t='Ahorro energético', enun=r'''<p>Se sustituye una lámpara halógena de 50 W por un LED de 7 W que da la misma luz. Funciona 5 h al día y la electricidad cuesta 0,15 €/kWh. Calcula el ahorro anual y el periodo de amortización si el LED cuesta 4 €.</p>''',
             sol=r'''<p>Ahorro de potencia: 43 W. Energía ahorrada al año: 43·5·365 = 78 475 Wh = <b>78,5 kWh</b>. Ahorro económico: 78,5·0,15 = <b>11,8 €/año</b>. Amortización: 4/11,8 = 0,34 años ≈ <b>4 meses</b>.</p>'''),
        dict(t='Algoritmo', enun=r'''<p>Escribe el algoritmo de un riego automático con un sensor de humedad del suelo y una electroválvula, que riegue por debajo del 30 % y pare al llegar al 45 %.</p>''',
             sol=r'''<p>Inicio → leer humedad H → si H &lt; 30 %: abrir electroválvula → si H &gt; 45 %: cerrar electroválvula → (entre 30 y 45 % se mantiene el estado anterior: histéresis) → esperar unos segundos → volver a leer. La banda 30-45 % evita aperturas y cierres continuos.</p>'''),
        dict(t='Fotovoltaica', enun=r'''<p>Una instalación fotovoltaica de 3 kWp en Murcia produce del orden de 1600 kWh por kWp al año. Estima la energía anual y el ahorro si la electricidad cuesta 0,15 €/kWh y se autoconsume toda.</p>''',
             sol=r'''<p>E ≈ 3·1600 = <b>4800 kWh/año</b>. Ahorro ≈ 4800·0,15 = <b>720 €/año</b>. Es una estimación: la producción real depende de la orientación, la inclinación, las sombras y la temperatura de los paneles.</p>'''),
    ],
    test=[
        dict(q='Un PLC es…', o=[
            ('Un controlador programable para la industria', True, 'Autómata programable.'),
            ('Un sensor de temperatura', False, 'No.'),
            ('Un actuador neumático', False, 'No.'),
            ('Un tipo de motor', False, 'No.')]),
        dict(q='Una NTC sirve para medir…', o=[
            ('Temperatura', True, 'Su resistencia baja al calentarse.'),
            ('Luz', False, 'LDR.'),
            ('Distancia', False, 'Ultrasonidos.'),
            ('Humedad', False, 'Sensor capacitivo o resistivo.')]),
        dict(q='La histéresis en un control por umbral sirve para…', o=[
            ('Evitar que el actuador se encienda y apague continuamente', True, 'Dos umbrales.'),
            ('Aumentar el consumo', False, 'No.'),
            ('Medir mejor', False, 'No cambia la medida.'),
            ('Programar en ladder', False, 'No.')]),
        dict(q='El periodo de amortización es…', o=[
            ('Inversión / ahorro anual', True, 'En años.'),
            ('Ahorro / inversión', False, 'Al revés.'),
            ('Potencia × tiempo', False, 'Energía.'),
            ('Precio × energía', False, 'Coste.')]),
    ],
    trucos=['Dibuja el diagrama de flujo antes de escribir código.', 'Energía en kWh: potencia en kW por horas.', 'Pon dos umbrales en cualquier control de encendido/apagado.'],
    errores=['Mezclar W y kW en el cálculo de energía.', 'Olvidar el bucle en el algoritmo.', 'Confundir sensor y actuador.'],
    videos=[('DMImAtSwGzg', 'Introducción a la Industria 4.0', 'Suiler Altamirano - Control +')],
    mas=r'''<p>Consulta la etiqueta energética y consejos de ahorro en la web del <a href="https://www.idae.es/" rel="noopener" target="_blank">IDAE</a>. Para practicar la programación por bloques sin instalar nada puedes usar el simulador de esta página.</p>''',
)
