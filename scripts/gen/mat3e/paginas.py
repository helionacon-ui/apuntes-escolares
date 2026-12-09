"""Páginas fijas de la guía de Matemáticas (3.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Racionales', '01', ['a/b + c/d: común denominador · ×: en línea · ÷: en cruz', 'Generatriz: 0,(ab) = ab/99 · 0,a(b) = (ab − a)/90']),
    ('Potencias', '02', ['aᵐ·aⁿ = aᵐ⁺ⁿ · a⁻ⁿ = 1/aⁿ · a⁰ = 1', 'Notación científica a·10ⁿ, 1 ≤ a < 10']),
    ('Polinomios', '03', ['(a ± b)² = a² ± 2ab + b² · (a + b)(a − b) = a² − b²', 'Ruffini · resto entre (x − a) = P(a)']),
    ('Ecuaciones', '04', ['1.er grado: paréntesis, m.c.m., despejar', 'x = (−b ± √(b² − 4ac)) / 2a · Δ decide']),
    ('Sistemas', '05', ['Sustitución, igualación, reducción, gráfico', 'Secantes 1 · paralelas 0 · coincidentes ∞']),
    ('Progresiones', '06', ['aₙ = a₁ + (n − 1)d · Sₙ = (a₁ + aₙ)n/2', 'aₙ = a₁·rⁿ⁻¹ · Sₙ = a₁(rⁿ − 1)/(r − 1)']),
    ('Funciones', '07', ['y = mx + n · parábola xᵥ = −b/2a · y = k/x', 'TVM = [f(b) − f(a)] / (b − a)']),
    ('Porcentajes', '08', ['Índice 1 ± r/100 · encadenados: multiplicar', 'I = C·r·t/100']),
    ('Geometría plana', '09', ['c² = a² + b² · Tales: a/a′ = b/b′', 'Trapecio (B + b)h/2 · polígono P·a/2 · círculo πr²']),
    ('Cuerpos', '10', ['Prisma, cilindro: A_base·h · pirámide, cono: /3', 'Esfera 4/3πr³ · 1 dm³ = 1 L']),
    ('Estadística', '11', ['x̄ = Σxᵢfᵢ/N · mediana · moda · cuartiles', 'σ = √(Σfᵢxᵢ²/N − x̄²) · CV = σ/x̄']),
    ('Probabilidad', '12', ['Laplace: favorables/posibles · P(Ā) = 1 − P(A)', 'Árboles: multiplicar por las ramas']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para las Matemáticas de 3.º de ESO: fracciones, potencias, álgebra, progresiones, funciones, porcentajes, geometría plana, cuerpos geométricos, estadística y probabilidad.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
