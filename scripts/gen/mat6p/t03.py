from svgs import *
from ._fig import tabla

PRIMOS = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47}


def figs():
    rows = [('Entre 2', 'acaba en 0, 2, 4, 6 u 8', AC), ('Entre 3', 'la suma de sus cifras es múltiplo de 3', C2), ('Entre 5', 'acaba en 0 o en 5', C3), ('Entre 10', 'acaba en 0', C4), ('Entre 9', 'la suma de sus cifras es múltiplo de 9', C5)]
    f1 = tabla(rows, x2=100, size=13.5, label='Criterios de divisibilidad')
    b = ''
    for k in range(1, 51):
        f, c = divmod(k - 1, 10)
        x, y = 8 + c * 40, 8 + f * 40
        p = k in PRIMOS
        b += f'<rect x="{x}" y="{y}" width="36" height="36" rx="6" fill="{C6 if p else LN}" opacity="{.35 if p else .35}"/>'
        b += txt(x + 18, y + 24, str(k), C6 if p else MU, 15, 'middle', p)
    f2 = svg(410, 210, b, 'Números primos hasta 50')
    return [('¿Se puede dividir?', f1, '1 236 es divisible entre 2 (acaba en 6) y entre 3 (1 + 2 + 3 + 6 = 12).'),
            ('Primos hasta el 50', f2, 'En verde, los 15 números primos menores que 50. El 1 no es primo ni compuesto.')]


