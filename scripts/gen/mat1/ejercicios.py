from ej import *

E = {
    1: [
        num('log₃ 81', 4, ['¿3 elevado a qué da 81?'], ['3⁴ = 81 → 4.']),
        opc('Racionaliza 1/√2.', ['√2/2', '√2', '2/√2'], 0, ['Multiplica arriba y abajo por √2.'], ['√2 / 2.']),
        opc('|x − 3| < 2 equivale a…', ['1 < x < 5', 'x < 5', '−2 < x < 2'], 0, ['Intervalo centrado en 3 de radio 2.'], ['(1, 5).']),
    ],
    2: [
        opc('i⁷ =', ['−i', 'i', '−1'], 0, ['7 = 4 + 3.'], ['i⁷ = i³ = −i.']),
        num('Módulo de z = 3 + 4i.', 5, ['√(a² + b²).'], ['√(9 + 16) = 5.']),
        num('Calcula (2 + 3i)(1 − i) = a + bi.', [5, 1], ['i² = −1.'], ['2 − 2i + 3i − 3i².', '2 + i + 3 = 5 + i.'], lab=['a =', 'b =']),
    ],
    3: [
        num('Soluciones de x⁴ − 5x² + 4 = 0 (escríbelas todas separadas por comas).', [-2, -1, 1, 2], ['t = x²: t² − 5t + 4 = 0.'], ['t = 1 o t = 4.', 'x = ±1, ±2.']),
        num('Resuelve √(x + 2) = x.', 2, ['Eleva al cuadrado y comprueba.'], ['x + 2 = x² → x = 2 o x = −1.', 'x = −1 no cumple (√1 ≠ −1).', 'Solución: x = 2.'], lab='x ='),
        num('Resuelve 2^(x+1) = 16.', 3, ['16 = 2⁴.'], ['x + 1 = 4 → x = 3.'], lab='x ='),
    ],
    4: [
        num('90° en radianes (con 4 decimales).', 1.5708, ['180° = π rad.'], ['π/2 ≈ 1,5708.'], tol=0.001, u='rad'),
        num('b = 3, c = 5 y α = 60°. Calcula a con el teorema del coseno.', 4.359, ['a² = b² + c² − 2bc cos α.'], ['9 + 25 − 30 · 0,5 = 19.', 'a = √19 ≈ 4,36.'], tol=0.01),
        num('Área de un triángulo con lados 4 y 6 que forman 30°.', 6, ['S = ½ bc sen α.'], ['½ · 4 · 6 · 0,5 = 6.'], u='u²'),
    ],
    5: [
        num('sen a = 3/5 y cos a = 4/5. ¿sen 2a?', 0.96, ['sen 2a = 2 sen a cos a.'], ['2 · 3/5 · 4/5 = 24/25 = 0,96.'], tol=0.001),
        num('Soluciones de cos x = 1/2 en [0°, 360°).', [60, 300], ['cos x = k → x = ±α.'], ['α = 60°.', 'x = 60° y x = 360° − 60° = 300°.'], u='°'),
        num('sen(30° + 60°) con la fórmula de la suma.', 1, ['sen a cos b + cos a sen b.'], ['½·½ + (√3/2)(√3/2) = ¼ + ¾ = 1.']),
    ],
    6: [
        num('Módulo de u = (3, 4).', 5, ['√(9 + 16).'], ['5.']),
        opc('u = (2, 1) y v = (−1, 2) son…', ['perpendiculares', 'paralelos', 'iguales'], 0, ['Calcula u · v.'], ['−2 + 2 = 0: perpendiculares.']),
        num('Punto medio de A(1, 3) y B(5, 7).', [3, 5], ['Media de coordenadas.'], ['((1+5)/2, (3+7)/2) = (3, 5).'], lab=['x =', 'y =']),
    ],
    7: [
        num('Distancia de P(1, 2) a la recta 3x + 4y − 1 = 0.', 2, ['|Ax₀ + By₀ + C| / √(A² + B²).'], ['|3 + 8 − 1| / 5 = 10/5 = 2.']),
        num('Pendiente de una recta perpendicular a otra de pendiente 2.', -0.5, ['m · m\' = −1.'], ['m\' = −1/2.'], tol=0.001),
        num('Pendiente de 2x − y + 3 = 0.', 2, ['Despeja y.'], ['y = 2x + 3 → m = 2.']),
    ],
    8: [
        opc('Circunferencia de centro (2, −1) y radio 3.', ['(x − 2)² + (y + 1)² = 9', '(x + 2)² + (y − 1)² = 9', '(x − 2)² + (y + 1)² = 3'], 0, ['(x − a)² + (y − b)² = r².'], ['(x − 2)² + (y + 1)² = 9.']),
        num('Elipse x²/25 + y²/9 = 1. Excentricidad.', 0.8, ['c² = a² − b².'], ['c = √(25 − 9) = 4.', 'e = 4/5 = 0,8.'], tol=0.001),
        num('Hipérbola x²/9 − y²/16 = 1. ¿c?', 5, ['c² = a² + b².'], ['√(9 + 16) = 5.']),
    ],
    9: [
        opc('Dominio de f(x) = ln(x − 2).', ['(2, +∞)', '[2, +∞)', 'ℝ'], 0, ['Argumento > 0.'], ['x − 2 > 0 → x > 2.']),
        num('f(x) = x + 1, g(x) = x². ¿(g ∘ f)(2)?', 9, ['Primero f, luego g.'], ['f(2) = 3; g(3) = 9.']),
        opc('Inversa de f(x) = 2x + 3.', ['(x − 3)/2', '2x − 3', '1/(2x + 3)'], 0, ['Despeja x y cambia los nombres.'], ['y = 2x + 3 → x = (y − 3)/2.']),
    ],
    10: [
        num('lim (x→∞) (3x² + 1)/(x² − 2)', 3, ['Mismo grado: cociente de coeficientes.'], ['3/1 = 3.']),
        num('lim (x→2) (x² − 4)/(x − 2)', 4, ['Factoriza el numerador.'], ['(x − 2)(x + 2)/(x − 2) = x + 2 → 4.']),
        num('Asíntota vertical de f(x) = 1/(x − 3): x = …', 3, ['Donde se anula el denominador.'], ['x = 3.'], lab='x ='),
    ],
    11: [
        num('TVM de f(x) = x² en [1, 3].', 4, ['(f(3) − f(1))/(3 − 1).'], ['(9 − 1)/2 = 4.']),
        num('f(x) = x³. ¿f\'(2)?', 12, ['f\'(x) = 3x².'], ['3 · 4 = 12.']),
        opc('Tangente a y = x² en x = 1.', ['y = 2x − 1', 'y = 2x + 1', 'y = x'], 0, ['f(1) = 1, f\'(1) = 2.'], ['y − 1 = 2(x − 1) → y = 2x − 1.']),
    ],
    12: [
        opc('r = −0,95 indica…', ['relación lineal fuerte y negativa', 'relación débil', 'que no hay relación'], 0, ['Cerca de −1.'], ['Fuerte y negativa (inversa).']),
        num('x̄ = 2, ȳ = 5, s_xy = 3, s_x² = 1,5. Estima y para x = 3 con la recta de y sobre x.', 7, ['Pendiente = s_xy / s_x².'], ['3 / 1,5 = 2.', 'y − 5 = 2(x − 2) → y(3) = 7.']),
        vf('Sobre la correlación:', [('correlación no implica causalidad', True), ('solo conviene predecir dentro del rango de datos', True), ('r = 0,2 permite predicciones fiables', False)], ['|r| alto para predecir.'], ['Correlación ≠ causalidad; predecir solo con |r| alto y dentro del rango.']),
    ],
}
