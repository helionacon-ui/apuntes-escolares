from svgs import *
from ._fig import tabla


def figs():
    P = Plot(430, 290, (0, 42), (0, 14), pad=38)
    P.axes(xt=[10, 20, 30, 40], yt=[4, 8, 12], xl='edad', yl='fᵢ')
    for (a, f, c) in [(0, 4, AC), (10, 10, C2), (20, 12, C3), (30, 4, C4)]:
        P.rect(a, 0, 10, f, c, .35, c)
        P.label(a + 5, f + 0.6, str(f), c, 13)
    P.seg(20.33, 0, 20.33, 13.5, C6, 2.5, '5 4'); P.label(19.6, 13.2, 'x̄ ≈ 20,3', C6, 13, 'end')
    f1 = P.render('Histograma de edades agrupadas en intervalos de 10 años')
    rows = [('Media', 'x̄ = Σxᵢfᵢ / N', AC), ('Mediana', 'valor central (50 %)', C2), ('Moda', 'valor más frecuente', C3), ('Varianza', 'σ² = Σxᵢ²fᵢ / N − x̄²', C4),
            ('Desviación típica', 'σ = √varianza', C5), ('Coef. de variación', 'CV = σ / x̄', C6)]
    f2 = tabla(rows, x2=160, size=13, label='Medidas estadísticas')
    return [('Histograma', f1, 'Con datos agrupados se usa la marca de clase (el centro de cada intervalo).'),
            ('Parámetros', f2, 'El CV permite comparar la dispersión de datos con medias distintas.')]


