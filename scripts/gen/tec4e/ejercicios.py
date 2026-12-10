from ej import *

E = {
    1: [
        orden('Ordena las fases del proceso tecnológico.', ['Problema', 'Investigación', 'Diseño', 'Planificación y fabricación', 'Evaluación'], ['Primero se define el problema.'], ['Problema → investigación → diseño → fabricación → evaluación.']),
        opc('En un diagrama de Gantt, las tareas que si se retrasan retrasan todo forman…', ['el camino crítico', 'la memoria técnica', 'el presupuesto'], 0, ['Sin holgura.'], ['El camino crítico.']),
        opc('Que el proceso sea iterativo significa que…', ['se prueba, se mejora y se vuelve a probar', 'se hace una sola vez', 'no se evalúa'], 0, ['Itera = repetir.'], ['Ciclos de prueba y mejora.']),
    ],
    2: [
        num('A escala <b>1:50</b>, una pared de <b>4 m</b> mide en el plano… (en cm)', 8, ['4 m = 400 cm; divide entre 50.'], ['400 / 50 = 8 cm.'], u='cm'),
        num('Una pieza de <b>3 mm</b> dibujada a escala <b>5:1</b> mide en el dibujo…', 15, ['5:1 amplía 5 veces.'], ['3 · 5 = 15 mm.'], u='mm'),
        rel('Une cada representación.', [('boceto', 'a mano alzada, rápido'), ('croquis', 'a mano y con medidas'), ('plano', 'con instrumentos o CAD')], ['El croquis lleva cotas.'], ['Boceto, croquis y plano.']),
    ],
    3: [
        orden('Ordena el flujo de impresión 3D.', ['Modelo 3D', 'Archivo STL', 'Laminador', 'G-code', 'Impresora'], ['El laminador corta en capas.'], ['Modelo → STL → laminador → G-code → impresora.']),
        rel('¿Fabricación aditiva o sustractiva?', [('impresión 3D', 'aditiva'), ('fresadora CNC', 'sustractiva'), ('cortadora láser', 'sustractiva')], ['Aditiva: añade capas.'], ['Impresión 3D: aditiva.', 'Fresadora y láser: quitan material.']),
        opc('La tenacidad es la propiedad de…', ['resistir golpes sin romperse', 'rayarse con facilidad', 'conducir el calor'], 0, ['Contrario de frágil.'], ['Resistir golpes.']),
    ],
    4: [
        num('Palanca: resistencia de <b>200 N</b> a <b>0,3 m</b> del apoyo; brazo de potencia <b>1,2 m</b>. ¿Fuerza necesaria?', 50, ['F · BF = R · BR.'], ['F · 1,2 = 200 · 0,3 = 60.', 'F = 60 / 1,2 = 50 N.'], u='N'),
        num('Engranaje motor de <b>20 dientes</b> a <b>300 rpm</b> mueve otro de <b>60 dientes</b>. ¿Velocidad de salida?', 100, ['n₁ · z₁ = n₂ · z₂.'], ['300 · 20 = n₂ · 60.', 'n₂ = 100 rpm.'], u='rpm'),
        rel('Une cada mecanismo con lo que hace.', [('piñón-cremallera', 'giro ↔ movimiento lineal'), ('biela-manivela', 'giro ↔ vaivén'), ('leva', 'giro → subir y bajar un seguidor')], ['El cigüeñal usa biela-manivela.'], ['Piñón-cremallera, biela-manivela y leva.']),
    ],
    5: [
        num('Una resistencia de <b>220 Ω</b> conectada a <b>11 V</b>. ¿Intensidad en amperios?', 0.05, ['I = V / R.'], ['11 / 220 = 0,05 A (50 mA).'], u='A'),
        num('Dos resistencias de <b>100 Ω</b> y <b>300 Ω</b> en <b>paralelo</b>. ¿Resistencia equivalente?', 75, ['R = R₁·R₂/(R₁ + R₂).'], ['30 000 / 400 = 75 Ω.'], u='Ω'),
        num('Un horno de <b>2 000 W</b> funciona <b>1,5 h</b>. ¿Energía consumida en kWh?', 3, ['E = P · t en kW y h.'], ['2 kW · 1,5 h = 3 kWh.'], u='kWh'),
    ],
    6: [
        num('Un LED de <b>2 V</b> y <b>20 mA</b> con una pila de <b>9 V</b>. ¿Resistencia de protección?', 350, ['R = (V fuente − V LED) / I.', '20 mA = 0,02 A.'], ['(9 − 2) / 0,02 = 350 Ω.'], u='Ω'),
        rel('Une cada sensor.', [('LDR', 'luz'), ('termistor', 'temperatura'), ('ultrasonidos', 'distancia'), ('pulsador', 'contacto')], ['LDR = resistencia dependiente de la luz.'], ['LDR: luz.', 'Termistor: temperatura.', 'Ultrasonidos: distancia.', 'Pulsador: contacto.']),
        num('Resistencia con colores <b>marrón (1), negro (0), rojo (×100)</b>. ¿Valor en ohmios?', 1000, ['2 cifras + nº de ceros.'], ['10 y dos ceros: 1 000 Ω.'], u='Ω'),
    ],
    7: [
        rel('Une cada símbolo del diagrama de flujo.', [('óvalo', 'inicio o fin'), ('rectángulo', 'acción'), ('rombo', 'decisión')], ['La decisión tiene dos salidas.'], ['Óvalo, rectángulo y rombo.']),
        num('Traza: <code>x = 1; repetir 4 veces: x = x * 2</code>. ¿Valor final de x?', 16, ['Multiplica por 2 cuatro veces.'], ['1 → 2 → 4 → 8 → 16.']),
        opc('Un bloque «si… entonces… si no…» es un…', ['condicional', 'bucle', 'variable'], 0, ['Elige un camino.'], ['Condicional.']),
    ],
    8: [
        rel('¿Lazo abierto o cerrado?', [('tostadora con temporizador', 'lazo abierto'), ('aire acondicionado con termostato', 'lazo cerrado'), ('lavadora con programa fijo', 'lazo abierto')], ['Cerrado: mide el resultado (realimentación).'], ['Termostato: cerrado.', 'Temporizadores fijos: abierto.']),
        rel('¿Sensor o actuador?', [('motor', 'actuador'), ('LDR', 'sensor'), ('zumbador', 'actuador'), ('termistor', 'sensor')], ['Sensor: entrada.'], ['Motor y zumbador: actuadores.', 'LDR y termistor: sensores.']),
        opc('Una entrada digital puede valer…', ['0 o 1', 'cualquier valor entre 0 y 1023', 'solo 5'], 0, ['Digital: dos estados.'], ['0 o 1.']),
    ],
    9: [
        orden('Ordena el recorrido de un dato IoT.', ['Dispositivo con sensor', 'Red (wifi)', 'Servidor en la nube', 'Aplicación del móvil'], ['Empieza en el sensor.'], ['Dispositivo → red → nube → aplicación.']),
        opc('Regla domótica correcta para ahorrar:', ['SI no hay nadie Y la luz está encendida ENTONCES apagar', 'SI hay luz ENTONCES encender', 'SIEMPRE encender'], 0, ['Condiciones con Y.'], ['La primera combina dos condiciones con Y.']),
        opc('Lo primero al instalar una cámara IoT es…', ['cambiar la contraseña por defecto', 'publicar su dirección', 'no actualizarla'], 0, ['Seguridad.'], ['Cambiar la contraseña por defecto.']),
    ],
    10: [
        num('Pasa <b>1011</b> de binario a decimal.', 11, ['Pesos: 8, 4, 2, 1.'], ['8 + 0 + 2 + 1 = 11.']),
        num('¿Cuántos bits son <b>4 bytes</b>?', 32, ['1 byte = 8 bits.'], ['4 · 8 = 32 bits.'], u='bits'),
        num('Una conexión de <b>80 Mb/s</b>, ¿cuántos MB (megabytes) por segundo descarga como máximo?', 10, ['Divide entre 8.'], ['80 / 8 = 10 MB/s.'], u='MB/s'),
    ],
    11: [
        opc('¿Qué contraseña es más segura?', ['Tr3n-Azul!Murcia_92#x', 'murcia2010', '123456'], 0, ['Larga y variada.'], ['Larga, con símbolos y sin datos obvios.']),
        opc('Un SMS: «Tu paquete está retenido, paga 1,99 € aquí: bit.ly/…» es probablemente…', ['phishing', 'un aviso oficial', 'publicidad legal'], 0, ['Urgencia + enlace + pago.'], ['Phishing: no pulses.']),
        orden('Ante el ciberacoso…', ['No responder', 'Guardar pruebas', 'Contarlo a un adulto'], ['No alimentar al acosador.'], ['No responder, guardar pruebas, contarlo.']),
    ],
    12: [
        num('Una nevera de <b>150 W</b> funciona en total <b>10 h al día</b>. ¿kWh al día?', 1.5, ['E = P · t.'], ['0,15 kW · 10 h = 1,5 kWh.'], u='kWh'),
        vf('¿Es renovable?', [('biomasa', True), ('nuclear', False), ('hidráulica', True), ('gas natural', False)], ['La nuclear usa uranio, que se agota.'], ['Biomasa e hidráulica: renovables.', 'Nuclear y gas: no renovables.']),
        opc('Un móvil roto que no se puede reparar va…', ['al punto limpio (RAEE)', 'a la basura normal', 'al contenedor amarillo'], 0, ['Residuo electrónico.'], ['Punto limpio.']),
    ],
}
