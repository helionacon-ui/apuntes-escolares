from svgs import *
from ._fig import tabla, climograma


def figs():
    f1 = climograma('Murcia', label='Climograma de Murcia')
    f2 = climograma('A Coruña', label='Climograma de A Coruña')
    return [('Clima mediterráneo seco: Murcia', f1, 'Datos AEMET 1981-2010. Barras claras: meses secos (P < 2T). Siete meses secos, verano muy caluroso, lluvias escasas con máximos en otoño.'),
            ('Clima oceánico: A Coruña', f2, 'Datos AEMET 1981-2010. Más de 1 000 mm, temperaturas suaves todo el año (amplitud de unos 9 °C) y solo julio y agosto algo secos.')]


T = dict(
    n=3, id='clima', titulo='El clima: factores, elementos y dominios climáticos', bloque='La sostenibilidad del medio físico', saberes=['B2'],
    objetivo='Explicar los factores geográficos y termodinámicos del clima de España, sus elementos, los dominios climáticos, y comentar un climograma con rigor.',
    flash=[
        'Factores geográficos: latitud, situación entre masas de agua y continentes, relieve (altitud, disposición), continentalidad e influencia del mar.',
        'Factores termodinámicos: anticiclón de las Azores, borrascas del frente polar, corriente en chorro, masas de aire; gota fría o DANA en otoño.',
        'Elementos: temperatura (media, amplitud), precipitación (total, régimen), presión, viento, humedad, insolación.',
        'Dominios: oceánico (> 800-1 000 mm, suave), mediterráneo (típico, continentalizado, seco del sureste), de montaña y subtropical canario.',
        'Comentar un climograma: T media, amplitud, P total, régimen estacional, meses secos (P < 2T), y clasificar el clima con su localización.',
    ],
    cero=[
        'El tiempo es lo que pasa hoy; el clima es lo que suele pasar a lo largo de los años.',
        'España tiene climas muy distintos: en Galicia llueve casi cuatro veces más que en Murcia.',
        'El climograma resume un clima en un gráfico: barras azules para la lluvia y una línea para la temperatura.',
    ],
    fondo=[
        ('Factores del clima', r'''<p><b>Geográficos</b>: la <b>latitud</b> (zona templada, entre 36° y 44° N en la Península; Canarias, unos 28° N, subtropical) explica la insolación y los contrastes estacionales; la <b>situación</b> entre el Atlántico y el Mediterráneo y entre Europa y África expone a España a masas de aire muy diferentes; el <b>relieve</b> (altitud media elevada y montañas periféricas) aísla el interior, que se vuelve más continental, y provoca efecto <b>foehn</b> y sombra pluviométrica; el <b>mar</b> suaviza las temperaturas de la costa. <b>Termodinámicos</b>: la circulación general del aire en altura (<b>corriente en chorro</b>) y en superficie. En verano domina el <b>anticiclón de las Azores</b> (estabilidad, calor y sequía); en invierno el chorro baja de latitud y llegan las <b>borrascas</b> del frente polar por el oeste. En otoño, una <b>DANA</b> (depresión aislada en niveles altos, la antigua «gota fría») sobre un Mediterráneo cálido causa lluvias torrenciales en el levante.</p>'''),
        ('Elementos', r'''<p>La <b>temperatura</b> se describe con la media anual, la del mes más frío y del más cálido y la <b>amplitud térmica</b> (diferencia entre ambos): < 10 °C suave (costa), > 18 °C acusada (interior). La <b>precipitación</b> distingue la <b>España húmeda</b> (> 800 mm, norte), la <b>seca</b> (300-800 mm) y la <b>árida</b> (< 300 mm, sureste: Murcia y Almería). Importa su <b>régimen</b> estacional y la irregularidad. Otros elementos: <b>presión</b> (anticiclones y borrascas), <b>viento</b> (cierzo, levante, poniente), <b>humedad</b>, <b>insolación</b> y la <b>aridez</b>: según Gaussen, un mes es seco si P (mm) < 2T (°C).</p>'''),
        ('Dominios climáticos', r'''<p><b>Oceánico</b> (norte y noroeste): lluvias abundantes (> 800-1 000 mm) y regulares, sin sequía estival marcada, temperaturas suaves y amplitud baja. <b>Mediterráneo típico</b> (costa mediterránea y valle del Guadalquivir): 300-800 mm con verano seco, máximos en otoño y primavera, inviernos suaves. <b>Mediterráneo continentalizado</b> (interior): inviernos fríos con heladas, veranos calurosos, amplitud > 18 °C, lluvias escasas o moderadas. <b>Mediterráneo seco o subdesértico</b> (sureste): < 300 mm, muchos meses secos, temperaturas altas; es el de la Región de Murcia y Almería. <b>De montaña</b>: temperaturas que bajan con la altitud y precipitaciones elevadas, a menudo en forma de nieve. <b>Subtropical canario</b>: temperaturas suaves todo el año (amplitud muy baja) y lluvias escasas, más en las vertientes norte por los alisios.</p>'''),
        ('Cómo comentar un climograma', r'''<p>1) <b>Temperaturas</b>: media anual, mes más frío y más cálido, amplitud; ¿hay meses por debajo de 10 °C (invierno frío)? ¿por encima de 22 °C (verano caluroso)? 2) <b>Precipitaciones</b>: total anual (húmeda, seca, árida), distribución por estaciones, meses de máximo. 3) <b>Aridez</b>: meses con P < 2T. 4) <b>Clasificación</b> y <b>localización</b> justificadas. 5) <b>Relación</b> con los factores (latitud, mar, relieve, anticiclones, DANA) y con la vegetación y los ríos.</p>
<div class="box trap"><b>Cuidado</b> En el climograma de Gaussen, la escala de P es el doble que la de T: cuando la barra queda por debajo de la línea, el mes es seco.</div>'''),
    ],
    reel='g-t3-clima', sim=('climograma', 'Comenta un climograma', 'Elige una estación de AEMET o modifica los datos: el simulador dibuja el climograma, calcula la media, la amplitud, el total y los meses secos, y propone un tipo de clima.'),
    ejemplos=[
        dict(t='Climograma de Murcia', enun=r'''<p>Comenta el climograma de Murcia (figura 1: datos AEMET 1981-2010).</p>''',
             sol=r'''<p><b>Temperaturas</b>: media anual de unos 18,6 °C, mes más frío enero (10,6 °C), más cálido agosto (27,6 °C), amplitud 17 °C: inviernos suaves y veranos muy calurosos. <b>Precipitación</b>: unos 297 mm anuales, <b>árida</b>; máximo en otoño (octubre, 36 mm) y mínimo muy marcado en julio (3 mm). <b>Aridez</b>: siete meses secos (abril a octubre). <b>Clima mediterráneo seco o subdesértico</b> del sureste peninsular. Factores: sombra pluviométrica de las Béticas frente a las borrascas atlánticas, influencia del anticiclón de las Azores y de masas de aire africanas; lluvias otoñales torrenciales por DANA.</p>'''),
        dict(t='Comparar', enun=r'''<p>Compara los climogramas de A Coruña y Madrid (Retiro). Datos: A Coruña, 14,8 °C y 1 014 mm; Madrid, 15,0 °C y 421 mm; enero 10,8 y 6,3 °C; agosto 19,6 y 25,1 °C (julio 25,6 °C en Madrid).</p>''',
             sol=r'''<p>Temperatura media parecida, pero <b>amplitud</b> muy distinta: A Coruña unos 9 °C (influencia del mar), Madrid unos 19 °C (continentalidad: interior y altitud). <b>Precipitación</b>: A Coruña es España húmeda (> 1 000 mm, máximo invernal por las borrascas); Madrid es España seca (421 mm, verano seco de cuatro meses). A Coruña: <b>oceánico</b>. Madrid: <b>mediterráneo continentalizado</b>.</p>'''),
        dict(t='DANA', enun=r'''<p>Explica por qué en la Región de Murcia las lluvias más intensas suelen darse en otoño.</p>''',
             sol=r'''<p>En otoño el Mediterráneo conserva el calor del verano y aporta humedad y energía. Si llega una <b>DANA</b> (aire muy frío en altura, desprendido de la circulación general), la diferencia de temperatura provoca una fuerte <b>inestabilidad</b>: nubes de gran desarrollo vertical y lluvias torrenciales en poco tiempo. Ese es el origen de muchas riadas e inundaciones del sureste y de episodios que han afectado al Mar Menor.</p>'''),
    ],
    test=[
        dict(q='Según Gaussen, un mes es seco si…', o=[
            ('P < 2T', True, 'Precipitación en mm menor que el doble de la temperatura en °C.'),
            ('P < T', False, 'No.'),
            ('T > 20 °C', False, 'No.'),
            ('P < 100 mm', False, 'No.')]),
        dict(q='La amplitud térmica es…', o=[
            ('La diferencia entre el mes más cálido y el más frío', True, 'Mide la continentalidad.'),
            ('La temperatura media', False, 'No.'),
            ('La suma de temperaturas', False, 'No.'),
            ('La altitud', False, 'No.')]),
        dict(q='El clima con menos de 300 mm anuales y muchos meses secos es…', o=[
            ('Mediterráneo seco o subdesértico', True, 'Sureste.'),
            ('Oceánico', False, 'Húmedo.'),
            ('Continentalizado', False, 'Más de 300 mm normalmente.'),
            ('De montaña', False, 'No.')]),
        dict(q='En verano, la estabilidad en la Península se debe sobre todo a…', o=[
            ('El anticiclón de las Azores', True, 'Se desplaza al norte.'),
            ('Las borrascas atlánticas', False, 'Dominan en invierno.'),
            ('La DANA', False, 'Inestabilidad otoñal.'),
            ('Los alisios', False, 'Canarias.')]),
    ],
    trucos=['Primero lee los ejes: la escala de lluvia es el doble que la de temperatura.', 'Amplitud < 10 °C: costa; > 18 °C: interior.', 'Siempre termina relacionando el clima con los factores que lo explican.'],
    errores=['Decir «clima mediterráneo» sin matizar (típico, continentalizado o seco).', 'Confundir humedad con precipitación.', 'Llamar «gota fría» a cualquier tormenta: es una DANA con aire frío en altura.'],
    videos=[('27SQo2om4kU', 'Clima. El clima mediterráneo. Climogramas', 'Carlos Mata'), ('u4P_5ipW7B0', 'Los factores del clima (Geografía de España)', 'Francisco Luis Pajuelo Cienfuegos')],
    mas=r'''<p>En <a href="https://www.aemet.es/es/serviciosclimaticos/datosclimatologicos/valoresclimatologicos" rel="noopener" target="_blank">AEMET</a> tienes los valores climatológicos normales de muchas estaciones. Busca la más cercana a tu casa y dibuja su climograma con el simulador.</p>''',
)
