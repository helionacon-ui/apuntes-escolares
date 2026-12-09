"""Páginas fijas de la guía de Matemáticas (4.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Números reales', '01', ['ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ · irracionales: decimales infinitos no periódicos', '[a, b): a ≤ x < b · notación científica a·10ⁿ, 1 ≤ |a| < 10']),
    ('Potencias y logaritmos', '02', ['a⁻ⁿ = 1/aⁿ · a^(m/n) = ⁿ√aᵐ · racionalizar con el conjugado', 'logₐ x = y ⇔ aʸ = x · log(xy) = log x + log y · log xⁿ = n log x']),
    ('Polinomios', '03', ['Teorema del resto: resto entre (x − a) = P(a)', '(a ± b)² = a² ± 2ab + b² · (a + b)(a − b) = a² − b²']),
    ('Ecuaciones', '04', ['x = (−b ± √(b² − 4ac)) / 2a · Δ decide el número de soluciones', 'Bicuadradas: t = x² · irracionales: comprobar']),
    ('Sistemas', '05', ['Sustitución, igualación, reducción, gráfico', 'Secantes 1 · paralelas 0 · coincidentes ∞']),
    ('Inecuaciones', '06', ['× o ÷ por negativo: se invierte el sentido', '2.º grado: raíces, tramos y signo · solución en intervalos']),
    ('Funciones', '07', ['y = mx + n · parábola xᵥ = −b/2a · y = k/x · y = aˣ', 'TVM = [f(b) − f(a)] / (b − a)']),
    ('Porcentajes', '08', ['Índice 1 ± r/100 · encadenados: multiplicar', 'I = C·r·t/100 · Cf = C(1 + r/100)ᵗ']),
    ('Trigonometría', '09', ['sen = op/hip · cos = cont/hip · tg = op/cont', 'sen² + cos² = 1 · semejanza: áreas k², volúmenes k³']),
    ('Analítica', '10', ['AB = B − A · |v| = √(v₁² + v₂²) · punto medio', 'y − y₀ = m(x − x₀) · paralelas m = m′ · perpendiculares m·m′ = −1']),
    ('Estadística', '11', ['x̄ = Σxᵢfᵢ/N · mediana · moda · cuartiles', 'σ = √(Σfᵢxᵢ²/N − x̄²) · CV = σ/x̄']),
    ('Probabilidad', '12', ['Laplace: favorables/posibles · P(Ā) = 1 − P(A)', 'n! · Vₘ,ₙ = m(m−1)… · Cₘ,ₙ = Vₘ,ₙ/n!']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para las Matemáticas de 4.º de ESO (opciones A y B): números reales, potencias y logaritmos, álgebra, funciones, porcentajes, trigonometría, geometría analítica, estadística y probabilidad.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
