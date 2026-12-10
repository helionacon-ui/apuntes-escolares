from ej import *

E = {
    1: [
        num('Un artículo de 80 € sube un 10 % y luego baja un 10 %. ¿Precio final?', 79.2, ['Multiplica los índices: 1,1 · 0,9.'], ['80 · 1,1 · 0,9 = 79,20 €.'], tol=0.01, u='€'),
        num('Índice de variación de una bajada del 15 %.', 0.85, ['1 − r/100.'], ['1 − 0,15 = 0,85.'], tol=0.001),
        num('Valor real 50, aproximación 49. Error relativo.', 0.02, ['Eₐ / |x|.'], ['Eₐ = 1; 1/50 = 0,02 (2 %).'], tol=0.0005),
    ],
    2: [
        num('1 000 € a interés compuesto del 5 % anual durante 2 años.', 1102.5, ['C₀(1 + i)ᵗ.'], ['1 000 · 1,05² = 1 102,50 €.'], tol=0.01, u='€'),
        num('2 000 € a interés simple del 3 % durante 4 años.', 2240, ['C₀(1 + i·t).'], ['2 000 · (1 + 0,12) = 2 240 €.'], u='€'),
        num('TAE (en %) de un 6 % nominal con capitalización mensual.', 6.17, ['(1 + 0,06/12)¹² − 1.'], ['1,005¹² ≈ 1,0617.', 'TAE ≈ 6,17 %.'], tol=0.01, u='%'),
    ],
    3: [
        num('Resto de dividir x³ − 2x² + 3 entre x − 1.', 2, ['Teorema del resto: P(1).'], ['1 − 2 + 3 = 2.']),
        opc('Factoriza x² − 5x + 6.', ['(x − 2)(x − 3)', '(x + 2)(x + 3)', '(x − 1)(x − 6)'], 0, ['Dos números que sumen 5 y multipliquen 6.'], ['(x − 2)(x − 3).']),
        opc('Simplifica (x² − 1)/(x − 1).', ['x + 1', 'x − 1', 'x'], 0, ['Suma por diferencia.'], ['(x + 1)(x − 1)/(x − 1) = x + 1.']),
    ],
    4: [
        num('Soluciones de 2x² − 8 = 0.', [-2, 2], ['Incompleta: despeja x².'], ['x² = 4 → x = ±2.']),
        num('log₂ x = 5. ¿x?', 32, ['Definición de logaritmo.'], ['x = 2⁵ = 32.'], lab='x ='),
        num('x + y = 7, x − y = 3.', [5, 2], ['Suma las ecuaciones.'], ['2x = 10 → x = 5; y = 2.'], lab=['x =', 'y =']),
    ],
    5: [
        opc('Resuelve −2x > 6.', ['x < −3', 'x > −3', 'x > 3'], 0, ['Divides entre un negativo.'], ['La desigualdad cambia: x < −3.']),
        opc('Resuelve x² − 4 < 0.', ['(−2, 2)', '(−∞, −2) ∪ (2, ∞)', 'x < 2'], 0, ['Parábola hacia arriba con raíces ±2.'], ['Negativa entre las raíces: (−2, 2).']),
        opc('Resuelve (x − 1)/(x + 2) ≥ 0.', ['(−∞, −2) ∪ [1, ∞)', '[−2, 1]', '(−2, 1]'], 0, ['Tabla de signos; −2 nunca entra.'], ['Positiva fuera de las raíces; −2 excluido, 1 incluido.']),
    ],
    6: [
        num('Abscisa del vértice de y = x² − 6x + 5.', 3, ['x_v = −b/(2a).'], ['6/2 = 3.'], lab='x ='),
        num('Interpola linealmente entre (2, 10) y (6, 30) para x = 3.', 15, ['Pendiente (30 − 10)/(6 − 2) = 5.'], ['10 + 5 · (3 − 2) = 15.']),
        num('Una población de 1 000 crece un 10 % anual. ¿Cuántos habrá en 2 años?', 1210, ['C₀(1 + r)ᵗ.'], ['1 000 · 1,1² = 1 210.']),
    ],
    7: [
        num('lim (x→3) (x² − 9)/(x − 3)', 6, ['0/0: factoriza.'], ['(x + 3) → 6.']),
        num('lim (x→∞) (2x + 1)/(x + 5)', 2, ['Mismo grado.'], ['2/1 = 2.']),
        opc('En una función a trozos, si los límites laterales en a no coinciden…', ['hay un salto (discontinuidad de salto)', 'es continua', 'hay una asíntota horizontal'], 0, ['Tarifas por tramos.'], ['Discontinuidad de salto.']),
    ],
    8: [
        num('C(x) = x² + 10x + 50. Coste marginal para x = 20.', 50, ['C\'(x) = 2x + 10.'], ['2 · 20 + 10 = 50.']),
        num('TVM de f(x) = x² en [0, 2].', 2, ['(f(2) − f(0))/2.'], ['4 / 2 = 2.']),
        num('f(x) = ln x. ¿f\'(4)?', 0.25, ['(ln x)\' = 1/x.'], ['1/4 = 0,25.'], tol=0.001),
    ],
    9: [
        num('Valores 1, 2, 3 con frecuencias 2, 3, 5. Media.', 2.3, ['Σxᵢfᵢ / N.'], ['(2 + 6 + 15)/10 = 2,3.'], tol=0.001),
        num('Varianza de 2, 4, 6.', 8/3, ['Media 4.'], ['(4 + 0 + 4)/3 = 8/3 ≈ 2,67.'], tol=0.01, tt='Puedes escribir una fracción'),
        opc('Grupo A: x̄ = 50, σ = 5. Grupo B: x̄ = 10, σ = 2. ¿Cuál es relativamente más disperso?', ['B (CV = 0,2 frente a 0,1)', 'A', 'Igual'], 0, ['CV = σ / x̄.'], ['CV_A = 0,1; CV_B = 0,2: B.']),
    ],
    10: [
        num('x̄ = 3, ȳ = 10, s_xy = 4, s_x² = 2. Estima y para x = 5.', 14, ['Pendiente s_xy / s_x² = 2.'], ['y = 10 + 2(5 − 3) = 14.']),
        num('s_xy = 6, s_x = 2, s_y = 4. Coeficiente de correlación.', 0.75, ['r = s_xy/(s_x s_y).'], ['6 / 8 = 0,75.'], tol=0.001),
        opc('Para estimar x conociendo y, usas…', ['la recta de regresión de x sobre y', 'la de y sobre x', 'cualquiera'], 0, ['Son distintas salvo |r| = 1.'], ['La de x sobre y.']),
    ],
    11: [
        num('Lanzas un dado. Probabilidad de sacar un número par.', 0.5, ['3 de 6.'], ['3/6 = 0,5.'], tol=0.001),
        num('P(A) = 0,3, P(B) = 0,5, P(A ∩ B) = 0,1. ¿P(A ∪ B)?', 0.7, ['Suma y resta la intersección.'], ['0,3 + 0,5 − 0,1 = 0,7.'], tol=0.001),
        num('Con los mismos datos, ¿P(A | B)?', 0.2, ['P(A ∩ B)/P(B).'], ['0,1 / 0,5 = 0,2.'], tol=0.001),
    ],
    12: [
        num('X ~ B(5; 0,5). ¿P(X = 5)?', 0.03125, ['0,5⁵.'], ['1/32 = 0,03125.'], tol=0.0005),
        num('X ~ B(100; 0,5). Desviación típica.', 5, ['√(np(1 − p)).'], ['√25 = 5.']),
        num('En una normal, ¿qué porcentaje de datos queda a menos de 2 desviaciones de la media?', 95, ['Regla 68-95-99,7.'], ['Aproximadamente el 95 %.'], u='%'),
    ],
}
