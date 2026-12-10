from ej import *

E = {
    1: [
        vf('¿Es un número irracional?', [('\\(\\sqrt{2}\\)', True), ('\\(0{,}\\overline{3}\\)', False), ('\\(\\pi\\)', True), ('\\(\\sqrt{16}\\)', False)],
           ['Racional: se puede escribir como fracción (decimal exacto o periódico).'], ['\\(\\sqrt2\\) y \\(\\pi\\) tienen infinitas cifras sin periodo: irracionales.', '\\(0{,}\\overline3=1/3\\) y \\(\\sqrt{16}=4\\) son racionales.']),
        num('Escribe <b>0,000 045</b> en notación científica \\(a\\cdot10^n\\). ¿Cuánto vale el exponente n?', -5,
            ['Mueve la coma hasta tener un número entre 1 y 10.', '¿Cuántos lugares la mueves y hacia dónde?'], ['0,000 045 = 4,5 · 10<sup>−5</sup>.', 'La coma se mueve 5 lugares a la derecha: exponente −5.']),
        num('Aproximas 2,718 por 2,7. ¿Cuál es el error absoluto?', 0.018, ['Error absoluto = |valor real − aproximación|.'], ['|2,718 − 2,7| = 0,018.'], tol=1e-6),
    ],
    2: [
        num('Calcula \\(8^{2/3}\\).', 4, ['\\(a^{m/n}=\\sqrt[n]{a^m}\\).', 'Primero la raíz cúbica de 8.'], ['\\(\\sqrt[3]{8}=2\\).', '\\(2^2=4\\).']),
        opc('Simplifica \\(\\sqrt{50}+\\sqrt{18}\\).', ['\\(8\\sqrt2\\)', '\\(\\sqrt{68}\\)', '\\(5\\sqrt2\\)', 'No se puede simplificar'], 0,
            ['Saca factores: 50 = 25·2 y 18 = 9·2.'], ['\\(\\sqrt{50}=5\\sqrt2\\), \\(\\sqrt{18}=3\\sqrt2\\).', 'Son semejantes: \\(5\\sqrt2+3\\sqrt2=8\\sqrt2\\).']),
        num('Calcula \\(\\log_2 64\\).', 6, ['¿A qué número hay que elevar 2 para obtener 64?'], ['\\(2^6=64\\), luego \\(\\log_2 64=6\\).']),
    ],
    3: [
        num('Halla el resto de dividir \\(P(x)=x^3-2x^2+4\\) entre \\(x-3\\) (teorema del resto).', 13, ['El resto es P(3).'], ['P(3) = 27 − 18 + 4 = 13.']),
        num('¿Para qué valor de k es \\(x=2\\) raíz de \\(x^2+kx-6\\)?', 1, ['Si 2 es raíz, P(2) = 0.'], ['4 + 2k − 6 = 0.', '2k = 2 → k = 1.']),
        opc('Factoriza \\(x^2-9\\).', ['\\((x+3)(x-3)\\)', '\\((x-3)^2\\)', '\\((x+9)(x-1)\\)'], 0, ['Diferencia de cuadrados: a² − b² = (a + b)(a − b).'], ['x² − 9 = x² − 3² = (x + 3)(x − 3).']),
    ],
    4: [
        num('Resuelve \\(x^2-5x+6=0\\). Escribe las dos soluciones.', [2, 3], ['Usa la fórmula o busca dos números que sumen 5 y multipliquen 6.'],
            ['Δ = 25 − 24 = 1.', 'x = (5 ± 1)/2.', 'x = 3 o x = 2.']),
        num('Resuelve la bicuadrada \\(x^4-13x^2+36=0\\). Escribe las soluciones positivas.', [2, 3], ['Cambio t = x².', 't² − 13t + 36 = 0.'],
            ['t² − 13t + 36 = 0 → t = 9 o t = 4.', 'x² = 9 → x = ±3; x² = 4 → x = ±2.', 'Positivas: 2 y 3 (también −2 y −3).']),
        num('¿Cuántas soluciones reales tiene \\(x^2+2x+5=0\\)?', 0, ['Calcula el discriminante.'], ['Δ = 4 − 20 = −16 < 0.', 'No tiene soluciones reales.']),
    ],
    5: [
        num('Resuelve: \\(\\begin{cases}x+y=10\\\\x-y=4\\end{cases}\\)', [7, 3], ['Suma las dos ecuaciones (reducción).'], ['Sumando: 2x = 14 → x = 7.', 'y = 10 − 7 = 3.'], lab=['x', 'y']),
        opc('El sistema \\(\\begin{cases}2x+y=3\\\\4x+2y=7\\end{cases}\\) es…', ['incompatible', 'compatible determinado', 'compatible indeterminado'], 0,
            ['Multiplica la primera por 2 y compara.'], ['2·(2x + y) = 4x + 2y = 6, pero la segunda dice 7.', 'Rectas paralelas: sin solución, incompatible.']),
        num('En un corral hay gallinas y conejos: <b>20 cabezas</b> y <b>56 patas</b>. ¿Cuántos conejos hay?', 8,
            ['g + c = 20 y 2g + 4c = 56.'], ['g + c = 20 → g = 20 − c.', '2(20 − c) + 4c = 56 → 40 + 2c = 56 → c = 8.', 'Hay 8 conejos y 12 gallinas.'], u='conejos'),
    ],
    6: [
        opc('Resuelve \\(-3x+6>0\\).', ['\\(x<2\\)', '\\(x>2\\)', '\\(x>-2\\)'], 0, ['Al dividir entre un negativo, cambia el sentido.'], ['−3x > −6.', 'Dividiendo entre −3: x < 2. Solución \\((-\\infty,2)\\).']),
        opc('Resuelve \\(x^2-4\\le0\\).', ['\\([-2,2]\\)', '\\((-\\infty,-2]\\cup[2,\\infty)\\)', '\\((-2,2)\\)'], 0, ['Raíces ±2; mira el signo entre ellas.'],
            ['Raíces: −2 y 2.', 'Entre ellas (p. ej. x = 0): 0 − 4 < 0 ✓.', 'Con ≤, extremos cerrados: [−2, 2].']),
        opc('Solución del sistema \\(x>1\\) y \\(x\\le4\\):', ['\\((1,4]\\)', '\\([1,4)\\)', '\\((1,4)\\)'], 0, ['Intersección de los dos intervalos.'], ['x > 1: abierto en 1. x ≤ 4: cerrado en 4.', 'Solución: (1, 4].']),
    ],
    7: [
        num('Halla la pendiente de la recta que pasa por (1, 2) y (3, 8).', 3, ['m = (y₂ − y₁)/(x₂ − x₁).'], ['m = (8 − 2)/(3 − 1) = 6/2 = 3.']),
        num('Halla la abscisa del vértice de \\(y=x^2-6x+5\\).', 3, ['x_v = −b/(2a).'], ['a = 1, b = −6.', 'x_v = 6/2 = 3.']),
        opc('La función \\(y=0{,}5^x\\)…', ['es decreciente y pasa por (0, 1)', 'es creciente', 'pasa por (0, 0)'], 0, ['Base entre 0 y 1.'], ['0 < a < 1 → decrece.', 'a⁰ = 1: pasa por (0, 1).']),
    ],
    8: [
        num('Un abrigo de <b>80 €</b> sube un 10 % y después baja un 10 %. ¿Precio final?', 79.2, ['Multiplica los índices: 1,10 · 0,90.'],
            ['80 · 1,10 = 88.', '88 · 0,90 = 79,20 €.', 'No vuelve a 80: los porcentajes no se compensan.'], u='€'),
        num('Pagas <b>121 €</b> con el 21 % de IVA incluido. ¿Precio sin IVA?', 100, ['Divide entre el índice 1,21.'], ['121 / 1,21 = 100 €.'], u='€'),
        num('Ingresas <b>1 000 €</b> al 5 % de interés compuesto anual durante <b>2 años</b>. ¿Capital final?', 1102.5, ['C_f = C·(1 + r/100)^t.'],
            ['1 000 · 1,05² = 1 000 · 1,1025.', '= 1 102,50 €.'], u='€'),
    ],
    9: [
        num('En un triángulo rectángulo, el cateto opuesto a α mide 3 y la hipotenusa 5. ¿Cuánto vale \\(\\cos\\alpha\\)?', 0.8,
            ['Calcula el otro cateto con Pitágoras.', 'cos = contiguo / hipotenusa.'], ['Contiguo = √(25 − 9) = 4.', 'cos α = 4/5 = 0,8.']),
        num('Un árbol proyecta una sombra de <b>12 m</b> cuando el Sol forma <b>45°</b> con el suelo. ¿Altura del árbol?', 12, ['tan 45° = altura / sombra.', 'tan 45° = 1.'], ['h = 12 · tan 45° = 12 · 1 = 12 m.'], u='m'),
        num('Dos triángulos semejantes tienen razón k = 3. Si el área del pequeño es 5 cm², ¿área del grande?', 45, ['Las áreas van en razón k².'], ['k² = 9.', '5 · 9 = 45 cm².'], u='cm²'),
    ],
    10: [
        num('Distancia entre A(1, 2) y B(4, 6).', 5, ['|AB| = √((x₂ − x₁)² + (y₂ − y₁)²).'], ['AB = (3, 4).', '√(9 + 16) = √25 = 5.']),
        num('Punto medio de A(2, −4) y B(6, 8). Escribe sus coordenadas.', [4, 2], ['Media de las x y media de las y.'], ['x = (2 + 6)/2 = 4.', 'y = (−4 + 8)/2 = 2.'], lab=['x', 'y']),
        num('Una recta tiene pendiente 2. ¿Qué pendiente tiene una perpendicular?', -0.5, ['m · m\' = −1.'], ['m\' = −1/2 = −0,5.']),
    ],
    11: [
        num('Calcula la media de <b>4, 7, 7, 8, 9</b>.', 7, ['Suma y divide entre 5.'], ['4 + 7 + 7 + 8 + 9 = 35.', '35 / 5 = 7.']),
        num('Datos: <b>2, 4, 4, 4, 6</b>, media 4. Calcula la varianza.', 1.6, ['Media de los cuadrados de las desviaciones.'], ['Desviaciones: −2, 0, 0, 0, 2.', 'Cuadrados: 4, 0, 0, 0, 4 → suma 8.', 'Varianza = 8/5 = 1,6.']),
        opc('Si al aumentar una variable la otra tiende a disminuir, la correlación es…', ['negativa', 'positiva', 'nula'], 0, ['Van en sentidos opuestos.'], ['Correlación negativa (inversa).']),
    ],
    12: [
        num('Se lanzan dos dados. ¿Probabilidad de que la suma sea 7? (fracción)', 6 / 36, ['Hay 36 casos posibles.', 'Cuenta las parejas que suman 7.'],
            ['Favorables: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1): 6.', 'P = 6/36 = 1/6.'], tol=1e-4),
        num('Una urna tiene 3 bolas rojas y 2 azules. Sacas dos <b>sin reemplazo</b>. ¿P(las dos rojas)?', 0.3, ['Multiplica a lo largo de la rama: 3/5 · 2/4.'], ['P = 3/5 · 2/4 = 6/20 = 0,3.'], tol=1e-4),
        num('¿De cuántas formas se pueden sentar 4 personas en 4 sillas?', 24, ['Importa el orden y están todas: permutaciones.'], ['P₄ = 4! = 4 · 3 · 2 · 1 = 24.']),
    ],
}
