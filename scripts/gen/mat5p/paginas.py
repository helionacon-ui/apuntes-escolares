"""Páginas fijas de la guía de Matemáticas (5.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Números grandes', '01', ['Grupos de tres cifras: millones · millares · unidades', 'Redondear: 5 o más, sube · romanos I V X L C D M']),
    ('Operaciones', '02', ['Orden: ( ) → potencias → × ÷ → + −', '5² = 25 · 2³ = 8 · □ × 6 = 42 → □ = 7']),
    ('Múltiplos y divisores', '03', ['Criterios: 2 par · 3 suma de cifras · 5 acaba en 0 o 5', 'Primo: solo 1 y él mismo · el 1 no es primo']),
    ('Fracciones', '04', ['Equivalentes: × o : arriba y abajo por el mismo número', '3/4 de 20 = 20 : 4 × 3 = 15']),
    ('Decimales', '05', ['Coma debajo de coma · × 10 → coma a la derecha', '0,7 = 0,70 > 0,65']),
    ('Porcentajes', '06', ['p % de C = C × p : 100 · 50 % = mitad · 25 % = cuarta parte', 'Regla de tres: primero una unidad · escala 1:100']),
    ('Medida', '07', ['km hm dam m dm cm mm: × 10 al bajar', 'Superficie: × 100 · 1 ha = 10 000 m²']),
    ('Tiempo y ángulos', '08', ['1 h = 60 min = 3 600 s', 'Agudo < 90° · recto 90° · obtuso · llano 180°']),
    ('Polígonos', '09', ['Perímetro = suma de lados', 'Circunferencia ≈ 3,14 × diámetro · d = 2r']),
    ('Áreas', '10', ['Rectángulo b × h · triángulo b × h : 2', 'Rombo D × d : 2 · círculo 3,14 × r × r']),
    ('Cuerpos y coordenadas', '11', ['Volumen caja = largo × ancho × alto · 1 dm³ = 1 L', '(x, y): primero derecha, luego arriba']),
    ('Datos y azar', '12', ['Media = suma : n · moda · mediana · rango', 'Probabilidad = favorables / posibles']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para las Matemáticas de 5.º de Primaria: números grandes, fracciones, decimales y porcentajes, medida, geometría y datos, explicado con lectura fácil para leer también en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
