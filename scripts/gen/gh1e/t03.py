from svgs import *
from ._fig import tabla


def figs():
    rows = [('Temperatura', 'termómetro, °C', C4), ('Precipitaciones', 'pluviómetro, mm (= litros/m²)', AC), ('Presión', 'altas (anticiclón) y bajas (borrasca)', C2), ('Viento', 'aire que va de altas a bajas presiones', C3), ('Humedad', 'vapor de agua en el aire', C5)]
    f1 = tabla(rows, x2=130, size=13, label='Elementos del clima')
    rows2 = [('Latitud', 'cuanto más lejos del Ecuador, más frío', AC), ('Altitud', 'unos 6 °C menos cada 1 000 m', C2), ('Distancia al mar', 'el mar suaviza las temperaturas', C3), ('Relieve', 'las montañas frenan las borrascas', C4), ('Corrientes marinas', 'calientan o enfrían las costas', C5)]
    f2 = tabla(rows2, x2=150, size=13, label='Factores del clima')
    return [('Elementos', f1, 'El tiempo es el estado de la atmósfera hoy; el clima, la media de muchos años.'),
            ('Factores', f2, 'Explican por qué cada lugar tiene su clima.')]


T = dict(
    n=3, id='clima', titulo='Tiempo y clima', bloque='Medio físico', saberes=['A4', 'A5'],
    objetivo='Distinguir tiempo y clima, conocer los elementos y factores del clima, leer e interpretar climogramas y explicar el clima de la Región de Murcia y los efectos del cambio climático.',
    flash=[
        'Tiempo: hoy; clima: media de al menos 30 años.',
        'Elementos: temperatura, precipitación, presión, viento, humedad.',
        'Factores: latitud, altitud, distancia al mar, relieve.',
        'Climograma: barras = lluvias; línea = temperaturas.',
        'Mes seco: precipitación < 2 × temperatura.',
    ],
    cero=[
        '«Hoy llueve» es tiempo; «en Murcia llueve poco» es clima.',
        'La AEMET mide el tiempo cada día en cientos de estaciones.',
        'El clima cambia cuando cambian sus factores.',
    ],
    fondo=[
        ('Elementos', r'''<p>La <b>temperatura</b> se mide en °C; la <b>amplitud térmica</b> es la diferencia entre el mes más cálido y el más frío. Las <b>precipitaciones</b> (lluvia, nieve, granizo) se miden en mm. La <b>presión</b> atmosférica: los <b>anticiclones</b> (altas presiones) traen estabilidad y las <b>borrascas</b> (bajas), nubes y lluvia. El <b>viento</b> va de las altas a las bajas presiones.</p>'''),
        ('El climograma', r'''<p>Un <b>climograma</b> representa, mes a mes, las precipitaciones (barras azules) y las temperaturas medias (línea roja). Se usa la regla de que la escala de precipitaciones es el doble que la de temperaturas: cuando la barra queda por debajo de la línea, ese mes es <b>seco</b>. Murcia tiene unos 19 °C de media, veranos muy calurosos y unas lluvias escasas (unos 300 mm) e irregulares, con máximos en otoño.</p>'''),
        ('Cambio climático', r'''<p>El aumento de gases de efecto invernadero eleva la temperatura media del planeta. En la Región se nota en veranos más largos, noches tropicales, temperatura más alta del Mediterráneo y episodios de lluvias torrenciales (DANA) más intensos. Se combate reduciendo emisiones y adaptándose: sombras, ahorro de agua, ciudades más verdes.</p>
<div class="box trap"><b>Cuidado</b> Un invierno frío no desmiente el cambio climático: el clima se mide con medias de muchos años.</div>'''),
    ],
    reel='gh1e-t3-clima', sim=('climograma', 'Construye un climograma', 'Elige una estación meteorológica y modifica la temperatura y la lluvia: verás el climograma, los meses secos y el tipo de clima.'),
    ejemplos=[
        dict(t='Tiempo o clima', enun='¿Tiempo o clima? a) Mañana habrá tormenta en Lorca. b) En Cartagena los inviernos son suaves.',
             sol='<p>Momento concreto o media.</p><p class="sol-ok">a) Tiempo. b) Clima.</p>'),
        dict(t='Amplitud', enun='Mes más cálido 27,6 °C; mes más frío 10,6 °C. Amplitud térmica.',
             sol=r'<p>\(27{,}6-10{,}6\).</p><p class="sol-ok">17 °C.</p>'),
        dict(t='Mes seco', enun='En julio, Murcia tiene 27 °C y 3 mm. ¿Es mes seco?',
             sol=r'<p>\(3 < 2\cdot27=54\).</p><p class="sol-ok">Sí, muy seco.</p>'),
    ],
    test=[
        dict(q='El clima es…', o=[
            ('la media del tiempo durante muchos años', True, 'Al menos 30.'),
            ('el tiempo de hoy', False, 'Eso es el tiempo.'),
            ('la previsión de mañana', False, 'No.'),
            ('solo la temperatura', False, 'No.')]),
        dict(q='Un anticiclón suele traer…', o=[
            ('tiempo estable y seco', True, 'Altas presiones.'),
            ('tormentas', False, 'Eso las borrascas.'),
            ('nieve siempre', False, 'No.'),
            ('huracanes', False, 'No.')]),
        dict(q='Al subir 1 000 m de altitud, la temperatura…', o=[
            ('baja unos 6 °C', True, 'Gradiente térmico.'),
            ('sube 6 °C', False, 'No.'),
            ('no cambia', False, 'No.'),
            ('baja 1 °C', False, 'No.')]),
        dict(q='En un climograma, la línea representa…', o=[
            ('las temperaturas', True, 'Barras: lluvia.'),
            ('las lluvias', False, 'Barras.'),
            ('el viento', False, 'No.'),
            ('la presión', False, 'No.')]),
    ],
    trucos=['Tiempo = hoy; clima = siempre.', 'Barra bajo la línea = mes seco.', 'Alto → frío; costa → suave.'],
    errores=['Confundir tiempo y clima.', 'Leer las barras como temperaturas.', 'Olvidar la amplitud térmica.'],
    videos=[('l9Vm8q9XLuo', 'El climograma: lluvia y temperaturas', 'AreAbiertA')],
    mas=r'''<p>Anota durante dos semanas la temperatura máxima y mínima de tu localidad (de la web de AEMET, sin cuenta) y compáralas con la media del climograma.</p>''',
)
