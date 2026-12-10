from ej import *

E = {
    1: [
        orden('Ordena las fases del proyecto técnico.', ['Necesidad', 'Investigación', 'Diseño', 'Planificación', 'Construcción', 'Evaluación'], ['Se planifica antes de construir.'], ['Necesidad → investigación → diseño → planificación → construcción → evaluación.']),
        opc('Si se retrasa una tarea del camino crítico…', ['se retrasa todo el proyecto', 'no pasa nada si tiene holgura', 'se adelanta el final'], 0, ['El camino crítico no tiene holgura.'], ['Se retrasa el proyecto entero.']),
        num('Coste de 80 € y margen del 25 % sobre el coste. Precio de venta.', 100, ['Precio = coste · 1,25.'], ['80 · 1,25 = 100 €.'], u='€'),
    ],
    2: [
        num('Una pieza mide 5 cm en un plano a escala 1:20. Medida real (cm).', 100, ['Real = dibujo · 20.'], ['5 · 20 = 100 cm.'], u='cm'),
        rel('Sistema europeo: ¿dónde va cada vista respecto del alzado?', [('planta', 'debajo'), ('perfil izquierdo', 'a la derecha')], ['Al contrario que el americano.'], ['Planta debajo; perfil izquierdo a la derecha.']),
        rel('Une cada documento gráfico.', [('boceto', 'a mano alzada, rápido, para pensar'), ('croquis', 'a mano alzada, proporcionado y acotado'), ('plano', 'a escala y con instrumentos o CAD')], ['El croquis ya lleva cotas.'], ['Boceto, croquis y plano.']),
    ],
    3: [
        num('Fuerza de 5 000 N sobre 25 mm². Tensión (MPa).', 200, ['σ = F/S; MPa = N/mm².'], ['5 000 / 25 = 200 MPa.'], u='MPa'),
        num('σ = 200 MPa produce ε = 0,001 en zona elástica. Módulo de Young (MPa).', 200000, ['E = σ/ε.'], ['200 / 0,001 = 200 000 MPa.'], u='MPa'),
        rel('Une cada propiedad.', [('dureza', 'resistencia a ser rayado o penetrado'), ('tenacidad', 'energía absorbida antes de romper'), ('límite elástico', 'tensión a partir de la cual la deformación es permanente')], ['Charpy mide tenacidad.'], ['Dureza, tenacidad y límite elástico.']),
    ],
    4: [
        rel('¿Qué técnica es?', [('extruir', 'conformado'), ('tornear', 'mecanizado'), ('impresión 3D', 'fabricación aditiva'), ('forjar', 'conformado')], ['Mecanizar quita material.'], ['Extruir y forjar: conformado; tornear: mecanizado; 3D: aditiva.']),
        rel('¿Unión fija o desmontable?', [('soldadura', 'fija'), ('tornillo y tuerca', 'desmontable'), ('remache', 'fija'), ('chaveta', 'desmontable')], ['¿Se puede separar sin romper?'], ['Soldadura y remache fijas; tornillo y chaveta desmontables.']),
        orden('Ordena el ciclo de vida de un producto.', ['Materia prima', 'Fabricación', 'Uso', 'Fin de vida'], ['Del recurso al residuo.'], ['Materia prima → fabricación → uso → fin de vida.']),
    ],
    5: [
        num('Palanca: resistencia de 300 N a 0,2 m del fulcro. Fuerza necesaria a 0,6 m.', 100, ['F · BF = R · BR.'], ['300 · 0,2 / 0,6 = 100 N.'], u='N'),
        num('Engranajes: motriz z₁ = 20 a 1 500 rpm, conducido z₂ = 60. Velocidad del conducido.', 500, ['n₂ = n₁ · z₁/z₂.'], ['1 500 · 20/60 = 500 rpm.'], u='rpm'),
        num('Tren compuesto 20/40 y 15/45. El motor gira a 1 200 rpm. Velocidad de salida.', 200, ['i = (20·15)/(40·45).'], ['i = 300/1 800 = 1/6.', '1 200/6 = 200 rpm.'], u='rpm'),
    ],
    6: [
        num('Piñón de 20 dientes con paso de 3 mm sobre una cremallera. Avance por vuelta (mm).', 60, ['Avance = z · paso.'], ['20 · 3 = 60 mm.'], u='mm'),
        num('Biela-manivela con manivela de radio 5 cm. Carrera (cm).', 10, ['Carrera = 2r.'], ['10 cm.'], u='cm'),
        num('Tornillo de paso 1,5 mm y dos entradas. Avance por vuelta (mm).', 3, ['Paso × entradas.'], ['1,5 · 2 = 3 mm.'], u='mm'),
    ],
    7: [
        num('Resistencias de 6 Ω y 3 Ω en paralelo.', 2, ['R₁R₂/(R₁ + R₂).'], ['18/9 = 2 Ω.'], u='Ω'),
        num('10 Ω y 20 Ω en serie con una pila de 12 V. Intensidad.', 0.4, ['R total = 30 Ω.'], ['12/30 = 0,4 A.'], tol=0.001, u='A'),
        num('Una resistencia de 52,9 Ω a 230 V. Potencia (W).', 1000, ['P = V²/R.'], ['52 900 / 52,9 = 1 000 W.'], tol=1, u='W'),
    ],
    8: [
        num('LED de 2 V y 20 mA con fuente de 9 V. Resistencia de protección (Ω).', 350, ['R = (V_f − V_LED)/I.'], ['(9 − 2)/0,02 = 350 Ω.'], u='Ω'),
        num('Transistor con β = 100 e Ib = 0,1 mA. Ic (mA).', 10, ['Ic = β · Ib.'], ['100 · 0,1 = 10 mA.'], u='mA'),
        num('Motor CC a 24 V, I = 5 A, Ri = 0,4 Ω. Fuerza contraelectromotriz (V).', 22, ['V = E\' + Ri·I.'], ['24 − 0,4 · 5 = 22 V.'], u='V'),
    ],
    9: [
        num('¿Qué vale x al final? <code>x = 3; for i in range(4): x = x + i</code>', 9, ['range(4) da 0, 1, 2, 3.'], ['3 + 0 + 1 + 2 + 3 = 9.']),
        rel('Tipo de dato.', [('17', 'entero'), ('3.14', 'real (float)'), ('"hola"', 'texto (cadena)'), ('True', 'booleano')], ['True/False: lógico.'], ['Entero, real, cadena y booleano.']),
        opc('Para repetir mientras se cumpla una condición usas…', ['while', 'if', 'def'], 0, ['Bucle condicional.'], ['while.']),
    ],
    10: [
        num('Descargar 100 MB a 100 Mbit/s. Tiempo (s).', 8, ['1 byte = 8 bits.'], ['100 MB = 800 Mbit.', '800/100 = 8 s.'], u='s'),
        num('Entropía de una contraseña de 8 letras minúsculas (26 símbolos), en bits.', 37.6, ['Longitud · log₂(26).'], ['log₂ 26 ≈ 4,70.', '8 · 4,70 ≈ 37,6 bits.'], tol=0.2, u='bits'),
        vf('Buenas prácticas de ciberseguridad:', [('doble factor de autenticación', True), ('copias de seguridad', True), ('la misma contraseña en todas partes', False), ('desconfiar de mensajes urgentes', True)], ['Phishing.'], ['Doble factor, copias, contraseñas únicas y desconfianza.']),
    ],
    11: [
        orden('Ordena los bloques de un lazo cerrado.', ['Consigna', 'Comparador', 'Controlador', 'Actuador', 'Proceso'], ['El sensor vuelve al comparador.'], ['Consigna → comparador → controlador → actuador → proceso (sensor realimenta).']),
        opc('Un termostato con histéresis enciende a 19 °C y apaga a 21 °C. A 20 °C subiendo, la calefacción…', ['sigue encendida', 'se apaga', 'se enciende y apaga sin parar'], 0, ['Solo apaga al llegar a 21 °C.'], ['Sigue encendida hasta 21 °C.']),
        rel('¿Entrada o salida del microcontrolador?', [('pulsador', 'entrada digital'), ('sensor de luz (LDR)', 'entrada analógica'), ('motor con velocidad regulable', 'salida PWM')], ['PWM regula potencia.'], ['Pulsador digital, LDR analógica, motor PWM.']),
    ],
    12: [
        num('Un aparato de 2 kW funciona 3 h a 0,20 €/kWh. Coste (€).', 1.2, ['E = P · t.'], ['6 kWh · 0,20 = 1,20 €.'], tol=0.01, u='€'),
        num('Un motor recibe 100 J y da 25 J útiles. Rendimiento (%).', 25, ['Útil/consumida.'], ['25 %.'], u='%'),
        opc('La electricidad se transporta a alta tensión para…', ['reducir la intensidad y las pérdidas (P = I²R)', 'que llegue más rápido', 'que sea más segura en casa'], 0, ['Misma potencia, menos corriente.'], ['Menos intensidad, menos pérdidas.']),
    ],
}
