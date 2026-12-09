from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += line(30, 130, 150, 60, MU, 2) + line(30, 130, 150, 200, MU, 2)
    b += txt(85, 82, '3/5', AC, 13) + txt(85, 185, '2/5', C2, 13)
    b += txt(170, 65, 'R', AC, 16, 'middle', True) + txt(170, 205, 'A', C2, 16, 'middle', True)
    for y0, cA, pr in [(60, AC, ('2/4', '2/4')), (200, C2, ('3/4', '1/4'))]:
        b += line(185, y0, 300, y0 - 35, MU, 2) + line(185, y0, 300, y0 + 35, MU, 2)
        b += txt(240, y0 - 30, pr[0], AC, 12) + txt(240, y0 + 40, pr[1], C2, 12)
        b += txt(315, y0 - 31, 'R', AC, 15, 'middle', True) + txt(315, y0 + 40, 'A', C2, 15, 'middle', True)
    b += txt(345, 30, 'P(RR) = 3/5 · 2/4 = 6/20', FG, 12, 'start') + txt(345, 100, 'P(RA) = 3/5 · 2/4 = 6/20', FG, 12, 'start')
    b += txt(345, 170, 'P(AR) = 2/5 · 3/4 = 6/20', FG, 12, 'start') + txt(345, 240, 'P(AA) = 2/5 · 1/4 = 2/20', FG, 12, 'start')
    f1 = svg(520, 260, b, 'Diagrama de árbol: dos extracciones sin reemplazo de una bolsa con 3 rojas y 2 azules')
    rows = [('Laplace', 'P(A) = casos favorables / casos posibles', AC), ('Contrario', 'P(Ā) = 1 − P(A)', C2), ('Unión', 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)', C3),
            ('Variaciones', 'importa el orden: Vₘ,ₙ = m(m−1)…', C4), ('Permutaciones', 'todos ordenados: n!', C5), ('Combinaciones', 'sin orden: Cₘ,ₙ = Vₘ,ₙ / n!', C6)]
    f2 = tabla(rows, x2=140, size=12.5, label='Probabilidad y combinatoria')
    return [('Diagrama de árbol', f1, 'Se multiplica a lo largo de cada rama; las probabilidades de todas las ramas suman 1.'),
            ('Fórmulas', f2, 'Para contar casos sin escribirlos todos: ¿importa el orden?, ¿se pueden repetir?')]


