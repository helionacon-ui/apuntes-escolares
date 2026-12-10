from svgs import *
from ._fig import tabla


def figs():
    D = [('L', 4), ('M', 6), ('X', 3), ('J', 7), ('V', 5)]
    b = ''
    for i, (d, v) in enumerate(D):
        x = 40 + i * 60
        b += f'<rect x="{x}" y="{170 - v * 20}" width="40" height="{v * 20}" rx="3" fill="{AC}" opacity=".6"/>' + txt(x + 20, 188, d, FG, 14) + txt(x + 20, 162 - v * 20, str(v), AC, 13, 'middle', True)
    b += line(30, 170, 340, 170, FG, 1.5) + line(30, 170, 30, 20, FG, 1.5)
    b += line(30, 170 - 5 * 20, 340, 170 - 5 * 20, C4, 2, '6 4') + txt(34, 64, 'media = 5', C4, 13, 'start', True)
    f1 = svg(350, 200, b, 'Libros leídos por día')
    rows = [('Media', 'suma de datos : número de datos', AC), ('Moda', 'el dato que más se repite', C2), ('Mediana', 'el dato del centro, ordenados', C3), ('Rango', 'dato mayor − dato menor', C4),
            ('Probabilidad', 'casos favorables / casos posibles', C5)]
    f2 = tabla(rows, x2=120, size=14, label='Medidas y probabilidad')
    return [('Un gráfico de barras', f1, 'Libros prestados en la biblioteca de clase: 4 + 6 + 3 + 7 + 5 = 25; 25 : 5 = 5 de media.'),
            ('Resumir los datos', f2, 'Con un dado, sacar un 6 tiene probabilidad 1/6: un caso favorable de seis posibles.')]


