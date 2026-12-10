from ej import *

E = {
    1: [
        opc('Si A es 2 × 3 y B es 3 × 4, el producto AB…', ['existe y es 2 × 4', 'existe y es 3 × 3', 'no existe'], 0, ['Columnas de A = filas de B.', 'El resultado tiene las filas de A y las columnas de B.'], ['3 = 3: existe.', 'Tamaño: 2 × 4.']),
        num('A = (1 2; 3 4), B = (2 0; 1 3). Calcula el elemento (AB)₁₁.', 4, ['Fila 1 de A por columna 1 de B.'], ['1·2 + 2·1 = 4.']),
        opc('En general, para matrices cuadradas A y B…', ['AB ≠ BA', 'AB = BA siempre', 'AB = 0'], 0, ['Prueba con un ejemplo 2 × 2.'], ['El producto de matrices no es conmutativo.']),
    ],
    2: [
        num('Calcula el determinante de (3 1; 2 4).', 10, ['ad − bc.'], ['3·4 − 1·2 = 12 − 2 = 10.']),
        num('A es 3 × 3 con |A| = 5. ¿Cuánto vale |2A|?', 40, ['|kA| = kⁿ|A| con n = 3.'], ['2³ · 5 = 8 · 5 = 40.']),
        num('Rango de la matriz (1 2; 2 4).', 1, ['¿Es nulo el determinante?', 'La segunda fila es el doble de la primera.'], ['|A| = 4 − 4 = 0, pero hay elementos no nulos.', 'Rango 1.']),
    ],
    3: [
        opc('rg A = 2 y rg A* = 3. El sistema es…', ['incompatible', 'compatible determinado', 'compatible indeterminado'], 0, ['Teorema de Rouché.'], ['Los rangos son distintos: incompatible.']),
        opc('rg A = rg A* = 2 con 3 incógnitas. El sistema es…', ['compatible indeterminado', 'compatible determinado', 'incompatible'], 0, ['Rango < número de incógnitas.'], ['SCI con 3 − 2 = 1 parámetro.']),
        num('Por Cramer: x + y = 5, x − y = 1. ¿Cuánto vale x?', 3, ['|A| = −2.', '|Aₓ| cambia la primera columna por (5, 1).'], ['|Aₓ| = 5·(−1) − 1·1 = −6.', 'x = −6 / −2 = 3.'], lab='x ='),
    ],
    4: [
        num('Módulo del vector u = (2, −1, 2).', 3, ['√(u₁² + u₂² + u₃²).'], ['√(4 + 1 + 4) = √9 = 3.']),
        num('Producto escalar de u = (1, 2, 3) y v = (2, 0, −1).', -1, ['Suma de productos de coordenadas.'], ['2 + 0 − 3 = −1.']),
        num('El producto mixto de tres vectores vale 12. ¿Volumen del tetraedro que determinan?', 2, ['Tetraedro = 1/6 del paralelepípedo.'], ['12 / 6 = 2 u³.'], u='u³'),
    ],
    5: [
        num('Plano que pasa por (1, 0, 2) con normal (2, −1, 3): 2x − y + 3z + D = 0. ¿D?', -8, ['Sustituye el punto.'], ['2·1 − 0 + 3·2 + D = 0.', '8 + D = 0 → D = −8.'], lab='D ='),
        opc('Si el director de una recta y la normal de un plano cumplen u · n = 0, la recta es…', ['paralela al plano o está contenida en él', 'secante al plano', 'perpendicular al plano'], 0, ['u es perpendicular a n.'], ['Paralela o contenida (se decide con un punto).']),
        opc('Planos con normales (1, 2, −1) y (2, 4, −2) son…', ['paralelos o coincidentes', 'secantes', 'perpendiculares'], 0, ['Normales proporcionales.'], ['Paralelos o coincidentes (mira D).']),
    ],
    6: [
        num('Distancia de P(1, 2, 3) al plano 2x + y + 2z − 1 = 0.', 3, ['|Ap₁ + Bp₂ + Cp₃ + D| / √(A² + B² + C²).'], ['|2 + 2 + 6 − 1| = 9.', '√(4 + 1 + 4) = 3.', '9 / 3 = 3.']),
        num('P(1, 2, 3) y su proyección sobre un plano es M(2, 2, 2). Coordenadas del simétrico P\'.', [3, 2, 1], ['P\' = 2M − P.'], ['(4 − 1, 4 − 2, 4 − 3) = (3, 2, 1).'], lab=['x =', 'y =', 'z =']),
        num('Ángulo entre dos planos cuyas normales cumplen n₁ · n₂ = 0 (en grados).', 90, ['cos α = 0.'], ['α = 90°: perpendiculares.'], u='°'),
    ],
    7: [
        num('lim (x→0) sen x / x', 1, ['Es 0/0: aplica L\'Hôpital.'], ['cos x / 1 → cos 0 = 1.']),
        num('lim (x→∞) (1 + 2/x)ˣ = eᵏ. ¿Cuánto vale k?', 2, ['1^∞: e^(lim g(f − 1)).'], ['x · (2/x) = 2.', 'El límite es e².'], lab='k ='),
        opc('f continua en [1, 3], f(1) = −2 y f(3) = 5. Bolzano asegura que…', ['f tiene al menos un cero en (1, 3)', 'f tiene un máximo en 2', 'f es creciente'], 0, ['Cambio de signo.'], ['Existe c ∈ (1, 3) con f(c) = 0.']),
    ],
    8: [
        num('f(x) = x³ − 3x tiene un máximo relativo en x = …', -1, ['f\'(x) = 3x² − 3 = 0 → x = ±1.', 'f\'\'(x) = 6x.'], ['f\'\'(−1) = −6 < 0: máximo en x = −1.'], lab='x ='),
        num('Tangente a y = x² en x = 3: y = 6x + n. ¿n?', -9, ['f(3) = 9, f\'(3) = 6.'], ['y − 9 = 6(x − 3).', 'y = 6x − 9.'], lab='n ='),
        opc('Derivada de sen(x²).', ['2x cos(x²)', 'cos(x²)', 'cos(2x)'], 0, ['Regla de la cadena.'], ['cos(x²) · 2x.']),
    ],
    9: [
        opc('∫ 2x · e^(x²) dx =', ['e^(x²) + C', 'x² e^(x²) + C', '2e^(x²) + C'], 0, ['Es u\' · eᵘ con u = x².'], ['e^(x²) + C.']),
        num('F es la primitiva de f(x) = 6x con F(0) = 2. ¿F(1)?', 5, ['F(x) = 3x² + C.'], ['C = 2.', 'F(1) = 3 + 2 = 5.']),
        opc('En ∫ x eˣ dx por partes, eliges u = …', ['x', 'eˣ', 'x eˣ'], 0, ['ALPES: algebraica antes que exponencial.'], ['u = x, dv = eˣ dx → x eˣ − eˣ + C.']),
    ],
    10: [
        num('∫₀² 3x² dx', 8, ['Primitiva x³.'], ['2³ − 0 = 8.']),
        num('Área entre y = x e y = x² en [0, 1].', 1/6, ['∫₀¹ (x − x²) dx.'], ['1/2 − 1/3 = 1/6 ≈ 0,1667.'], tol=0.002, u='u²', tt='Puedes escribir una fracción'),
        num('G(x) = ∫₀ˣ t² dt. ¿G\'(2)?', 4, ['Teorema fundamental del cálculo.'], ['G\'(x) = x² → G\'(2) = 4.']),
    ],
    11: [
        num('P(A) = 0,5, P(B) = 0,4, P(A ∩ B) = 0,2. ¿P(A ∪ B)?', 0.7, ['Suma y resta la intersección.'], ['0,5 + 0,4 − 0,2 = 0,7.'], tol=0.001),
        opc('Con esos datos, ¿A y B son independientes?', ['Sí, porque 0,5 · 0,4 = 0,2', 'No', 'No se puede saber'], 0, ['Compara P(A)P(B) con P(A ∩ B).'], ['0,2 = 0,2: independientes.']),
        num('La máquina M₁ hace el 60 % de las piezas (2 % defectuosas) y M₂ el 40 % (5 % defectuosas). Una pieza es defectuosa: ¿P(M₂ | D)?', 0.625, ['P(D) = 0,6·0,02 + 0,4·0,05.'], ['P(D) = 0,012 + 0,02 = 0,032.', 'P(M₂|D) = 0,02 / 0,032 = 0,625.'], tol=0.001),
    ],
    12: [
        num('X ~ B(4; 0,5). ¿P(X = 2)?', 0.375, ['C(4,2) · 0,5² · 0,5².'], ['6 · 0,0625 = 0,375.'], tol=0.001),
        num('X ~ B(10; 0,3). ¿Media μ?', 3, ['μ = np.'], ['10 · 0,3 = 3.']),
        num('X ~ N(100, 15). Tipifica X = 130: z = …', 2, ['z = (x − μ)/σ.'], ['(130 − 100)/15 = 2.'], lab='z ='),
    ],
}
