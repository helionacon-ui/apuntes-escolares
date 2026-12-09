from svgs import *
from ._fig import tabla


def ingreso():
    P = Plot(400, 260, (0, 50), (0, 1400), 44)
    P.axes([10, 20, 25, 30, 40, 50], [400, 800, 1200], 'precio', 'ingreso total')
    P.curve(lambda p: p * (100 - 2 * p), 0, 50, C6, 3)
    P.dot(25, 1250, C4, 6, '|E| = 1: máximo', 6, -8)
    P.label(10, 300, 'inelástica', AC, 12, 'middle', True).label(40, 300, 'elástica', C3, 12, 'middle', True)
    return P.render('Ingreso total y elasticidad')


def figs():
    rows = [('Elástica |E| > 1', 'la cantidad cambia más que el precio: ocio, marcas concretas', C3), ('Inelástica |E| < 1', 'cambia poco: pan, luz, medicamentos, gasolina a corto plazo', AC),
            ('Unitaria |E| = 1', 'cambian en la misma proporción', C4), ('Elasticidad renta', '> 0 bien normal (> 1 de lujo) · < 0 bien inferior', C2),
            ('Elasticidad cruzada', '> 0 sustitutivos · < 0 complementarios', C5)]
    return [('Tipos de elasticidad', tabla(rows, x2=150, size=12, label='Tipos de elasticidad'), 'Depende de si hay sustitutivos, de cuánto pesa el bien en el presupuesto y del plazo.'),
            ('Ingreso total', ingreso(), 'Con Qd = 100 − 2p, subir el precio aumenta el ingreso mientras la demanda es inelástica (p < 25) y lo reduce cuando es elástica.')]


