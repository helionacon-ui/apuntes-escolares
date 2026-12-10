from ej import *

E = {
    1: [
        num('Calcula: <b>−3 + 5 · (−2) − (−4)</b>', -9, ['Primero la multiplicación.', '5 · (−2) = −10; restar −4 es sumar 4.'], ['5 · (−2) = −10.', '−3 − 10 + 4 = −9.']),
        num('m.c.m.(12, 18)', 36, ['12 = 2²·3; 18 = 2·3².', 'Comunes y no comunes al mayor exponente.'], ['2² · 3² = 36.']),
        num('m.c.d.(24, 36)', 12, ['24 = 2³·3; 36 = 2²·3².', 'Solo comunes al menor exponente.'], ['2² · 3 = 12.']),
    ],
    2: [
        num('Calcula y simplifica: <b>2/3 + 1/4</b>', 11/12, ['m.c.m.(3, 4) = 12.'], ['2/3 = 8/12; 1/4 = 3/12.', '8/12 + 3/12 = 11/12.'], tol=0.001, tt='Puedes escribir una fracción, p. ej. 3/4'),
        num('Calcula: <b>(3/5) : (9/10)</b> (simplificada)', 2/3, ['Dividir en cruz.'], ['3 · 10 / (5 · 9) = 30/45.', 'Simplifica entre 15: 2/3.'], tol=0.001, tt='Puedes escribir una fracción, p. ej. 3/4'),
        num('Fracción generatriz de <b>0,333…</b> (simplificada)', 1/3, ['Periódico puro: periodo / 9.'], ['3/9 = 1/3.'], tol=0.001, tt='Puedes escribir una fracción, p. ej. 3/4'),
    ],
    3: [
        num('Calcula: <b>2⁵ · 2³ : 2⁶</b>', 4, ['Suma y resta exponentes.'], ['2^(5+3−6) = 2² = 4.']),
        num('Calcula: <b>2⁻³</b> (en decimal)', 0.125, ['a^(−n) = 1/aⁿ.'], ['1/2³ = 1/8 = 0,125.'], tol=0.0005),
        opc('Escribe <b>45 000 000</b> en notación científica.', ['4,5 · 10⁷', '45 · 10⁶', '4,5 · 10⁶'], 0, ['1 ≤ a < 10.', 'Cuenta cuántos lugares mueves la coma.'], ['4,5 · 10⁷.']),
    ],
    4: [
        num('Si 3 kg de naranjas cuestan 4,50 €, ¿cuánto cuestan 7 kg?', 10.5, ['Directa: precio de 1 kg.'], ['4,50 / 3 = 1,50 €/kg.', '7 · 1,50 = 10,50 €.'], tol=0.01, u='€'),
        num('4 grifos llenan un depósito en 6 h. ¿Cuántas horas tardan 3 grifos?', 8, ['Inversa: x · y = constante.'], ['4 · 6 = 24.', '24 / 3 = 8 h.'], u='h'),
        num('Un abrigo de 80 € tiene un 25 % de descuento. ¿Precio final?', 60, ['Multiplica por 1 − 0,25.'], ['80 · 0,75 = 60 €.'], u='€'),
    ],
    5: [
        opc('«El doble de un número menos 5» se escribe…', ['2x − 5', '2(x − 5)', 'x² − 5'], 0, ['Primero el doble, luego resta.'], ['2x − 5.']),
        num('Valor numérico de <b>3x² − 2x + 1</b> para x = −1.', 6, ['(−1)² = 1.'], ['3·1 − 2·(−1) + 1 = 3 + 2 + 1 = 6.']),
        opc('Desarrolla <b>(x + 3)²</b>.', ['x² + 6x + 9', 'x² + 9', 'x² + 3x + 9'], 0, ['(a+b)² = a² + 2ab + b².'], ['x² + 2·3·x + 9 = x² + 6x + 9.']),
    ],
    6: [
        num('Resuelve: <b>3(x − 2) = x + 4</b>', 5, ['Quita el paréntesis.'], ['3x − 6 = x + 4.', '2x = 10 → x = 5.'], lab='x ='),
        num('Resuelve: <b>x/2 + x/3 = 10</b>', 12, ['m.c.m. = 6.'], ['3x + 2x = 60.', '5x = 60 → x = 12.'], lab='x ='),
        num('Soluciones de <b>x² − 5x + 6 = 0</b> (escribe las dos separadas por coma).', [2, 3], ['Δ = 25 − 24 = 1.'], ['x = (5 ± 1)/2.', 'x = 3 y x = 2.']),
    ],
    7: [
        num('Pendiente de la recta que pasa por (1, 2) y (3, 8).', 3, ['m = (y₂ − y₁)/(x₂ − x₁).'], ['(8 − 2)/(3 − 1) = 6/2 = 3.']),
        num('En y = 2x − 3, ¿cuánto vale y si x = 4?', 5, ['Sustituye.'], ['2·4 − 3 = 5.'], lab='y ='),
        opc('¿Qué función es de proporcionalidad directa?', ['y = 4x', 'y = 4x + 1', 'y = 4/x'], 0, ['Pasa por el origen y no tiene n.'], ['y = 4x (lineal).']),
    ],
    8: [
        num('¿Cuánto mide el complementario de un ángulo de 35°?', 55, ['Suman 90°.'], ['90 − 35 = 55°.'], u='°'),
        num('Un triángulo tiene ángulos de 50° y 60°. ¿Cuánto mide el tercero?', 70, ['Suman 180°.'], ['180 − 50 − 60 = 70°.'], u='°'),
        num('Suma de los ángulos interiores de un hexágono.', 720, ['(n − 2) · 180°.'], ['(6 − 2) · 180 = 720°.'], u='°'),
    ],
    9: [
        num('Catetos 6 cm y 8 cm. ¿Hipotenusa?', 10, ['c² = a² + b².'], ['36 + 64 = 100.', '√100 = 10 cm.'], u='cm'),
        num('Hipotenusa 13 m y un cateto 5 m. ¿El otro cateto?', 12, ['a = √(c² − b²).'], ['169 − 25 = 144.', '√144 = 12 m.'], u='m'),
        num('Área de un trapecio de bases 10 y 6 cm y altura 4 cm.', 32, ['(B + b) · h / 2.'], ['(10 + 6) · 4 / 2 = 32 cm².'], u='cm²'),
    ],
    10: [
        num('Volumen de un prisma de base 12 cm² y altura 5 cm.', 60, ['Base × altura.'], ['12 · 5 = 60 cm³.'], u='cm³'),
        num('Volumen de un cono de base 30 cm² y altura 10 cm.', 100, ['Base × altura / 3.'], ['30 · 10 / 3 = 100 cm³.'], u='cm³'),
        rel('Une cada movimiento con lo que lo define.', [('traslación', 'un vector'), ('giro', 'un centro y un ángulo'), ('simetría axial', 'un eje')], ['Traslación: desplazar.'], ['Traslación: vector; giro: centro y ángulo; simetría: eje.']),
    ],
    11: [
        num('Media de 4, 7, 7, 9 y 8.', 7, ['Suma y divide entre 5.'], ['35 / 5 = 7.']),
        num('Mediana de 3, 9, 5, 1, 7.', 5, ['Ordena primero.'], ['1, 3, 5, 7, 9 → la central es 5.']),
        opc('Para datos continuos (alturas agrupadas en intervalos) usas…', ['un histograma', 'un diagrama de sectores', 'un pictograma'], 0, ['Barras pegadas.'], ['Histograma.']),
    ],
}
