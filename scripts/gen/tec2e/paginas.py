"""Páginas fijas de la guía de Tecnología y Digitalización (2.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Proyecto', '01', ['Problema → investigar → diseñar → fabricar → evaluar', 'Gantt: tareas × tiempo · camino crítico = sin holgura']),
    ('Expresión gráfica', '02', ['Escala = dibujo : realidad · cotas = medida real (mm)', 'Europeo: planta debajo del alzado, perfil izquierdo a la derecha']),
    ('Materiales', '03', ['Dureza (rayado) · tenacidad (golpes) · elasticidad', 'Aditiva (3D) / sustractiva (CNC) · STL → laminador → G-code']),
    ('Mecanismos', '04', ['Palanca F · BF = R · BR', 'n₁ · d₁ = n₂ · d₂ · n₁ · z₁ = n₂ · z₂ · i < 1 reductor']),
    ('Electricidad', '05', ['V = I · R · P = V · I · E = P · t (kWh)', 'Serie: R suma, misma I · paralelo: misma V, R = R₁R₂/(R₁+R₂)']),
    ('Electrónica', '06', ['Colores: 2 cifras + nº de ceros + tolerancia', 'LED: R = (V − V_LED) / I · LDR baja con luz']),
    ('Programación', '07', ['Variable · condicional · bucle · función', 'Rombo = decisión · traza para depurar · = asigna, == compara']),
    ('Control', '08', ['Sensor → controlador → actuador', 'Lazo cerrado = realimentación · histéresis evita conmutar sin parar']),
    ('IoT y domótica', '09', ['Dispositivo + red + nube + app', 'SI … Y … ENTONCES … · cambia la contraseña de fábrica']),
    ('Datos y redes', '10', ['1 byte = 8 bits · 128 64 32 16 8 4 2 1', 'MB × 8 = Mb · router, IP, DNS']),
    ('Seguridad', '11', ['Contraseña larga y única · doble factor · actualizar', 'Phishing: urgencia + enlace · ciberacoso: pruebas y adulto']),
    ('Sostenibilidad', '12', ['Renovables: solar, eólica, hidráulica, biomasa', 'Reducir, reutilizar, reparar, reciclar · RAEE al punto limpio']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Tecnología y Digitalización de 2.º de ESO desde cero: proyecto, dibujo técnico, fabricación digital, mecanismos, electricidad y electrónica, programación, robótica, internet de las cosas, redes, seguridad digital y sostenibilidad.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
