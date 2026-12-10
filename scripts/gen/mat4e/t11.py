from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 260, (0, 8), (0, 9), pad=34)
    P.axes(xt=[1, 2, 3, 4, 5, 6, 7], yt=[2, 4, 6, 8], xl='nota', yl='alumnos')
    datos = [(3, 2), (4, 4), (5, 7), (6, 8), (7, 5)]
    for x, f in datos:
        P.rect(x - 0.35, 0, 0.7, f, AC, .55)
        P.label(x, f + 0.45, str(f), FG, 12)
    P.seg(5.38, 0, 5.38, 8.6, C4, 2, '5 4'); P.label(5.38, 8.75, 'media 5,38', C4, 12, 'middle', True)
    f1 = P.render('Diagrama de barras de notas con la media marcada')
    rows = [('Media', 'x̄ = Σ xᵢ·fᵢ / N', AC), ('Mediana', 'valor central de los datos ordenados', C2), ('Moda', 'valor más frecuente', C3),
            ('Rango', 'máximo − mínimo', C5), ('Desviación típica', 'σ = √(Σ fᵢ·xᵢ² / N − x̄²)', C4), ('Coef. variación', 'CV = σ / x̄', C6)]
    f2 = tabla(rows, x2=160, size=12.5, label='Parámetros estadísticos')
    return [('Distribución de notas', f1, 'Notas de 26 alumnos: 3 (2), 4 (4), 5 (7), 6 (8) y 7 (5).'),
            ('Parámetros', f2, 'Los de centralización dicen dónde están los datos; los de dispersión, cuánto se separan.')]


