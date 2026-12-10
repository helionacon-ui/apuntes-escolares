from ej import *

E = {
    3: [
        num('Resto de dividir <b>P(x) = x³ − 2x + 5</b> entre <b>x − 2</b>.', 9, ['Teorema del resto: P(2).'], ['8 − 4 + 5 = 9.']),
        opc('¿Es x = 1 raíz de <b>x³ − 3x + 2</b>?', ['Sí, porque P(1) = 0', 'No, porque P(1) = 2', 'No se puede saber'], 0, ['Calcula P(1).'], ['1 − 3 + 2 = 0: sí.']),
        opc('Factoriza <b>x² − 9</b>.', ['(x + 3)(x − 3)', '(x − 3)²', '(x + 9)(x − 1)'], 0, ['Suma por diferencia.'], ['(x + 3)(x − 3).']),
    ],
    6: [
        num('Progresión aritmética: a₁ = 5, d = 3. ¿a₁₀?', 32, ['aₙ = a₁ + (n − 1)d.'], ['5 + 9 · 3 = 32.']),
        num('Progresión geométrica: a₁ = 2, r = 3. ¿a₅?', 162, ['aₙ = a₁ · r^(n−1).'], ['2 · 3⁴ = 2 · 81 = 162.']),
        num('Suma de los 10 primeros términos de 1, 3, 5, 7…', 100, ['a₁₀ = 19.', 'Sₙ = (a₁ + aₙ)n/2.'], ['a₁₀ = 1 + 9·2 = 19.', '(1 + 19) · 10 / 2 = 100.']),
    ],
}