T = dict(
    n=9, id='descriptiva', titulo='Estadística unidimensional', bloque='Estadística', saberes=['D1', 'D5'],
    objetivo='Organizar datos en tablas de frecuencias, elegir el gráfico adecuado, calcular medidas de centralización, posición y dispersión, e interpretar críticamente estadísticas de los medios.',
    flash=[
        r'Media \(\bar x=\frac{\sum x_if_i}{N}\); con intervalos, \(x_i\) es la marca de clase.',
        'Mediana: deja la mitad de los datos a cada lado; no le afectan los valores extremos.',
        r'Varianza \(\sigma^2=\frac{\sum x_i^2f_i}{N}-\bar x^2\); desviación típica \(\sigma=\sqrt{\sigma^2}\).',
        r'Coeficiente de variación \(CV=\frac{\sigma}{\bar x}\): compara dispersiones.',
        'Cuartiles Q₁, Q₂ = mediana, Q₃; rango intercuartílico Q₃ − Q₁.',
    ],
    cero=[
        'La estadística resume muchos datos en unos pocos números y gráficos.',
        'La media dice el valor típico; la desviación típica, cuánto se alejan los datos de ella.',
        'Un mismo dato puede contarse de forma engañosa: hay que leer los gráficos con cuidado.',
    ],
    fondo=[
        ('Población, muestra y variables', r'''<p>La <b>población</b> es el conjunto completo que se estudia; la <b>muestra</b>, la parte que se observa. Las variables pueden ser <b>cualitativas</b> (color, partido votado) o <b>cuantitativas</b>, discretas (número de hermanos) o continuas (estatura). Se organizan en tablas con frecuencias absolutas \(f_i\), relativas \(h_i=f_i/N\) y acumuladas.</p>'''),
        ('Gráficos', r'''<p>Diagrama de <b>barras</b> para cualitativas y discretas; <b>histograma</b> para continuas agrupadas en intervalos; <b>sectores</b> para porcentajes de un total; <b>polígono de frecuencias</b> y <b>diagrama de caja</b> (con cuartiles) para comparar distribuciones. Un eje vertical que no empieza en 0 puede exagerar diferencias pequeñas: es un truco habitual en los medios.</p>'''),
        ('Centralización y posición', r'''<p>La <b>media</b> usa todos los datos pero le afectan mucho los extremos; la <b>mediana</b> no: por eso el sueldo mediano describe mejor a la mayoría que el sueldo medio, que suben unos pocos sueldos muy altos. La <b>moda</b> es el valor más repetido. Los <b>cuartiles</b> y <b>percentiles</b> dividen los datos ordenados en partes iguales: estar en el percentil 80 de altura significa que el 80 % mide menos.</p>'''),
        ('Dispersión', r'''<p>El <b>rango</b> es máximo menos mínimo. La <b>varianza</b> y la <b>desviación típica</b> miden cuánto se separan los datos de la media. El <b>coeficiente de variación</b> \(CV=\sigma/\bar x\) compara la dispersión de variables con medias o unidades distintas. Las calculadoras científicas tienen el modo estadístico (SD o STAT) que da \(\bar x\) y \(\sigma\) directamente.</p>
<div class="box trap"><b>Cuidado</b> En la fórmula de la varianza se resta \(\bar x^2\) al final, no a cada dato al cuadrado.</div>'''),
    ],
    reel='c1-t9-descriptiva', sim=('descriptiva', 'Calcula media, mediana y desviación', 'Mueve los valores de diez datos: verás la media, la mediana, la desviación típica y cómo un dato extremo mueve la media pero no la mediana.'),
    ejemplos=[
        dict(t='Datos sueltos', enun='Notas de un grupo: 5, 6, 6, 7, 7, 7, 8, 9, 10. Calcula media, mediana, moda y desviación típica.',
             sol=r'''<p>\(\bar x=\frac{65}{9}\approx7{,}22\). Mediana (dato 5.º): 7. Moda: 7.</p><p>\(\sigma^2=\frac{489}{9}-7{,}22^2\approx2{,}17\Rightarrow\sigma\approx1{,}47\).</p><p class="sol-ok">\(\bar x\approx7{,}22\), Me = 7, Mo = 7, \(\sigma\approx1{,}47\).</p>'''),
        dict(t='Datos agrupados', enun='Edades de los socios de un club: [0, 10): 4; [10, 20): 10; [20, 30): 12; [30, 40): 4. Calcula la media y la desviación típica.',
             sol=r'''<p>Marcas 5, 15, 25, 35; \(N=30\). \(\bar x=\frac{20+150+300+140}{30}=\frac{610}{30}\approx20{,}33\).</p><p>\(\sum x_i^2f_i=100+2250+7500+4900=14750\); \(\sigma^2=\frac{14750}{30}-20{,}33^2\approx78{,}2\).</p><p class="sol-ok">\(\bar x\approx20{,}3\) años, \(\sigma\approx8{,}8\) años.</p>'''),
        dict(t='Comparar dispersión', enun='Los alumnos de 1.º tienen una altura media de 168 cm con σ = 8 cm y un peso medio de 60 kg con σ = 9 kg. ¿Qué variable es más dispersa?',
             sol=r'''<p>\(CV_{\text{altura}}=\frac8{168}\approx0{,}048\); \(CV_{\text{peso}}=\frac9{60}=0{,}15\).</p><p class="sol-ok">El peso es bastante más disperso (15 % frente a 4,8 %).</p>'''),
    ],
    test=[
        dict(q='En un barrio, la mayoría cobra unos 1500 € y unos pocos más de 10 000 €. ¿Qué describe mejor el sueldo típico?', o=[('la mediana', True, 'No le afectan los extremos.'), ('la media', False, 'La suben los sueldos altos.'), ('el rango', False, 'Es de dispersión.'), ('la varianza', False, 'No.')]),
        dict(q='Para datos continuos agrupados se usa…', o=[('un histograma', True, 'Barras pegadas por intervalos.'), ('un diagrama de sectores', False, 'Mejor para partes de un todo.'), ('un pictograma', False, 'No.'), ('una tabla de doble entrada', False, 'Es para dos variables.')]),
        dict(q=r'Si \(\bar x=10\) y \(\sigma=2\), el CV es…', o=[('0,2', True, '2/10.'), ('5', False, 'Al revés.'), ('20', False, 'No.'), ('12', False, 'No.')]),
        dict(q='La marca de clase de [20, 30) es…', o=[('25', True, 'El punto medio.'), ('20', False, 'Es el extremo.'), ('30', False, 'No.'), ('10', False, 'Es la amplitud.')]),
    ],
    trucos=['Organiza una tabla con xᵢ, fᵢ, xᵢfᵢ y xᵢ²fᵢ.', 'Usa el modo estadístico de la calculadora para comprobar.', 'Mira dónde empieza el eje de un gráfico.'],
    errores=['Calcular la mediana sin ordenar los datos.', 'Usar los extremos del intervalo en lugar de la marca de clase.', 'Olvidar la raíz al pasar de varianza a desviación típica.'],
    videos=[('eT9wXeBOkkc', 'Estadística unidimensional: introducción', 'Camilo Quijada')],
    mas=r'''<p>El INE y el CREM publican datos de la Región de Murcia (paro, renta, población por edades). Haz un diagrama de caja con la edad media de varios municipios y compara costa e interior.</p>''',
)
