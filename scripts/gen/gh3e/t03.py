from svgs import *
from ._fig import tabla


def figs():
    rows = [('Casco antiguo', 'plano irregular; catedral, plazas, murallas (Cartagena: teatro romano)', AC), ('Ensanche', 'plano en cuadrícula de los siglos XIX-XX', C2),
            ('Periferia', 'barrios obreros, polígonos, centros comerciales', C3), ('Área metropolitana', 'ciudad central y municipios conectados (Murcia, Molina, Alcantarilla)', C4)]
    f1 = tabla(rows, x2=140, size=12.5, label='Partes de una ciudad')
    rows2 = [('Irregular', 'calles estrechas y tortuosas: origen medieval', AC), ('Ortogonal', 'cuadrícula: ensanches y ciudades planificadas', C2), ('Radiocéntrico', 'calles que salen de un centro y anillos', C3),
             ('Lineal', 'a lo largo de una vía de comunicación', C4)]
    f2 = tabla(rows2, x2=125, size=12.5, label='Tipos de plano urbano')
    return [('La estructura urbana', f1, 'Cada barrio refleja la época en que se construyó.'),
            ('Planos', f2, 'El plano es el dibujo de calles, plazas y manzanas.')]


T = dict(
    n=3, id='ciudades', titulo='Las ciudades y el mundo urbano', bloque='Retos del mundo actual', saberes=['A3'],
    objetivo='Definir el espacio urbano, reconocer los tipos de plano y la estructura de una ciudad, explicar el proceso de urbanización y los problemas y retos de las ciudades sostenibles.',
    flash=[
        'Más de la mitad de la humanidad vive en ciudades; en España, cerca del 80 %.',
        'Funciones urbanas: administrativa, comercial, industrial, turística, cultural.',
        'Partes: casco antiguo, ensanche, periferia y área metropolitana.',
        'Megaciudades: más de 10 millones de habitantes (Tokio, Delhi, Shanghái…).',
        'Ciudad sostenible: transporte público y bici, zonas verdes, energía limpia, vivienda accesible.',
    ],
    cero=[
        'Una ciudad es un lugar con mucha población dedicada a la industria y los servicios.',
        'Paseando por tu ciudad puedes leer su historia en sus calles.',
        'Las ciudades crecen porque atraen trabajo y servicios.',
    ],
    fondo=[
        ('La urbanización', r'''<p>Hasta el siglo XIX casi toda la población era rural. Con la industrialización, las ciudades crecieron por el <b>éxodo rural</b>. Hoy los países ricos están muy urbanizados y en Asia y África las ciudades crecen a gran velocidad, a menudo con barrios de chabolas. España tiene dos grandes áreas (Madrid y Barcelona) y una red de ciudades medias; en la Región, Murcia, Cartagena y Lorca son las mayores.</p>'''),
        ('Leer una ciudad', r'''<p>Cartagena es un buen ejemplo: casco antiguo con restos púnicos y romanos, el Arsenal del siglo XVIII, el ensanche de comienzos del XX con edificios modernistas, barrios periféricos y el polo industrial del valle de Escombreras. Murcia creció alrededor del río Segura y de la catedral y hoy forma un área metropolitana con los municipios cercanos.</p>'''),
        ('Problemas y retos', r'''<p>Contaminación, ruido, tráfico, precio de la vivienda, segregación social, islas de calor. Respuestas: <b>transporte público</b> y carriles bici, peatonalización, zonas verdes, rehabilitar viviendas, edificios eficientes y participación vecinal. La Agenda 2030 incluye un objetivo para ciudades sostenibles (ODS 11).</p>
<div class="box trap"><b>Cuidado</b> El tamaño no define por sí solo una ciudad: también importan las funciones y el modo de vida.</div>'''),
    ],
    reel='gh3-t3-ciudades', sim=('plano', '¿Qué barrio es?', 'Lee la descripción y decide a qué parte de la ciudad corresponde.'),
    ejemplos=[
        dict(t='Plano', enun='Un mapa muestra calles estrechas que no forman ángulos rectos alrededor de una catedral. ¿Qué plano es y qué época indica?',
             sol='<p>Crecimiento espontáneo.</p><p class="sol-ok">Irregular; suele indicar un origen medieval.</p>'),
        dict(t='Funciones', enun='Indica dos funciones principales de Cartagena.',
             sol='<p>Piensa en su puerto y su historia.</p><p class="sol-ok">Portuaria e industrial (Escombreras) y turística y cultural (patrimonio romano); también militar (Arsenal).</p>'),
        dict(t='Soluciones', enun='Propón dos medidas para reducir el tráfico en el centro de Murcia.',
             sol='<p>Cambiar el modo de transporte.</p><p class="sol-ok">Mejorar el autobús y el tranvía y ampliar carriles bici; peatonalizar calles del centro.</p>'),
    ],
    test=[
        dict(q='El ensanche suele tener un plano…', o=[
            ('ortogonal', True, 'En cuadrícula.'),
            ('irregular', False, 'Ese es el casco antiguo.'),
            ('lineal', False, 'No.'),
            ('ninguno', False, 'No.')]),
        dict(q='El éxodo rural es…', o=[
            ('el traslado del campo a la ciudad', True, 'Hizo crecer las ciudades.'),
            ('el turismo rural', False, 'No.'),
            ('la vuelta al campo', False, 'Eso es lo contrario.'),
            ('un tipo de plano', False, 'No.')]),
        dict(q='Una megaciudad tiene más de…', o=[
            ('10 millones de habitantes', True, 'Según la ONU.'),
            ('1 millón', False, 'Es una gran ciudad.'),
            ('100 000', False, 'No.'),
            ('500 millones', False, 'No existe ninguna así.')]),
        dict(q='¿Qué medida hace una ciudad más sostenible?', o=[
            ('ampliar el transporte público', True, 'Reduce contaminación.'),
            ('más autovías urbanas', False, 'Aumentan el tráfico.'),
            ('quitar zonas verdes', False, 'No.'),
            ('construir más lejos del centro', False, 'Obliga a usar más el coche.')]),
    ],
    trucos=['Busca tu barrio en un mapa y clasifica su plano.', 'Casco antiguo = historia; ensanche = burguesía; periferia = industria y obreros.', 'ODS 11: ciudades sostenibles.'],
    errores=['Confundir plano y estructura urbana.', 'Pensar que todas las ciudades crecen igual.', 'Olvidar los problemas sociales, no solo ambientales.'],
    videos=[('ISJ5dbIwDF8', 'Las ciudades y sus planos urbanos', 'ProfeGacel')],
    mas=r'''<p>Haz un itinerario fotográfico por tu localidad con cinco paradas que muestren distintas épocas y funciones urbanas. Escribe un pie explicativo para cada foto.</p>''',
)
