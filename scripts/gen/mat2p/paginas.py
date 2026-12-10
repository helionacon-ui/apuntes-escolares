"""Páginas fijas de la guía de Matemáticas (2.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Números', '01', ['10 unidades = 1 decena', '10 decenas = 1 centena']),
    ('Comparar', '02', ['> mayor · < menor · = igual', 'Pares: 0, 2, 4, 6, 8']),
    ('Suma', '03', ['Amigos del 10', 'Si pasa de 9, me llevo una']),
    ('Resta', '04', ['Grande arriba', 'Prueba: diferencia + sustraendo']),
    ('Multiplicar', '05', ['3 × 2 = 2 + 2 + 2', 'Tablas del 2, 3, 4, 5 y 10']),
    ('Repartir', '06', ['Doble = × 2 · mitad = entre 2', 'Lo que sobra es el resto']),
    ('Dinero', '07', ['1 € = 100 céntimos', 'Cambio = pago − precio']),
    ('Medida', '08', ['Metro, kilo, litro', '1 m = 100 cm']),
    ('Tiempo', '09', ['Corta: hora · larga: minutos', '7 días · 12 meses']),
    ('Posición', '10', ['Encima/debajo · delante/detrás', 'Rectas, curvas, quebradas']),
    ('Figuras', '11', ['Triángulo 3 lados · cuadrado 4', 'Cubo, esfera, cilindro, cono']),
    ('Datos', '12', ['Pregunta, cuenta, dibuja', 'Seguro, posible, imposible']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para las Matemáticas de 2.º de Primaria: números hasta el 999, suma, resta, primeras tablas, repartir, dinero, medida, reloj, figuras y datos, explicado con lectura fácil para leer también en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