T = dict(
    n=12, id='estadistica', titulo='Estadística y probabilidad', bloque='Datos y azar', saberes=['E1', 'E2', 'F2'],
    objetivo='Recoger y organizar datos en tablas, leer e interpretar gráficos, calcular la media, la moda, la mediana y el rango, y expresar la probabilidad de un suceso con una fracción.',
    flash=[
        'Frecuencia: cuántas veces aparece un dato.',
        'Media = suma : número de datos.',
        'Moda: el que más se repite. Mediana: el del centro.',
        'Suceso seguro, posible o imposible.',
        'Probabilidad = casos favorables / casos posibles.',
    ],
    cero=[
        'Una encuesta en clase sobre el deporte favorito da datos para un gráfico.',
        'La media de tus notas resume cómo te va.',
        'Al lanzar una moneda, cara y cruz tienen la misma probabilidad: 1/2.',
    ],
    fondo=[
        ('Recoger y organizar datos', r'''<p>Para hacer un estudio estadístico:</p>
<ol><li>Haz una pregunta: ¿cuál es el deporte favorito de la clase?</li><li>Recoge los datos con una encuesta, de forma respetuosa y escuchando a todos.</li><li>Cuenta cuántas veces sale cada respuesta: su <b>frecuencia</b>.</li><li>Ordénalo en una <b>tabla</b> y dibuja un <b>gráfico</b>.</li></ol>
<p>Los gráficos de <b>barras</b> comparan cantidades; los de <b>líneas</b> muestran cambios en el tiempo (como la temperatura de Murcia cada mes); los de <b>sectores</b> muestran partes de un todo.</p>'''),
        ('Media, moda, mediana y rango', r'''<p>Datos: goles marcados en 6 partidos: 2, 0, 3, 2, 3, 2.</p>
<ul><li><b>Media</b>: (2 + 0 + 3 + 2 + 3 + 2) : 6 = 12 : 6 = <b>2</b>.</li><li><b>Moda</b>: el 2, que sale tres veces.</li><li><b>Mediana</b>: ordenados, 0, 2, 2, 2, 3, 3. Los del centro son 2 y 2: <b>2</b>.</li><li><b>Rango</b>: 3 − 0 = <b>3</b>.</li></ul>
<div class="box trap"><b>Cuidado</b> Para la mediana, ordena primero los datos.</div>'''),
        ('El azar', r'''<p>Un suceso es <b>seguro</b> si pasa siempre (sacar menos de 7 con un dado), <b>imposible</b> si no pasa nunca (sacar un 8) y <b>posible</b> si puede pasar o no (sacar un 5).</p>
<p>La <b>probabilidad</b> se puede escribir como una fracción: casos favorables entre casos posibles. Sacar un número par con un dado: 3/6 = 1/2.</p>'''),
        ('Más probable o menos', r'''<p>En una bolsa hay 3 bolas rojas y 1 azul. Es <b>más probable</b> sacar roja (3/4) que azul (1/4).</p>
<p>Si repites un experimento muchas veces, los resultados se acercan a la probabilidad. ¡Compruébalo con el simulador!</p>'''),
    ],
    reel='m5p-t12-datos', sim=('datos', 'Analiza tus datos', 'Escribe una lista de números separados por comas. Verás el gráfico de barras, la media, la moda, la mediana y el rango.'),
    ejemplos=[
        dict(t='Media', enun='Temperaturas máximas de una semana en Cartagena: 18, 20, 19, 21, 22, 20, 20 °C. Calcula la media.',
             sol='<p>Suma: 140. 140 : 7.</p><p class="sol-ok">20 °C.</p>'),
        dict(t='Moda y mediana', enun='Notas: 5, 7, 6, 9, 7. ¿Cuál es la moda? ¿Y la mediana?',
             sol='<p>Ordenadas: 5, 6, 7, 7, 9.</p><p class="sol-ok">Moda 7; mediana 7.</p>'),
        dict(t='Probabilidad', enun='En una ruleta con 8 sectores iguales, 2 son verdes. ¿Qué probabilidad hay de que salga verde?',
             sol='<p>2 favorables de 8 posibles.</p><p class="sol-ok">2/8 = 1/4.</p>'),
    ],
    test=[
        dict(q='La media de 4, 6 y 8 es…', o=[
            ('6', True, '18 : 3.'),
            ('18', False, 'Esa es la suma.'),
            ('4', False, 'No.'),
            ('8', False, 'No.')]),
        dict(q='En 3, 5, 5, 8, 9, la moda es…', o=[
            ('5', True, 'Es el que más se repite.'),
            ('8', False, 'Aparece una vez.'),
            ('6', False, 'Esa es la media.'),
            ('9', False, 'Es el mayor.')]),
        dict(q='Sacar un 7 con un dado normal es un suceso…', o=[
            ('imposible', True, 'El dado va del 1 al 6.'),
            ('seguro', False, 'No puede salir.'),
            ('posible', False, 'No puede salir.'),
            ('muy probable', False, 'No.')]),
        dict(q='Para ver cómo cambia la temperatura a lo largo del año es mejor un gráfico…', o=[
            ('de líneas', True, 'Muestra la evolución en el tiempo.'),
            ('de sectores', False, 'Sirve para partes de un todo.'),
            ('de puntos sueltos sin orden', False, 'No.'),
            ('ninguno', False, 'Sí hay uno adecuado.')]),
    ],
    trucos=['Comprueba que la media está entre el dato menor y el mayor.', 'Para la mediana, tacha uno por cada lado hasta llegar al centro.'],
    errores=['Calcular la mediana sin ordenar los datos.', 'Dividir entre un número equivocado de datos.', 'Pensar que si salió cara tres veces, ahora «toca» cruz.'],
    videos=[('ytExXjzYY8Q', 'Organizar datos: gráfico de barras y pictograma', 'Patico De Hule'), ('cG0NVVk-C1E', 'Cómo calcular la media, la moda y la mediana', 'Numerable')],
    mas=r'''<p>Haz una encuesta en clase y presenta los resultados en un gráfico con una hoja de cálculo. En ESO estudiarás la regla de Laplace y los diagramas de árbol.</p>''',
)
