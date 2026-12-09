"""Páginas fijas de la guía de Matemáticas (2.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Enteros y divisibilidad', '01', ['Signos: (+)(−) = − · (−)(−) = +', 'm.c.m.: comunes y no comunes al mayor exponente · m.c.d.: comunes al menor']),
    ('Racionales', '02', ['a/b + c/d: común denominador · ×: en línea · ÷: en cruz', 'Generatriz: 0,(ab) = ab/99 · 0,a(b) = (ab − a)/90']),
    ('Potencias', '03', ['aᵐ·aⁿ = aᵐ⁺ⁿ · a⁻ⁿ = 1/aⁿ · a⁰ = 1', 'Notación científica a·10ⁿ, 1 ≤ a < 10']),
    ('Proporcionalidad', '04', ['Directa: y/x = k · inversa: x·y = k', 'Porcentaje: parte = total · p/100 · índice 1 ± p/100']),
    ('Álgebra', '05', ['Monomios semejantes: misma parte literal', '(a ± b)² = a² ± 2ab + b² · (a + b)(a − b) = a² − b²']),
    ('Ecuaciones', '06', ['1.er grado: paréntesis, m.c.m., despejar', 'x = (−b ± √(b² − 4ac)) / 2a · Δ decide']),
    ('Sistemas', '07', ['Sustitución, igualación, reducción, gráfico', 'Secantes 1 · paralelas 0 · coincidentes ∞']),
    ('Funciones', '08', ['y = mx: proporcional · y = mx + n: afín', 'm = Δy/Δx: pendiente · n: corte con el eje Y']),
    ('Geometría plana', '09', ['c² = a² + b² · Tales: a/a′ = b/b′', 'Trapecio (B + b)h/2 · polígono P·a/2 · círculo πr²']),
    ('Cuerpos', '10', ['Prisma, cilindro: A_base·h · pirámide, cono: /3', 'Esfera 4/3πr³ · 1 dm³ = 1 L']),
    ('Estadística', '11', ['x̄ = Σxᵢfᵢ/N · mediana · moda', 'Rango · desviación típica']),
    ('Probabilidad', '12', ['Laplace: favorables/posibles · P(Ā) = 1 − P(A)', 'Árboles: multiplicar por las ramas']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para las Matemáticas de 2.º de ESO: enteros y divisibilidad, fracciones, potencias, proporcionalidad, álgebra, ecuaciones, funciones, geometría plana, cuerpos geométricos, estadística y probabilidad.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
