from ej import *

E = {
    1: [
        num('A = (2 1; 5 3). Calcula el elemento (1, 2) de A⁻¹.', -1, ['|A| = 6 − 5 = 1.', 'A⁻¹ = (1/|A|)(d −b; −c a).'], ['A⁻¹ = (3 −1; −5 2).', 'Elemento (1, 2): −1.']),
        opc('Si AX = B y A tiene inversa, X = …', ['A⁻¹B', 'BA⁻¹', 'B − A'], 0, ['A está a la izquierda de X.'], ['Multiplica por A⁻¹ por la izquierda: X = A⁻¹B.']),
        opc('(AB)ᵗ =', ['BᵗAᵗ', 'AᵗBᵗ', 'AB'], 0, ['Se invierte el orden.'], ['(AB)ᵗ = BᵗAᵗ.']),
    ],
    2: [
        num('Se venden 10 entradas (adulto 8 €, niño 5 €) por 65 €. ¿Cuántas de adulto y cuántas de niño?', [5, 5], ['x + y = 10; 8x + 5y = 65.'], ['De la primera: y = 10 − x.', '8x + 50 − 5x = 65 → 3x = 15 → x = 5, y = 5.'], lab=['adultos =', 'niños =']),
        opc('Al escalonar aparece la fila (0 0 0 | 3). El sistema es…', ['incompatible', 'compatible determinado', 'compatible indeterminado'], 0, ['0 = 3 es imposible.'], ['Incompatible.']),
        opc('Un sistema compatible indeterminado tiene…', ['infinitas soluciones', 'una solución', 'ninguna solución'], 0, ['Quedan parámetros libres.'], ['Infinitas (dependen de parámetros).']),
    ],
    3: [
        num('Región factible con vértices (0,0), (4,0), (2,2) y (0,3). Valor máximo de F = 3x + 2y.', 12, ['Evalúa F en cada vértice.'], ['F(0,0) = 0; F(4,0) = 12; F(2,2) = 10; F(0,3) = 6.', 'Máximo 12 en (4, 0).']),
        opc('Para saber qué semiplano es x + y ≤ 4, pruebas (0, 0) y…', ['como 0 ≤ 4 se cumple, es el semiplano que contiene el origen', 'es siempre el de arriba', 'es el que no contiene el origen'], 0, ['Sustituye.'], ['0 + 0 ≤ 4 es cierto: el semiplano del origen.']),
        opc('Si dos vértices dan el mismo valor óptimo…', ['todos los puntos del lado que los une son solución', 'no hay solución', 'se elige el primero'], 0, ['Infinitas soluciones.'], ['Todo el segmento entre ellos es óptimo.']),
    ],
    4: [
        num('Asíntota horizontal de f(x) = (2x + 1)/(x − 3): y = …', 2, ['Mismo grado.'], ['Cociente de coeficientes principales: 2/1 = 2.'], lab='y ='),
        num('Asíntota oblicua de f(x) = (x² + 1)/x: y = mx + n. ¿m?', 1, ['m = lim f(x)/x.'], ['(x² + 1)/x² → 1.', 'n = lim (f − x) = lim 1/x = 0: y = x.'], lab='m ='),
        num('f(x) = x + a si x < 1; 2x si x ≥ 1. ¿Qué a la hace continua?', 1, ['Iguala los límites laterales en 1.'], ['1 + a = 2 → a = 1.'], lab='a ='),
    ],
    5: [
        num('f(x) = x³ − 6x² tiene un mínimo relativo en x = …', 4, ['f\'(x) = 3x² − 12x = 0.'], ['x = 0 o x = 4.', 'f\'\'(x) = 6x − 12; f\'\'(4) = 12 > 0: mínimo.'], lab='x ='),
        num('f(x) = x·eˣ. ¿f\'(0)?', 1, ['Regla del producto.'], ['f\'(x) = eˣ + x eˣ.', 'f\'(0) = 1.']),
        num('Un rectángulo tiene 20 m de perímetro. ¿Área máxima?', 25, ['y = 10 − x; A = x(10 − x).'], ['A\'(x) = 10 − 2x = 0 → x = 5.', 'Cuadrado de 5 × 5: 25 m².'], u='m²'),
    ],
    6: [
        num('∫₁³ 2x dx', 8, ['Primitiva x².'], ['9 − 1 = 8.']),
        opc('∫ e^(2x) dx =', ['e^(2x)/2 + C', '2e^(2x) + C', 'e^(2x) + C'], 0, ['∫ e^(kx) = e^(kx)/k.'], ['e^(2x)/2 + C.']),
        num('Área bajo y = 4 − x² entre x = −2 y x = 2.', 32/3, ['Primitiva 4x − x³/3.'], ['(8 − 8/3) − (−8 + 8/3) = 32/3 ≈ 10,67.'], tol=0.01, u='u²', tt='Puedes escribir una fracción'),
    ],
    7: [
        num('En un instituto hay 200 alumnos; 120 son chicas y 30 chicas llevan gafas. Eligiendo una chica, ¿P(gafas)?', 0.25, ['Condicionada a «chica»: divide entre 120.'], ['30 / 120 = 0,25.'], tol=0.001),
        num('P(A) = 0,3, P(B) = 0,5 y son independientes. ¿P(A ∩ B)?', 0.15, ['Multiplica.'], ['0,3 · 0,5 = 0,15.'], tol=0.001),
        num('El 30 % de las piezas vienen de A (10 % fallan) y el 70 % de B (20 % fallan). Una pieza falla: ¿P(A | falla)? (4 decimales)', 0.1765, ['P(F) = 0,3·0,1 + 0,7·0,2.'], ['P(F) = 0,03 + 0,14 = 0,17.', 'P(A|F) = 0,03 / 0,17 ≈ 0,1765.'], tol=0.001),
    ],
    8: [
        num('X ~ B(3; 0,2). P(al menos un éxito).', 0.488, ['1 − P(X = 0).'], ['P(X = 0) = 0,8³ = 0,512.', '1 − 0,512 = 0,488.'], tol=0.001),
        num('Z ~ N(0, 1), P(Z ≤ 1,5) = 0,9332. ¿P(Z ≥ 1,5)?', 0.0668, ['Complementario.'], ['1 − 0,9332 = 0,0668.'], tol=0.0005),
        num('X ~ N(50, 10). ¿Qué valor x deja por debajo el 90 %? (z = 1,28)', 62.8, ['x = μ + zσ.'], ['50 + 1,28 · 10 = 62,8.'], tol=0.05),
    ],
    9: [
        num('Población con σ = 12. Desviación típica de la media muestral para n = 36.', 2, ['σ/√n.'], ['12 / 6 = 2.']),
        num('600 chicos y 400 chicas; muestra estratificada proporcional de 50. ¿Cuántas chicas?', 20, ['Proporción de chicas: 400/1000.'], ['0,4 · 50 = 20.']),
        opc('El teorema central del límite dice que, con n grande, la media muestral…', ['es aproximadamente normal, sea cual sea la población', 'es igual a la media poblacional', 'sigue una binomial'], 0, ['n ≥ 30 suele bastar.'], ['Es aproximadamente normal.']),
    ],
    10: [
        num('x̄ = 50, σ = 10, n = 100. Extremo inferior del intervalo al 95 %.', 48.04, ['E = 1,96 · σ/√n.'], ['E = 1,96 · 10/10 = 1,96.', '50 − 1,96 = 48,04.'], tol=0.01),
        num('σ = 10, error máximo E = 2 al 95 %. Tamaño mínimo de muestra.', 97, ['n ≥ (zσ/E)².', 'Redondea hacia arriba.'], ['(1,96 · 10 / 2)² = 96,04.', 'n = 97.']),
        opc('Si aumentas el nivel de confianza (de 95 % a 99 %) con la misma muestra, el intervalo…', ['se ensancha', 'se estrecha', 'no cambia'], 0, ['z pasa de 1,96 a 2,575.'], ['Se ensancha.']),
    ],
}