T = dict(
    n=12, id='probabilidad', titulo='Combinatoria y probabilidad', bloque='Estadística y probabilidad', saberes=['E2', 'F2'],
    objetivo='Contar casos con técnicas de recuento, calcular probabilidades con la regla de Laplace, diagramas de árbol y tablas de contingencia, y distinguir experimentos dependientes e independientes.',
    flash=[
        'Laplace: P(A) = favorables / posibles, si todos los casos son igual de probables.',
        'P(no A) = 1 − P(A). La probabilidad está entre 0 y 1.',
        'En un árbol, se multiplica a lo largo de una rama y se suman las ramas que interesan.',
        'Sin reemplazo, la segunda extracción depende de la primera.',
        'Combinatoria: ¿importa el orden? Variaciones o permutaciones. ¿No? Combinaciones.',
    ],
    cero=[
        'Un experimento aleatorio es aquel cuyo resultado no se puede predecir: tirar un dado.',
        'La probabilidad mide de 0 (imposible) a 1 (seguro) lo fácil que es que algo pase.',
        'Si repites muchas veces, la frecuencia relativa se acerca a la probabilidad.',
    ],
    fondo=[
        ('Recuento', r'''<p>Si se hacen \(k\) elecciones con \(n_1, n_2,\dots\) opciones, hay \(n_1\cdot n_2\cdots\) resultados (principio multiplicativo). Un menú con 3 primeros, 4 segundos y 2 postres permite 24 combinaciones. <b>Permutaciones</b>: ordenar \(n\) objetos, \(n!=n\cdot(n-1)\cdots1\). <b>Variaciones</b>: elegir y ordenar \(n\) de \(m\), \(V_{m,n}=m(m-1)\cdots(m-n+1)\): podios posibles con 8 corredores, \(8\cdot7\cdot6=336\). <b>Combinaciones</b>: elegir sin importar el orden, \(C_{m,n}=\frac{V_{m,n}}{n!}\): grupos de 3 entre 8, \(336/6=56\).</p>'''),
        ('Regla de Laplace', r'''<p>Si todos los resultados son equiprobables, \(P(A)=\frac{\text{favorables}}{\text{posibles}}\). Al lanzar dos dados hay 36 resultados; suman 7 seis de ellos: \(P=\frac{6}{36}=\frac16\). A veces es más fácil el <b>contrario</b>: P(al menos un 6 en dos dados) \(=1-\left(\frac56\right)^2=\frac{11}{36}\).</p>'''),
        ('Árboles y tablas', r'''<p>En experimentos compuestos se dibuja un <b>árbol</b>: en cada rama, la probabilidad condicionada a lo anterior. Sacando dos bolas sin reemplazo de una bolsa con 3 rojas y 2 azules, \(P(\text{dos rojas})=\frac35\cdot\frac24=\frac3{10}\). Si hay reemplazo, los sucesos son <b>independientes</b> y las probabilidades no cambian. Las <b>tablas de contingencia</b> organizan dos características (por ejemplo, curso y si usan bici para ir al instituto) y permiten calcular probabilidades directamente.</p>
<div class="box trap"><b>Cuidado</b> La regla de Laplace solo vale si los casos son igual de probables: «ganar o perder» no son 1/2 cada uno.</div>'''),
    ],
    reel='m2-t12-probabilidad', sim=('dados', 'Lanza dos dados', 'Elige un suceso y lanza muchas veces: la frecuencia relativa se acerca a la probabilidad de Laplace.'),
    ejemplos=[
        dict(t='Laplace', enun=r'Se elige al azar un número del 1 al 30. ¿Probabilidad de que sea múltiplo de 4 o de 6?',
             sol=r'''<p>Múltiplos de 4: 7. De 6: 5. De ambos (12, 24): 2. Favorables \(7+5-2=10\).</p><p class="sol-ok">\(\frac{10}{30}=\frac13\).</p>'''),
        dict(t='Árbol', enun=r'Con la bolsa de 3 rojas y 2 azules, sin reemplazo, ¿probabilidad de sacar una de cada color?',
             sol=r'''<p>\(P(RA)+P(AR)=\frac35\cdot\frac24+\frac25\cdot\frac34=\frac6{20}+\frac6{20}\).</p><p class="sol-ok">\(\frac35\).</p>'''),
        dict(t='Combinatoria', enun=r'Para un viaje de fin de curso a Sierra Espuña, hay que elegir 2 delegados de entre 25 alumnos. ¿Cuántas parejas distintas hay?',
             sol=r'''<p>No importa el orden: \(C_{25,2}=\frac{25\cdot24}{2}\).</p><p class="sol-ok">300 parejas.</p>'''),
    ],
    test=[
        dict(q='Al lanzar un dado, P(sacar un número mayor que 4) es…', o=[
            ('1/3', True, '5 y 6: 2 de 6.'),
            ('1/2', False, 'Solo el 5 y el 6.'),
            ('2/3', False, 'Eso es P(≤ 4).'),
            ('1/6', False, 'Hay dos casos.')]),
        dict(q='¿De cuántas formas se pueden ordenar 4 libros en una estantería?', o=[
            ('24', True, '4! = 24.'),
            ('16', False, 'No es 4².'),
            ('4', False, 'No.'),
            ('10', False, 'No se suman.')]),
        dict(q='Si P(A) = 0,35, P(no A) es…', o=[
            ('0,65', True, '1 − 0,35.'),
            ('0,35', False, 'No.'),
            ('−0,35', False, 'Una probabilidad no es negativa.'),
            ('1,35', False, 'No puede pasar de 1.')]),
        dict(q='Lanzas una moneda dos veces. P(dos caras) =', o=[
            ('1/4', True, '½ · ½; los lanzamientos son independientes.'),
            ('1/2', False, 'Es una de las cuatro posibilidades.'),
            ('1/3', False, 'CC, CX, XC, XX son cuatro casos.'),
            ('2/4', False, 'No.')]),
    ],
    trucos=['Si aparece «al menos uno», calcula el contrario.', 'Comprueba que las ramas de cada nudo del árbol suman 1.', 'Pregúntate: ¿importa el orden? ¿se repite?'],
    errores=['Usar Laplace con casos no equiprobables.', 'Olvidar que sin reemplazo cambia el total.', 'Sumar probabilidades de sucesos no incompatibles sin restar la intersección.'],
    videos=[('hwD-EEfHRU0', 'Diagrama de árbol y probabilidad de experimentos compuestos', 'Matesenelinsti'), ('1D8z3myCemo', 'Regla de Laplace, diagramas de árbol y probabilidad con factoriales', 'BioEster')],
    mas=r'''<p>El problema de Monty Hall: tres puertas, un premio, eliges una y el presentador abre otra vacía. ¿Te conviene cambiar? Simúlalo con tres cartas muchas veces antes de decidir.</p>''',
)
