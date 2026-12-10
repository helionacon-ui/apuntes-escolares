from svgs import *
from ._fig import tabla


def figs():
    rows = [('Cambio climático', 'gases de efecto invernadero', C5), ('Pérdida de biodiversidad', 'destrucción de hábitats', C4), ('Contaminación', 'plásticos, nitratos, metales', C3),
            ('Escasez de agua', 'sequía, acuíferos sobreexplotados', C2), ('Desertificación', 'erosión del suelo', MU)]
    f1 = tabla(rows, x2=190, size=13, label='Grandes problemas ambientales')
    rows = [('Reducir', 'consumir menos', C6), ('Reutilizar', 'alargar la vida de los objetos', AC), ('Reciclar', 'convertir residuos en materia prima', C3),
            ('Renovables', 'solar, eólica: la Región tiene mucho sol', C4), ('Espacios protegidos', 'Calblanque, Sierra Espuña', C2)]
    f2 = tabla(rows, x2=170, size=13, label='Soluciones para la sostenibilidad')
    return [('Problemas', f1, 'Muchos problemas están relacionados entre sí.'),
            ('Soluciones', f2, 'Desarrollo sostenible: satisfacer necesidades sin comprometer el futuro.')]


T = dict(
    n=3, id='sostenibilidad', titulo='Impactos ambientales y sostenibilidad', bloque='Ecología y sostenibilidad', saberes=['B2'],
    objetivo='Analizar los principales impactos humanos sobre el medio (cambio climático, pérdida de biodiversidad, contaminación, recursos) y proponer soluciones sostenibles.',
    flash=[
        'Efecto invernadero natural (bueno) frente a su intensificación (cambio climático).',
        'Principales gases: CO₂, metano, óxido nitroso.',
        'Biodiversidad amenazada por pérdida de hábitat, especies invasoras, contaminación.',
        'Economía circular: reducir, reutilizar, reciclar.',
        'Huella ecológica: superficie necesaria para sostener nuestro consumo.',
    ],
    cero=[
        'El ser humano transforma el planeta como ninguna otra especie.',
        'El Mar Menor y la sequía son problemas ambientales cercanos.',
        'Cada hábito de consumo tiene un impacto.',
    ],
    fondo=[
        ('El cambio climático', r'''<p>Los gases de efecto invernadero retienen parte del calor que emite la Tierra; sin ellos, la temperatura media sería de unos −18 °C. Desde la Revolución industrial, la quema de combustibles fósiles y la deforestación han elevado la concentración de CO₂ por encima de 420 ppm, frente a unas 280 ppm antes de 1800. Consecuencias: aumento de temperatura, fenómenos extremos (DANAs más intensas), subida del nivel del mar, acidificación oceánica y desplazamiento de especies.</p>'''),
        ('Biodiversidad', r'''<p>La <b>biodiversidad</b> incluye genes, especies y ecosistemas. Se pierde por destrucción de hábitats, sobreexplotación, contaminación, especies invasoras (el alga <i>Rugulopteryx</i> en el litoral) y cambio climático. En la Región, especies como la tortuga mora, el fartet o la nacra del Mar Menor están amenazadas. Se protegen con espacios naturales (Calblanque, Sierra Espuña), la Red Natura 2000 y bancos de germoplasma.</p>'''),
        ('Recursos y residuos', r'''<p>Los recursos pueden ser <b>renovables</b> (agua, solar, eólica) o <b>no renovables</b> (petróleo, minerales). En el sureste, el agua es escasa: acuíferos sobreexplotados, trasvase, desalación. La <b>economía circular</b> busca que los residuos vuelvan a ser recursos. Los plásticos se fragmentan en microplásticos que llegan a la cadena alimentaria.</p>'''),
        ('Desarrollo sostenible', r'''<p>Satisfacer las necesidades actuales sin comprometer las de las generaciones futuras. Herramientas: evaluación de impacto ambiental, huella ecológica y de carbono, energías renovables y la Agenda 2030. La Región de Murcia tiene mucha radiación solar, muy adecuada para la energía fotovoltaica.</p>
<div class="box trap"><b>Cuidado</b> Efecto invernadero y agujero de la capa de ozono son problemas distintos.</div>'''),
    ],
    reel='bg1-t3-sostenibilidad', sim=('huella', 'Calcula tu huella', 'Elige tus hábitos de transporte, dieta, energía y consumo, y estima tu huella de carbono anual comparada con la media.'),
    ejemplos=[
        dict(t='Ozono e invernadero', enun='¿En qué se diferencian el efecto invernadero y el agujero de ozono?',
             sol=r'''<p class="sol-ok">El primero es el calentamiento por gases que retienen calor; el segundo, la destrucción del ozono estratosférico (que filtra el ultravioleta) por compuestos como los CFC.</p>'''),
        dict(t='Huella', enun='Un trayecto de 10 km en coche emite unos 1,5 kg de CO₂. ¿Cuánto emite al año si se hace ida y vuelta 200 días?',
             sol=r'''<p>\(1{,}5 \cdot 2 \cdot 200 = 600\) kg.</p><p class="sol-ok">Unos 600 kg de CO₂ al año.</p>'''),
        dict(t='Invasoras', enun='¿Por qué una especie invasora puede ser tan dañina?',
             sol=r'''<p class="sol-ok">Porque no tiene depredadores ni competidores naturales en el nuevo ecosistema y desplaza a las especies autóctonas.</p>'''),
    ],
    test=[
        dict(q='El principal gas de efecto invernadero de origen humano es…', o=[('el CO₂', True, 'Combustibles fósiles.'), ('el oxígeno', False, 'No.'), ('el nitrógeno', False, 'No.'), ('el ozono estratosférico', False, 'No.')]),
        dict(q='La economía circular busca…', o=[('que los residuos vuelvan a ser recursos', True, 'Reducir, reutilizar, reciclar.'), ('consumir más', False, 'No.'), ('quemar residuos', False, 'No.'), ('importar recursos', False, 'No.')]),
        dict(q='Una especie amenazada del Mar Menor es…', o=[('la nacra', True, 'Pinna nobilis.'), ('la rata', False, 'No.'), ('la paloma', False, 'No.'), ('el mosquito tigre', False, 'Invasora.')]),
        dict(q='Sin efecto invernadero natural, la Tierra estaría a unos…', o=[('−18 °C', True, 'De media.'), ('15 °C', False, 'Es la media actual.'), ('50 °C', False, 'No.'), ('0 °C', False, 'No.')]),
    ],
    trucos=['Causa → efecto → solución en cada problema.', 'Ejemplos de la Región: Mar Menor, agua, Calblanque.', 'Distingue invernadero y ozono.'],
    errores=['Confundir efecto invernadero con agujero de ozono.', 'Pensar que el efecto invernadero es malo en sí.', 'Dar soluciones sin explicar el problema.'],
    videos=[('lzYAXu7Om4s', '¿Qué es la huella ecológica?', 'En Minutos • Educación')],
    mas=r'''<p>Busca los datos de calidad del agua del portal Canal Mar Menor (Comunidad Autónoma) y prepara un gráfico de la clorofila en el último año.</p>''',
)
