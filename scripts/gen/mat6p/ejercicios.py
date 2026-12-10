from ej import *

E = {
    1: [
        num('Escribe con cifras: <b>tres millones cuatrocientos mil veinte</b>.', 3400020,
            ['Millones: 3. Millares: 400. Unidades: 020.', 'Agrupa de tres en tres: 3 | 400 | 020.'], ['3 millones → 3 000 000.', '400 mil → 400 000.', 'veinte → 20.', 'Total: 3 400 020.']),
        num('Escribe en cifras el número romano <b>MCMXCIV</b>.', 1994,
            ['M = 1000, CM = 900, XC = 90, IV = 4.', 'Una letra menor delante de una mayor resta.'], ['M = 1 000.', 'CM = 1 000 − 100 = 900.', 'XC = 100 − 10 = 90.', 'IV = 5 − 1 = 4.', '1 000 + 900 + 90 + 4 = 1 994.']),
        num('Por la mañana hay <b>−3 °C</b> y a mediodía la temperatura sube <b>8 grados</b>. ¿Qué temperatura hace?', 5,
            ['Desde −3, sube 3 para llegar a 0 y luego lo que falte.'], ['De −3 a 0 suben 3 grados.', 'Faltan 8 − 3 = 5 grados más.', 'Hace 5 °C.'], u='°C'),
    ],
    2: [
        num('Calcula respetando la jerarquía: <b>18 − 3 × 4 + 2</b>', 8, ['Primero la multiplicación.'], ['3 × 4 = 12.', '18 − 12 + 2 = 8.']),
        num('Calcula: <b>(5 + 3)² − 2³</b>', 56, ['Primero el paréntesis, luego las potencias.'], ['5 + 3 = 8.', '8² = 64 y 2³ = 8.', '64 − 8 = 56.']),
        num('Usa la distributiva para calcular <b>7 × 23</b> mentalmente.', 161, ['7 × 23 = 7 × 20 + 7 × 3.'], ['7 × 20 = 140.', '7 × 3 = 21.', '140 + 21 = 161.']),
    ],
    3: [
        opc('¿Cuál de estos números es <b>primo</b>?', ['29', '27', '21', '39'], 0, ['Prueba a dividir entre 2, 3, 5…', 'Suma las cifras para ver si es múltiplo de 3.'],
            ['27 = 3 × 9; 21 = 3 × 7; 39 = 3 × 13.', '29 solo se divide entre 1 y 29: es primo.']),
        num('Un autobús sale cada <b>12 minutos</b> y otro cada <b>18 minutos</b>. Si salen juntos a las 9:00, ¿cuántos minutos después vuelven a coincidir?', 36,
            ['Busca el mínimo común múltiplo de 12 y 18.'], ['Múltiplos de 12: 12, 24, 36…', 'Múltiplos de 18: 18, 36…', 'm.c.m.(12, 18) = 36 minutos.'], u='min'),
        vf('Criterios de divisibilidad: ¿es divisible?', [('135 entre 5', True), ('135 entre 3', True), ('135 entre 2', False), ('240 entre 10', True)],
           ['5: acaba en 0 o 5. 3: la suma de cifras es múltiplo de 3.'], ['135 acaba en 5 → divisible por 5.', '1 + 3 + 5 = 9 → divisible por 3.', '135 es impar → no por 2.', '240 acaba en 0 → por 10.']),
    ],
    4: [
        num('Calcula: <b>3/8 + 2/8</b> (escribe la fracción, por ejemplo 1/2).', 5 / 8, ['Mismo denominador: suma los numeradores.'], ['3 + 2 = 5.', 'Resultado: 5/8.'], tol=0.001),
        num('¿Cuánto es <b>3/4 de 120</b>?', 90, ['120 : 4 y luego × 3.'], ['120 : 4 = 30.', '30 × 3 = 90.']),
        num('Escribe <b>3/5</b> como número decimal.', 0.6, ['Divide el numerador entre el denominador.'], ['3 : 5 = 0,6.']),
    ],
    5: [
        orden('Ordena de menor a mayor.', ['2,09', '2,1', '2,15', '2,5'], ['Iguala las cifras decimales: 2,090; 2,100…'], ['2,090 < 2,100 < 2,150 < 2,500.']),
        num('Calcula: <b>3,75 × 100</b>', 375, ['Por 100, la coma se mueve dos lugares a la derecha.'], ['3,75 → 375,0.']),
        num('Compro 3 cuadernos de <b>1,85 €</b>. ¿Cuánto pago?', 5.55, ['Multiplica 1,85 × 3.'], ['1,85 × 3 = 5,55 €.'], u='€'),
    ],
    6: [
        num('¿Cuánto es el <b>15 %</b> de 80?', 12, ['80 × 15 : 100.'], ['80 × 15 = 1 200.', '1 200 : 100 = 12.']),
        num('Unas zapatillas cuestan <b>60 €</b> con un <b>20 %</b> de descuento. ¿Cuánto pagas?', 48, ['Calcula el descuento y réstalo.'], ['20 % de 60 = 12 €.', '60 − 12 = 48 €.'], u='€'),
        num('Si <b>3 kg</b> de naranjas cuestan <b>4,50 €</b>, ¿cuánto cuestan <b>5 kg</b>?', 7.5, ['Regla de tres: busca el precio de 1 kg.'], ['1 kg = 4,50 : 3 = 1,50 €.', '5 kg = 1,50 × 5 = 7,50 €.'], u='€'),
    ],
    7: [
        num('¿Cuántos centímetros son <b>3,5 m</b>?', 350, ['De m a cm bajas dos escalones: × 100.'], ['3,5 × 100 = 350 cm.'], u='cm'),
        num('¿Cuántos litros son <b>2 500 mL</b>?', 2.5, ['De mL a L subes tres escalones: : 1 000.'], ['2 500 : 1 000 = 2,5 L.'], u='L'),
        num('Un campo mide <b>3 ha</b>. ¿Cuántos m² son?', 30000, ['1 ha = 10 000 m².'], ['3 × 10 000 = 30 000 m².'], u='m²'),
    ],
    8: [
        num('Un tren sale a las <b>10:45</b> y el viaje dura <b>2 h 35 min</b>. ¿A qué hora llega?', [13, 20],
            ['Suma horas con horas y minutos con minutos.', 'Si pasas de 60 minutos, sube una hora.'], ['10 h + 2 h = 12 h.', '45 min + 35 min = 80 min = 1 h 20 min.', '12 h + 1 h 20 min = 13:20.'], lab=['hora', 'minutos']),
        num('¿Cuántos segundos hay en <b>1 hora</b>?', 3600, ['60 minutos × 60 segundos.'], ['60 × 60 = 3 600 s.'], u='s'),
        num('Dos ángulos de un ángulo llano son <b>125°</b> y <b>x</b>. ¿Cuánto vale x?', 55, ['Un ángulo llano mide 180°.'], ['180 − 125 = 55°.'], u='°'),
    ],
    9: [
        num('Calcula la longitud de una circunferencia de <b>10 cm de diámetro</b> (usa 3,14).', 31.4, ['L ≈ 3,14 × diámetro.'], ['3,14 × 10 = 31,4 cm.'], u='cm'),
        rel('Clasifica cada triángulo por sus ángulos.', [('un ángulo de 90°', 'rectángulo'), ('un ángulo de 120°', 'obtusángulo'), ('tres ángulos de 60°', 'acutángulo')],
            ['Obtuso: más de 90°.'], ['90°: rectángulo.', '120°: obtusángulo.', 'Todos agudos: acutángulo.']),
        num('Perímetro de un hexágono regular de <b>7 cm</b> de lado:', 42, ['Tiene 6 lados iguales.'], ['6 × 7 = 42 cm.'], u='cm'),
    ],
    10: [
        num('Área de un triángulo de base <b>10 cm</b> y altura <b>6 cm</b>:', 30, ['base × altura : 2.'], ['10 × 6 = 60.', '60 : 2 = 30 cm².'], u='cm²'),
        num('Área de un círculo de <b>radio 5 cm</b> (usa 3,14):', 78.5, ['3,14 × r × r.'], ['5 × 5 = 25.', '3,14 × 25 = 78,5 cm².'], u='cm²'),
        num('Una habitación en forma de L: un rectángulo de 4 × 3 m y otro de 2 × 2 m. ¿Área total?', 16, ['Calcula cada trozo y suma.'], ['4 × 3 = 12 m².', '2 × 2 = 4 m².', '12 + 4 = 16 m².'], u='m²'),
    ],
    11: [
        num('Volumen de una caja de <b>20 cm × 10 cm × 5 cm</b>:', 1000, ['largo × ancho × alto.'], ['20 × 10 × 5 = 1 000 cm³ (¡1 litro!).'], u='cm³'),
        num('¿Cuántos litros caben en una pecera de <b>4 dm³</b>?', 4, ['1 dm³ = 1 L.'], ['4 dm³ = 4 L.'], u='L'),
        vf('¿Es un poliedro?', [('el cubo', True), ('la pirámide', True), ('el cilindro', False), ('la esfera', False)], ['Poliedro: todas sus caras planas.'], ['Cubo y pirámide: caras planas.', 'Cilindro y esfera: cuerpos redondos.']),
    ],
    12: [
        num('Notas: <b>6, 8, 7, 9, 5</b>. Calcula la media.', 7, ['Suma todas y divide entre cuántas hay.'], ['6 + 8 + 7 + 9 + 5 = 35.', '35 : 5 = 7.']),
        num('Con los mismos datos (6, 8, 7, 9, 5), ¿cuál es la mediana?', 7, ['Ordénalos y busca el del centro.'], ['Ordenados: 5, 6, 7, 8, 9.', 'El del centro es 7.']),
        num('En una bolsa hay <b>3 bolas rojas</b> y <b>5 azules</b>. ¿Probabilidad de sacar roja? (escribe una fracción)', 3 / 8, ['Casos favorables / casos posibles.'], ['Favorables: 3. Posibles: 3 + 5 = 8.', 'P = 3/8.'], tol=0.001),
    ],
}
