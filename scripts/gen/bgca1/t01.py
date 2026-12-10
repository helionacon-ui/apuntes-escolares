from svgs import *
from ._fig import tabla


def figs():
    pasos = ['Observación', 'Pregunta', 'Hipótesis', 'Experimento', 'Análisis', 'Conclusión']
    cs = [MU, C2, AC, C4, C3, C6]
    b = ''
    for i, (t, c) in enumerate(zip(pasos, cs)):
        x = 10 + i * 82
        b += f'<rect x="{x}" y="20" width="74" height="36" rx="8" fill="{c}" opacity=".15" stroke="{c}"/>' + txt(x + 37, 43, t, c, 11, 'middle', True)
        if i < 5:
            b += line(x + 74, 38, x + 82, 38, FG, 1.5)
    b += txt(250, 84, 'Si los datos no apoyan la hipótesis, se reformula y se vuelve a probar', FG, 11, 'middle')
    f1 = svg(505, 100, b, 'Etapas del método científico')
    rows = [('Variable independiente', 'la que cambia el investigador', AC), ('Variable dependiente', 'la que se mide', C4), ('Variables controladas', 'se mantienen iguales', C3),
            ('Grupo control', 'sin el factor estudiado', C2), ('Réplicas', 'repetir para reducir el azar', C6)]
    f2 = tabla(rows, x2=190, size=13, label='Diseño experimental')
    return [('Método', f1, 'La ciencia avanza poniendo a prueba hipótesis.'),
            ('Diseño', f2, 'Un buen experimento cambia una sola variable cada vez.')]


T = dict(
    n=1, id='metodo', titulo='La investigación científica', bloque='Proyecto científico', saberes=['A1'],
    objetivo='Aplicar la metodología científica: formular hipótesis, identificar variables, diseñar experimentos controlados, analizar datos y comunicar resultados.',
    flash=[
        'Hipótesis: explicación provisional que se puede comprobar.',
        'Variable independiente (la que cambias) y dependiente (la que mides).',
        'Grupo control y variables controladas para que la comparación sea justa.',
        'Réplicas y tamaño de muestra suficientes.',
        'Correlación no implica causalidad.',
    ],
    cero=[
        'La ciencia no es una lista de datos sino una forma de preguntar a la naturaleza.',
        'Para saber si algo influye, compara dos grupos que solo se diferencien en ese factor.',
        'Un buen informe permite a otros repetir tu experimento.',
    ],
    fondo=[
        ('Del problema a la hipótesis', r'''<p>Todo empieza con una <b>observación</b> y una <b>pregunta</b>: ¿por qué hay menos peces en el Mar Menor tras las lluvias torrenciales? La <b>hipótesis</b> debe ser contrastable: «el exceso de nutrientes provoca proliferación de algas y falta de oxígeno». De ella se deducen <b>predicciones</b> que se pueden medir.</p>'''),
        ('Diseño experimental', r'''<p>La <b>variable independiente</b> es la que manipulamos (cantidad de nitratos); la <b>dependiente</b>, la que medimos (oxígeno disuelto). Las <b>variables controladas</b> se mantienen constantes (temperatura, luz, volumen). El <b>grupo control</b> no recibe el tratamiento. Se hacen <b>réplicas</b> para que el azar no engañe. En medicina se usan ensayos <b>doble ciego</b> y placebos.</p>'''),
        ('Análisis de datos', r'''<p>Los datos se organizan en tablas y gráficas (la variable independiente en el eje X). Se calculan medias y se valora la dispersión. Una <b>correlación</b> entre dos variables no prueba que una cause la otra: puede haber una tercera variable. Las conclusiones dicen si los datos apoyan o refutan la hipótesis, nunca la «demuestran» del todo.</p>'''),
        ('Comunicación', r'''<p>Un informe científico tiene título, introducción, material y métodos, resultados, discusión, conclusiones y bibliografía. Las revistas usan la <b>revisión por pares</b>. Hay que citar fuentes fiables y desconfiar de afirmaciones sin pruebas.</p>
<div class="box trap"><b>Cuidado</b> Si cambias dos variables a la vez, no sabrás cuál de ellas produjo el efecto.</div>'''),
    ],
    reel='bg1-t1-metodo', sim=('experimento', 'Diseña un experimento', 'Investiga cómo influye la luz en el crecimiento de plantas de pimiento: elige qué cambiar y qué controlar, y mira si tus conclusiones son válidas.'),
    ejemplos=[
        dict(t='Variables', enun='Se riegan tomateras con 0, 50 y 100 mL de agua al día y se mide su altura a las 3 semanas. Identifica las variables.',
             sol=r'''<p class="sol-ok">Independiente: agua; dependiente: altura; controladas: tipo de planta, maceta, luz, temperatura; control: 0 mL.</p>'''),
        dict(t='Correlación', enun='En verano aumentan las ventas de helados y los ahogamientos. ¿Causan los helados ahogamientos?',
             sol=r'''<p class="sol-ok">No: ambas dependen de una tercera variable, el calor (más baños). Correlación no es causalidad.</p>'''),
        dict(t='Hipótesis', enun='Formula una hipótesis contrastable sobre por qué las hojas de un mismo árbol son más grandes en la sombra.',
             sol=r'''<p class="sol-ok">«Las hojas a la sombra desarrollan más superficie para captar la luz escasa»; se puede medir el área de hojas al sol y a la sombra en muchos árboles.</p>'''),
    ],
    test=[
        dict(q='La variable que se mide en un experimento es la…', o=[('dependiente', True, 'Responde al cambio.'), ('independiente', False, 'Se manipula.'), ('controlada', False, 'Constante.'), ('aleatoria', False, 'No.')]),
        dict(q='El grupo control sirve para…', o=[('comparar con el grupo que recibe el tratamiento', True, 'Referencia.'), ('aumentar la muestra', False, 'No.'), ('cambiar dos variables', False, 'No.'), ('nada', False, 'Es esencial.')]),
        dict(q='Una hipótesis debe ser…', o=[('contrastable', True, 'Se puede poner a prueba.'), ('verdadera', False, 'Se comprueba después.'), ('una opinión', False, 'No.'), ('una ley', False, 'No.')]),
        dict(q='La revisión por pares consiste en…', o=[('que otros científicos evalúen el trabajo antes de publicarlo', True, 'Control de calidad.'), ('repetir con un compañero', False, 'No exactamente.'), ('votar', False, 'No.'), ('publicar en redes', False, 'No.')]),
    ],
    trucos=['Pregunta: ¿qué cambio?, ¿qué mido?, ¿qué mantengo igual?', 'Independiente en el eje X.', 'Una sola variable cada vez.'],
    errores=['Confundir variable dependiente e independiente.', 'Sacar conclusiones de un solo dato.', 'Confundir correlación y causalidad.'],
    videos=[('t0gn-Xpo-pE', 'El método científico: teoría', 'Juan Sanmartin')],
    mas=r'''<p>Diseña un experimento casero con semillas de judía: ¿germinan igual con agua del grifo y con agua salada? Escribe el informe.</p>''',
)