T = dict(
    n=11, id='estadistica', titulo='Estadística', bloque='Estadística y probabilidad', saberes=['E1', 'D4'],
    objetivo='Organizar datos en tablas y gráficos, calcular e interpretar parámetros de centralización, posición y dispersión, comparar distribuciones y estudiar la correlación entre dos variables.',
    flash=[
        'Población, muestra, variable cualitativa o cuantitativa (discreta o continua).',
        'Media, mediana y moda: centralización. Rango, varianza y desviación típica: dispersión.',
        'Cuartiles: dividen los datos ordenados en cuatro partes; diagrama de caja.',
        'Coeficiente de variación σ/x̄ para comparar dispersiones de distinta escala.',
        'Nube de puntos: correlación positiva, negativa o nula; correlación no es causalidad.',
    ],
    cero=[
        'La estadística resume muchos datos en unos pocos números y gráficos.',
        'La media es el reparto equitativo; la mediana, el dato del medio.',
        'La dispersión dice si los datos están juntos o muy repartidos.',
    ],
    fondo=[
        ('Tablas y gráficos', r'''<p>Se cuentan las <b>frecuencias absolutas</b> \(f_i\), las relativas \(h_i=f_i/N\) y las acumuladas. Para variables discretas, diagrama de barras; para continuas agrupadas en intervalos, histograma (con la <b>marca de clase</b> como representante de cada intervalo); para cualitativas, diagrama de sectores.</p>'''),
        ('Centralización y posición', r'''<p><b>Media</b>: \(\bar x=\frac{\sum x_if_i}{N}\). Con las notas de la figura, \(\bar x=\frac{6+16+35+48+35}{26}=\frac{140}{26}\approx5,38\). <b>Mediana</b>: con 26 datos, la media de los datos 13.º y 14.º, que son 5 y 6 → 5,5. <b>Moda</b>: 6. Los <b>cuartiles</b> \(Q_1\), \(Q_2\) (mediana) y \(Q_3\) dejan por debajo el 25 %, 50 % y 75 % de los datos; con ellos se dibuja el diagrama de caja. La mediana resiste mejor los datos extremos que la media.</p>'''),
        ('Dispersión', r'''<p><b>Varianza</b>: \(\sigma^2=\frac{\sum f_ix_i^2}{N}-\bar x^2\); <b>desviación típica</b> \(\sigma=\sqrt{\sigma^2}\). El <b>coeficiente de variación</b> \(CV=\sigma/\bar x\) permite comparar: ¿varían más las temperaturas de Cartagena o las de Caravaca? El CV responde aunque las medias sean distintas.</p>'''),
        ('Dos variables', r'''<p>Con pares de datos (horas de estudio, nota) se dibuja una <b>nube de puntos</b>. Si sube una cuando sube la otra, la correlación es positiva; si baja, negativa; si no hay tendencia, nula. La fuerza se mide con el coeficiente \(r\) entre −1 y 1. Que dos variables estén correlacionadas no significa que una cause la otra.</p>
<div class="box trap"><b>Cuidado</b> Para la mediana, los datos deben estar ordenados.</div>'''),
    ],
    reel='m4-t11-estadistica', sim=('descriptiva', 'Estadística descriptiva', 'Escribe tus datos y obtén la tabla, los parámetros y el gráfico.'),
    ejemplos=[
        dict(t='Parámetros', enun=r'Calcula media, mediana y moda de: 4, 7, 7, 8, 9, 10, 4, 7.',
             sol=r'''<p>Ordenados: 4, 4, 7, 7, 7, 8, 9, 10. Media \(\frac{56}{8}=7\). Mediana: media de 4.º y 5.º → 7. Moda 7.</p><p class="sol-ok">Las tres valen 7.</p>'''),
        dict(t='Desviación típica', enun=r'Calcula la desviación típica de 2, 4, 6, 8.',
             sol=r'''<p>\(\bar x=5\). \(\frac{4+16+36+64}{4}-25=30-25=5\). \(\sigma=\sqrt5\).</p><p class="sol-ok">\(\sigma\approx2,24\).</p>'''),
        dict(t='Comparar', enun=r'En el grupo A la media es 6 con σ = 1,2; en el B, 7,5 con σ = 1,2. ¿Cuál es más homogéneo?',
             sol=r'''<p>CV A = 0,20; CV B = 0,16. Menor CV, menos dispersión relativa.</p><p class="sol-ok">El grupo B.</p>'''),
    ],
    test=[
        dict(q='El parámetro que menos afectan los valores extremos es…', o=[
            ('la mediana', True, 'Solo depende del orden.'),
            ('la media', False, 'Un dato extremo la desplaza mucho.'),
            ('el rango', False, 'Depende justo de los extremos.'),
            ('la varianza', False, 'También la afectan.')]),
        dict(q='La mediana de 3, 9, 1, 7, 5 es…', o=[
            ('5', True, 'Ordenados: 1, 3, 5, 7, 9.'),
            ('1', False, 'Hay que ordenar.'),
            ('5,5', False, 'Son 5 datos: hay uno central.'),
            ('7', False, 'No.')]),
        dict(q='«Color de ojos» es una variable…', o=[
            ('cualitativa', True, 'No es un número.'),
            ('cuantitativa discreta', False, 'No se cuenta.'),
            ('cuantitativa continua', False, 'No se mide.'),
            ('bidimensional', False, 'Es una sola.')]),
        dict(q='Si al aumentar x tiende a disminuir y, la correlación es…', o=[
            ('negativa', True, 'Nube descendente.'),
            ('positiva', False, 'Sería ascendente.'),
            ('nula', False, 'Sí hay tendencia.'),
            ('perfecta', False, 'No necesariamente.')]),
    ],
    trucos=['Haz una columna xᵢ·fᵢ y otra xᵢ²·fᵢ: la media y la varianza salen solas.', 'Con la calculadora en modo estadístico, comprueba tus cálculos.', 'Mira primero el gráfico: anticipa si la media será alta o baja.'],
    errores=['Calcular la mediana sin ordenar.', 'Olvidar restar x̄² en la varianza.', 'Deducir causa a partir de una correlación.'],
    videos=[('cG0NVVk-C1E', 'Cómo calcular la media, la moda y la mediana', 'Numerable')],
    mas=r'''<p>El Centro Regional de Estadística de Murcia publica datos abiertos de población, empleo o turismo. Elige una serie y calcula sus parámetros con una hoja de cálculo.</p>''',
)
