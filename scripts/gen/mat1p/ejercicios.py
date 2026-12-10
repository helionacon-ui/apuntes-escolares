from ej import *

# Temas 1-4 propios (números hasta el 99); los temas 5-12 son iguales que en 2.º y comparten sus ejercicios.
E = {
    1: [
        num('¿Qué número tiene <b>4 decenas y 3 unidades</b>?', 43,
            ['Las decenas van primero y las unidades después.', 'Escribe 4 y luego 3.'],
            ['4 decenas = 40.', '3 unidades = 3.', '40 + 3 = 43: cuarenta y tres.']),
        huecos('El número 68 tiene [[6]] decenas y [[8]] unidades.',
               ['La cifra de la izquierda son las decenas.'], ['6 decenas = 60.', '8 unidades = 8.', '60 + 8 = 68.']),
        num('¿Qué número va <b>después del 99</b>?', 100,
            ['Es un número muy redondo: tiene tres cifras.'], ['99 + 1 = 100.', 'Diez decenas forman una centena: el cien.']),
    ],
    2: [
        opc('Elige el signo: <b>38 ☐ 83</b>', ['&lt;', '&gt;', '='], 0,
            ['Compara primero las decenas: 3 y 8.'], ['38 tiene 3 decenas y 83 tiene 8.', '3 es menor que 8, así que 38 &lt; 83.']),
        opc('¿Cuál de estos números es <b>par</b>?', ['46', '35', '17', '89'], 0,
            ['Los pares acaban en 0, 2, 4, 6 u 8.'], ['Mira la última cifra de cada uno: 6, 5, 7 y 9.', 'Solo 46 acaba en 6: es par.']),
        num('Continúa la serie: <b>5, 10, 15, 20, …</b>', 25,
            ['¿Cuánto sube cada vez?'], ['La serie sube de 5 en 5.', '20 + 5 = 25.']),
    ],
    3: [
        num('Calcula: <b>23 + 45</b>', 68,
            ['Suma primero las unidades: 3 + 5.', 'Luego las decenas: 2 + 4.'], ['Unidades: 3 + 5 = 8.', 'Decenas: 2 + 4 = 6.', 'Resultado: 68.']),
        num('Calcula con llevada: <b>37 + 25</b>', 62,
            ['7 + 5 = 12: escribes 2 y te llevas 1.', 'En las decenas: 3 + 2 + 1.'],
            ['Unidades: 7 + 5 = 12. Escribo 2 y me llevo 1.', 'Decenas: 3 + 2 + 1 = 6.', 'Resultado: 62.']),
        num('Tengo <b>12 canicas</b> y me dan <b>7</b>. ¿Cuántas tengo ahora?', 19,
            ['Me dan más: hay que sumar.'], ['12 + 7.', '2 + 7 = 9 y queda 1 decena.', 'Tengo 19 canicas.'], u='canicas'),
    ],
    4: [
        num('Calcula: <b>58 − 23</b>', 35,
            ['Resta primero las unidades: 8 − 3.', 'Luego las decenas: 5 − 2.'], ['Unidades: 8 − 3 = 5.', 'Decenas: 5 − 2 = 3.', 'Resultado: 35.']),
        num('Calcula con llevada: <b>42 − 17</b>', 25,
            ['A 2 no le puedo quitar 7: pido una decena y hago 12 − 7.', 'Ahora quedan 3 decenas: 3 − 1.'],
            ['12 − 7 = 5.', 'Decenas: 4 − 1 = 3; 3 − 1 = 2.', 'Resultado: 25. Prueba: 25 + 17 = 42 ✓.']),
        num('Había <b>30 globos</b> y se han explotado <b>8</b>. ¿Cuántos quedan?', 22,
            ['Si se explotan, hay menos: resta.'], ['30 − 8.', '10 − 8 = 2 y quedan 2 decenas.', 'Quedan 22 globos.'], u='globos'),
    ],
}
