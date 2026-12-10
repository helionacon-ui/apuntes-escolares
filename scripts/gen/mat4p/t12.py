from svgs import *
from ._fig import tabla


def figs():
    datos = [('fútbol', 8, AC), ('baloncesto', 5, C2), ('natación', 6, C3), ('baile', 4, C4)]
    b = line(40, 160, 400, 160, FG, 1.5) + line(40, 20, 40, 160, FG, 1.5)
    for k in range(0, 9, 2):
        y = 160 - k * 16
        b += line(36, y, 400, y, MU, .4) + txt(30, y + 4, str(k), MU, 11, 'end')
    for i, (n, v, c) in enumerate(datos):
        x = 70 + i * 85
        b += f'<rect x="{x}" y="{160 - v * 16}" width="50" height="{v * 16}" fill="{c}" opacity=".75"/>' + txt(x + 25, 178, n, FG, 12) + txt(x + 25, 154 - v * 16, str(v), FG, 12, 'middle', True)
    f1 = svg(420, 190, b, 'Deporte favorito de 4.º B')
    rows = [('Seguro', 'pasará siempre: mañana saldrá el sol', C6), ('Posible', 'puede pasar o no: que llueva', C3), ('Imposible', 'no puede pasar: sacar un 7 con un dado', C4)]
    f2 = tabla(rows, x2=110, size=15, label='Sucesos')
    return [('Un gráfico de barras', f1, 'La moda es el dato que más se repite: aquí, el fútbol.'),
            ('¿Pasará?', f2, 'Con un dado normal, sacar un número del 1 al 6 es seguro.')]


T = dict(
    n=12, id='datos', titulo='Datos, gráficos y azar', bloque='Datos y azar', saberes=['E1', 'E2', 'F2'],
    objetivo='Recoger datos en una tabla de frecuencias, representarlos en pictogramas y gráficos de barras, encontrar la moda y clasificar sucesos en seguros, posibles e imposibles.',
    flash=[
        'Recoger datos: preguntar y contar con palotes.',
        'Tabla de frecuencias: cuántas veces sale cada dato.',
        'Gráfico de barras: cada barra, un dato.',
        'Moda: el dato que más se repite.',
        'Sucesos: seguros, posibles o imposibles.',
    ],
    cero=[
        'Preguntar a la clase su fruta favorita y contar es hacer una encuesta.',
        'Si 8 eligen fútbol y es lo que más se repite, el fútbol es la moda.',
        'Sacar una bola roja de una bolsa con solo bolas azules es imposible.',
    ],
    fondo=[
        ('Recoger y ordenar datos', r'''<p>Para saber algo de un grupo hacemos una <b>encuesta</b>. Anotamos cada respuesta con <b>palotes</b> (||||) y luego los contamos en una <b>tabla de frecuencias</b>: la frecuencia es cuántas veces aparece cada dato.</p>'''),
        ('Gráficos', r'''<p>En un <b>pictograma</b> cada dibujo representa una cantidad. En un <b>gráfico de barras</b>, la altura de cada barra indica la frecuencia; hay que poner título y escribir los números en el eje. La <b>moda</b> es el dato con la barra más alta.</p>'''),
        ('El azar', r'''<p>Un suceso es <b>seguro</b> si pasará siempre, <b>posible</b> si puede pasar o no, e <b>imposible</b> si no puede pasar nunca. Algunos sucesos posibles son más probables que otros: en una bolsa con 9 bolas rojas y 1 azul, es más probable sacar roja.</p>
<div class="box tip"><b>En equipo</b> Haced una encuesta en clase: unos preguntan, otros cuentan y otros dibujan el gráfico.</div>'''),
    ],
    reel='m4p-t12-datos', sim=('datos', 'Analiza tus datos', 'Escribe una lista de números separados por comas. Verás el gráfico de barras y qué dato se repite más.'),
    ejemplos=[
        dict(t='Moda', enun='Edades de un equipo: 9, 10, 9, 9, 10, 11, 9. ¿Cuál es la moda?',
             sol='<p>El 9 aparece 4 veces.</p><p class="sol-ok">La moda es 9.</p>'),
        dict(t='Gráfico', enun='En el gráfico de 4.º B, ¿cuántos alumnos prefieren natación o baile?',
             sol='<p>Natación 6, baile 4.</p><p class="sol-ok">10 alumnos.</p>'),
        dict(t='Azar', enun='En una bolsa hay 3 bolas verdes. ¿Sacar una verde es seguro, posible o imposible?',
             sol='<p>Solo hay verdes.</p><p class="sol-ok">Seguro.</p>'),
    ],
    test=[
        dict(q='La moda es…', o=[
            ('el dato que más se repite', True, 'La barra más alta.'),
            ('el dato más grande', False, 'No.'),
            ('el primer dato', False, 'No.'),
            ('la suma de los datos', False, 'No.')]),
        dict(q='Sacar un 8 con un dado normal es…', o=[
            ('imposible', True, 'Solo tiene del 1 al 6.'),
            ('seguro', False, 'No.'),
            ('posible', False, 'No.'),
            ('muy probable', False, 'No.')]),
        dict(q='Que mañana llueva en Murcia es…', o=[
            ('posible', True, 'Puede pasar o no.'),
            ('seguro', False, 'No lo sabemos.'),
            ('imposible', False, 'Puede llover.'),
            ('ninguno', False, 'Es un suceso posible.')]),
        dict(q='En un gráfico de barras, la altura indica…', o=[
            ('la frecuencia', True, 'Cuántas veces.'),
            ('el color favorito', False, 'No.'),
            ('el orden alfabético', False, 'No.'),
            ('nada', False, 'Sí indica.')]),
    ],
    trucos=['Palotes de 5 en 5: cuatro y uno cruzado.', 'Moda = la que «está de moda», la más repetida.'],
    errores=['Olvidar el título del gráfico.', 'Hacer barras de distinto ancho.', 'Confundir posible con seguro.'],
    videos=[('ytExXjzYY8Q', 'Organizar datos: gráfico de barras y pictograma', 'Patico De Hule')],
    mas=r'''<p>Haz una encuesta en tu familia sobre su comida favorita y dibuja el gráfico de barras.</p>''',
)