T = dict(
    n=3, id='multiplos-divisores', titulo='Múltiplos, divisores y números primos', bloque='Números', saberes=['A3', 'D2'],
    objetivo='Calcular múltiplos y divisores de un número, aplicar los criterios de divisibilidad, distinguir números primos y compuestos y resolver problemas de repartos y coincidencias.',
    flash=[
        'Múltiplos de 6: 6, 12, 18, 24… (la tabla del 6).',
        'Divisores de 12: 1, 2, 3, 4, 6 y 12.',
        'Primo: solo tiene dos divisores, el 1 y él mismo.',
        'Criterios: 2 (par), 3 (suma de cifras), 5 (acaba en 0 o 5), 10 (acaba en 0).',
        'Mínimo común múltiplo: cuándo vuelven a coincidir. Máximo común divisor: el trozo más grande igual.',
    ],
    cero=[
        'Si tienes 12 cromos, puedes hacer montones iguales de 1, 2, 3, 4, 6 o 12: esos son los divisores de 12.',
        'Con 13 cromos solo puedes hacer un montón de 13 o 13 montones de 1: el 13 es primo.',
        'La criba de Eratóstenes es un algoritmo: una receta de pasos para encontrar primos.',
    ],
    fondo=[
        ('Múltiplos y divisores', r'''<p>Un <b>múltiplo</b> de un número se obtiene al multiplicarlo por 1, 2, 3, 4… Los múltiplos de 7 son 7, 14, 21, 28… y no se acaban nunca.</p>
<p>Un <b>divisor</b> de un número lo divide de forma exacta (resto 0). Los divisores de 18 son 1, 2, 3, 6, 9 y 18.</p>
<div class="box key"><b>Idea clave</b> Si 18 es múltiplo de 6, entonces 6 es divisor de 18. Son dos formas de decir lo mismo.</div>'''),
        ('Criterios de divisibilidad', r'''<p>Permiten saber si una división es exacta sin hacerla:</p>
<ul><li><b>2</b>: el número acaba en cifra par.</li><li><b>3</b>: la suma de sus cifras es múltiplo de 3.</li><li><b>5</b>: acaba en 0 o en 5.</li><li><b>10</b>: acaba en 0.</li></ul>
<p>Ejemplo: 2 025 es divisible entre 3 (2 + 0 + 2 + 5 = 9) y entre 5 (acaba en 5), pero no entre 2.</p>'''),
        ('Primos y compuestos', r'''<p>Un número es <b>primo</b> si solo tiene dos divisores: 2, 3, 5, 7, 11, 13… Es <b>compuesto</b> si tiene más: 9 tiene 1, 3 y 9.</p>
<p><b>Criba de Eratóstenes</b>, un algoritmo de hace más de 2 000 años:</p>
<ol><li>Escribe los números del 2 al 100.</li><li>Rodea el 2 y tacha todos sus múltiplos.</li><li>Rodea el siguiente número sin tachar y tacha sus múltiplos.</li><li>Repite hasta el final. Los rodeados son primos.</li></ol>'''),
        ('Coincidencias y repartos', r'''<p>Dos autobuses salen juntos de la plaza de España de Cartagena. Uno pasa cada 12 minutos y otro cada 18. Múltiplos de 12: 12, 24, <b>36</b>… Múltiplos de 18: 18, <b>36</b>… Vuelven a coincidir a los <b>36 minutos</b>: es el <b>mínimo común múltiplo</b>.</p>
<p>Si quieres cortar dos cintas de 24 cm y 36 cm en trozos iguales lo más largos posible, busca el mayor divisor común: <b>12 cm</b>. Es el <b>máximo común divisor</b>.</p>'''),
    ],
    reel='m6p-t3-primos', sim=('criba', 'Criba de Eratóstenes', 'Pulsa un número para tachar todos sus múltiplos. Los que quedan sin tachar son primos.'),
    ejemplos=[
        dict(t='Divisores', enun='Escribe todos los divisores de 30.',
             sol='<p>Busca parejas que multiplicadas den 30: 1 × 30, 2 × 15, 3 × 10, 5 × 6.</p><p class="sol-ok">1, 2, 3, 5, 6, 10, 15 y 30.</p>'),
        dict(t='Coincidir', enun='Un faro da un destello cada 4 segundos y otro cada 6. Si coinciden ahora, ¿cuándo vuelven a coincidir?',
             sol='<p>Múltiplos de 4: 4, 8, 12… Múltiplos de 6: 6, 12…</p><p class="sol-ok">A los 12 segundos.</p>'),
        dict(t='Repartir', enun='Hay 20 naranjas y 30 limones. Queremos bolsas iguales con lo máximo posible de cada fruta y sin que sobre nada. ¿Cuántas bolsas?',
             sol='<p>Divisores comunes de 20 y 30: 1, 2, 5, 10. El mayor es 10.</p><p class="sol-ok">10 bolsas con 2 naranjas y 3 limones.</p>'),
    ],
    test=[
        dict(q='¿Cuál de estos números es primo?', o=[
            ('31', True, 'Solo es divisible entre 1 y 31.'),
            ('21', False, '21 = 3 × 7.'),
            ('27', False, '27 = 3 × 9.'),
            ('51', False, '51 = 3 × 17: 5 + 1 = 6, múltiplo de 3.')]),
        dict(q='¿Cuál es divisible entre 3?', o=[
            ('1 245', True, '1 + 2 + 4 + 5 = 12.'),
            ('1 243', False, 'Sus cifras suman 10.'),
            ('1 001', False, 'Sus cifras suman 2.'),
            ('2 222', False, 'Sus cifras suman 8.')]),
        dict(q='¿Cuál es un divisor de 24?', o=[
            ('8', True, '24 : 8 = 3, exacta.'),
            ('48', False, 'Ese es un múltiplo.'),
            ('5', False, '24 : 5 no es exacta.'),
            ('7', False, '24 : 7 no es exacta.')]),
        dict(q='El mínimo común múltiplo de 4 y 10 es…', o=[
            ('20', True, 'Es el primer múltiplo común.'),
            ('40', False, 'Es común, pero no el menor.'),
            ('2', False, 'Ese es el máximo común divisor.'),
            ('14', False, 'No es múltiplo de 4.')]),
    ],
    trucos=['Para buscar divisores, busca parejas: cuando se repiten, ya están todos.', 'Si un número es par y mayor que 2, no es primo.'],
    errores=['Pensar que el 1 es primo.', 'Confundir múltiplo con divisor.', 'Olvidar el propio número en la lista de divisores.'],
    videos=[('oaXwpzoM1Z8', 'Números primos y compuestos, múltiplos y divisores', 'alfonsoeducador')],
    mas=r'''<p>Los ordenadores usan números primos muy grandes para proteger los mensajes. En 1.º de ESO descompondrás números en factores primos para calcular el m.c.m. y el m.c.d. de forma rápida.</p>''',
)
