"""Páginas fijas de la guía de Matemáticas (3.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Números', '01', ['Seis cifras: CM DM UM C D U', 'Redondear: 5 o más, sube']),
    ('Sumar y restar', '02', ['Columnas · llevadas', 'Prueba: diferencia + sustraendo = minuendo']),
    ('Multiplicar', '03', ['Factor × factor = producto', '× 10 un cero · × 100 dos ceros']),
    ('Dividir', '04', ['Dividendo : divisor = cociente + resto', 'Prueba: divisor × cociente + resto']),
    ('Fracciones', '05', ['Numerador / denominador', 'Fracción de un número: : abajo, × arriba']),
    ('Dinero', '06', ['1 € = 100 céntimos', 'Comas en columna']),
    ('Medida', '07', ['1 m = 100 cm · 1 km = 1 000 m', '1 kg = 1 000 g · 1 L = 1 000 ml']),
    ('Tiempo', '08', ['1 h = 60 min · 1 día = 24 h', '13:00 en adelante, resta 12']),
    ('Ángulos', '09', ['Paralelas, secantes, perpendiculares', 'Recto 90°, agudo, obtuso, llano 180°']),
    ('Polígonos', '10', ['Triángulo, cuadrilátero, pentágono, hexágono', 'Diámetro = 2 × radio']),
    ('Perímetro', '11', ['Perímetro = suma de lados', 'Área en cuadraditos · cuerpos']),
    ('Datos', '12', ['Tabla · barras · moda', 'Seguro, posible, imposible']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para las Matemáticas de 3.º de Primaria: números de seis cifras, las cuatro operaciones, fracciones, dinero, medida, geometría y datos, explicado con lectura fácil para leer también en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