T = dict(
    n=5, id='elasticidad', titulo='La elasticidad y sus aplicaciones', bloque='La realidad económica', saberes=['B2'],
    objetivo='Calcular e interpretar la elasticidad precio de la demanda, la elasticidad renta y la cruzada, relacionarlas con el ingreso de las empresas y la recaudación de impuestos, y aplicarlas a decisiones reales.',
    flash=[
        'Elasticidad precio: E = (ΔQ / Q) / (Δp / p) = % de cambio en la cantidad / % de cambio en el precio.',
        '|E| > 1 elástica; |E| < 1 inelástica; |E| = 1 unitaria.',
        'Demanda inelástica: si sube el precio, el ingreso total sube. Elástica: baja.',
        'Elasticidad renta > 0 bien normal; < 0 bien inferior. Cruzada > 0 sustitutivos; < 0 complementarios.',
        'Los impuestos recaudan más (y distorsionan menos) en bienes inelásticos.',
    ],
    cero=[
        'No todos los productos reaccionan igual a una subida de precio.',
        'Si sube el pan, seguimos comprando casi lo mismo; si sube una marca de zapatillas, muchos cambian de marca.',
        'La elasticidad mide esa sensibilidad con un número.',
    ],
    fondo=[
        ('Elasticidad precio de la demanda', r'''<p>Mide cuánto cambia la cantidad demandada, en porcentaje, cuando el precio cambia un 1 %: <b>E = (% ΔQ) / (% Δp)</b>. Suele ser negativa (precio y cantidad van en sentidos opuestos), por eso se habla de su valor absoluto. Si |E| &gt; 1 la demanda es <b>elástica</b>; si |E| &lt; 1, <b>inelástica</b>; los casos extremos son la perfectamente inelástica (E = 0, curva vertical: un medicamento vital) y la perfectamente elástica (curva horizontal). Se calcula con variaciones porcentuales; para evitar que el resultado dependa del sentido del cambio puede usarse el punto medio como base.</p>'''),
        ('De qué depende', r'''<p>Una demanda es más elástica cuando hay <b>sustitutivos</b> cercanos (una marca concreta de refresco), cuando el bien es <b>prescindible</b> o de lujo, cuando pesa mucho en el presupuesto y cuando hay <b>tiempo</b> para adaptarse: si sube la gasolina, a corto plazo casi nadie deja de conducir, pero a largo plazo la gente cambia de coche, se muda o usa el transporte público. Es más inelástica en bienes de primera necesidad, sin sustitutos o que crean hábito.</p>'''),
        ('Elasticidad e ingresos', r'''<p>El ingreso total de los vendedores es IT = p · q. Si la demanda es <b>inelástica</b>, al subir el precio la cantidad baja poco y el <b>ingreso sube</b>; si es <b>elástica</b>, la cantidad baja mucho y el ingreso cae. Por eso las compañías aéreas cobran caro a quien viaja por trabajo con poca antelación (inelástico) y hacen ofertas a quien viaja por ocio (elástico). Por eso también los gobiernos gravan con impuestos especiales bienes inelásticos como el tabaco o los carburantes: la recaudación es alta y estable. Paradoja agraria: una cosecha excepcional puede reducir los ingresos de los agricultores, porque la demanda de alimentos es inelástica y el precio se hunde.</p>
<div class="box trap"><b>Cuidado</b> Elástica no significa «que se vende mucho»: significa que la cantidad es muy sensible al precio.</div>'''),
        ('Otras elasticidades', r'''<p>La <b>elasticidad renta</b> mide cómo cambia la demanda cuando cambia la renta: positiva en los bienes <b>normales</b> (mayor que 1 en los de lujo, como viajes o restaurantes) y negativa en los <b>inferiores</b> (se compran menos cuando se gana más, como ciertos productos de marca blanca muy básicos). La <b>elasticidad cruzada</b> mide cómo cambia la demanda de un bien cuando cambia el precio de otro: positiva entre <b>sustitutivos</b> y negativa entre <b>complementarios</b>. La <b>elasticidad de la oferta</b> mide la reacción de los productores: es baja a corto plazo en la agricultura (no se puede cosechar más de un día para otro).</p>'''),
    ],
    reel='eco1-t5-elasticidad', sim=('elasticidad', 'Elasticidad e ingreso total', 'Mueve el precio sobre una curva de demanda y cambia su pendiente: calcula la elasticidad en cada punto y observa qué pasa con el ingreso.'),
    ejemplos=[
        dict(t='Calcular la elasticidad', enun=r'''<p>Un cine de Cartagena sube la entrada de 6 € a 7,20 € y los espectadores semanales bajan de 2000 a 1500. Calcula la elasticidad y di qué ha pasado con los ingresos.</p>''',
             sol=r'''<p>% Δp = 1,20 / 6 = +20 %. % ΔQ = −500 / 2000 = −25 %. E = −25 / 20 = <b>−1,25</b> → |E| &gt; 1, <b>elástica</b>. Ingresos: antes 12 000 €; después 10 800 €: <b>bajan 1200 €</b>.</p>'''),
        dict(t='Bien inelástico', enun=r'''<p>Si la elasticidad de la demanda de electricidad doméstica a corto plazo es −0,2 y el precio sube un 15 %, ¿cuánto cambia el consumo? ¿Y el gasto?</p>''',
             sol=r'''<p>% ΔQ = −0,2 · 15 = <b>−3 %</b>. Gasto = p · q: 1,15 · 0,97 = 1,1155 → el gasto de las familias <b>sube un 11,6 %</b>.</p>'''),
        dict(t='Elasticidad renta', enun=r'''<p>La renta de una familia sube un 10 % y su gasto en viajes pasa de 1000 € a 1250 € (a precios iguales), mientras que sus compras de pasta barata bajan un 5 %. Clasifica los bienes.</p>''',
             sol=r'''<p>Viajes: +25 % / +10 % = <b>2,5</b> → normal y <b>de lujo</b>. Pasta barata: −5 % / +10 % = <b>−0,5</b> → bien <b>inferior</b>.</p>'''),
    ],
    test=[
        dict(q='Si el precio sube un 10 % y la cantidad baja un 4 %, la demanda es…', o=[
            ('Inelástica', True, '|E| = 0,4.'),
            ('Elástica', False, 'Debería bajar más del 10 %.'),
            ('Unitaria', False, 'No.'),
            ('Perfectamente elástica', False, 'No.')]),
        dict(q='Con demanda inelástica, subir el precio hace que el ingreso total…', o=[
            ('Suba', True, 'La cantidad baja poco.'),
            ('Baje', False, 'Eso con demanda elástica.'),
            ('No cambie', False, 'Solo si es unitaria.'),
            ('Sea cero', False, 'No.')]),
        dict(q='Una elasticidad cruzada negativa indica bienes…', o=[
            ('Complementarios', True, 'Si uno sube, del otro se compra menos.'),
            ('Sustitutivos', False, 'Eso es positiva.'),
            ('Inferiores', False, 'Eso es elasticidad renta.'),
            ('De lujo', False, 'No.')]),
        dict(q='¿Cuál tiende a tener demanda más elástica?', o=[
            ('Una marca concreta de refresco', True, 'Tiene muchos sustitutivos.'),
            ('La insulina', False, 'Imprescindible.'),
            ('La sal', False, 'Pesa poco y no tiene sustituto.'),
            ('El agua del grifo', False, 'Imprescindible.')]),
    ],
    trucos=['Pon siempre los cambios en porcentaje: si no, la elasticidad depende de las unidades.', 'Para saber qué pasa con el ingreso, mira si |E| es mayor o menor que 1.', 'Sustitutivos: «o uno u otro»; complementarios: «uno con otro».'],
    errores=['Dividir el cambio del precio entre el de la cantidad (es al revés).', 'Calcular con variaciones absolutas en lugar de porcentuales.', 'Confundir elasticidad renta con elasticidad precio.'],
    videos=[('ooO8EqNeXzw', 'Elasticidad precio de la demanda: qué es y cómo calcularla', 'Julián Montero')],
    mas=r'''<p>Fíjate en las tarifas de transporte o de espectáculos: descuentos para estudiantes, precios distintos según el día o la antelación. Explica cada uno con la elasticidad: ¿a qué grupo se le cobra más y por qué?</p>''',
)
