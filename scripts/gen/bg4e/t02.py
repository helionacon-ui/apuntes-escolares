from svgs import *
from ._fig import rejilla, tabla


def figs():
    filas = [('Núcleo', ['no (nucleoide)', 'sí', 'sí']), ('Tamaño', ['1-10 µm', '10-30 µm', '10-100 µm']), ('Pared', ['sí (peptidoglucano)', 'no', 'sí (celulosa)']),
             ('Cloroplastos', ['no', 'no', 'sí']), ('Vacuola', ['no', 'pequeñas', 'una grande']), ('Ejemplo', ['bacteria', 'neurona', 'célula de hoja'])]
    f1 = rejilla(['Procariota', 'Eucariota animal', 'Eucariota vegetal'], filas, w0=90, cw=120, rh=26, size=11, label='Tipos de células')
    rows = [('Membrana', 'controla lo que entra y sale', AC), ('Núcleo', 'guarda el ADN', C4), ('Mitocondria', 'respiración celular: energía', C5),
            ('Cloroplasto', 'fotosíntesis (solo vegetales)', C6), ('Ribosoma', 'fabrica proteínas', C2), ('Retículo y Golgi', 'transportan y empaquetan', C3)]
    f2 = tabla(rows, x2=120, size=12.5, label='Orgánulos y funciones')
    return [('Tipos', f1, 'Procariotas sin núcleo; eucariotas con núcleo y orgánulos.'),
            ('Orgánulos', f2, 'Cada orgánulo cumple una función.')]


T = dict(
    n=2, id='celula', titulo='La célula: estructura y tipos', bloque='La célula', saberes=['D1'],
    objetivo='Describir la teoría celular, diferenciar células procariotas y eucariotas, animales y vegetales, relacionar cada orgánulo con su función y explicar el paso de sustancias por la membrana.',
    flash=[
        'Teoría celular: todo ser vivo está formado por células; la célula es la unidad de vida.',
        'Procariota: sin núcleo (bacterias). Eucariota: con núcleo y orgánulos.',
        'Vegetal: pared de celulosa, cloroplastos y gran vacuola.',
        'Mitocondria = energía; ribosoma = proteínas; núcleo = ADN.',
        'Ósmosis: el agua pasa hacia donde hay más sales disueltas.',
    ],
    cero=[
        'Todos los seres vivos están hechos de células, muy pequeñas para verlas sin microscopio.',
        'Hay células sencillas, sin núcleo, y células complejas, con núcleo.',
        'Dentro de la célula, cada orgánulo hace un trabajo.',
    ],
    fondo=[
        ('Teoría celular', r'''<p>Con el microscopio, Hooke vio «celdillas» en el corcho (1665). En el siglo XIX, Schleiden, Schwann y Virchow establecieron la <b>teoría celular</b>: todos los seres vivos están formados por células; la célula es la unidad estructural y funcional; toda célula procede de otra célula.</p>'''),
        ('Procariotas y eucariotas', r'''<p>Las <b>procariotas</b> (bacterias) no tienen núcleo: su ADN está en el citoplasma. Las <b>eucariotas</b> tienen núcleo con envoltura y orgánulos. La célula <b>vegetal</b> tiene pared de celulosa, cloroplastos y una gran vacuola; la <b>animal</b> no tiene pared y suele tener centriolos. Hongos y protoctistas también son eucariotas.</p>'''),
        ('La membrana y la ósmosis', r'''<p>La membrana es una doble capa de lípidos con proteínas: deja pasar unas sustancias y otras no (es <b>semipermeable</b>). En la <b>ósmosis</b>, el agua pasa del medio con menos solutos al medio con más. Por eso, si regamos un cultivo con agua muy salada, las raíces pierden agua: un problema real en suelos salinos del Campo de Cartagena.</p>
<div class="box trap"><b>Cuidado</b> En la ósmosis se mueve el agua, no la sal.</div>'''),
    ],
    reel='bg4-t2-celula', sim=('osmosis', 'Laboratorio de ósmosis', 'Cambia la concentración de sal del medio y observa qué le pasa a un glóbulo rojo y a una célula vegetal.'),
    ejemplos=[
        dict(t='Identificar', enun='Al microscopio ves una célula con pared, cloroplastos y núcleo. ¿Qué tipo es?',
             sol='<p>Eucariota (tiene núcleo) y vegetal (pared y cloroplastos).</p><p class="sol-ok">Célula vegetal.</p>'),
        dict(t='Función', enun='Las células musculares tienen muchas mitocondrias. ¿Por qué?',
             sol='<p>Porque necesitan mucha energía para contraerse, y la mitocondria la obtiene con la respiración celular.</p><p class="sol-ok">Más actividad, más mitocondrias.</p>'),
        dict(t='Ósmosis', enun='¿Por qué se arruga una lechuga si le echamos sal y la dejamos un rato?',
             sol='<p>El exterior tiene más sal que las células, así que el agua sale de ellas por ósmosis y pierden turgencia.</p><p class="sol-ok">Sale agua.</p>'),
    ],
    test=[
        dict(q='Una bacteria es una célula…', o=[
            ('procariota', True, 'Sin núcleo.'),
            ('eucariota animal', False, 'No tiene núcleo.'),
            ('eucariota vegetal', False, 'No.'),
            ('sin ADN', False, 'Sí tiene ADN.')]),
        dict(q='La fotosíntesis ocurre en…', o=[
            ('los cloroplastos', True, 'Con clorofila.'),
            ('las mitocondrias', False, 'Hacen la respiración.'),
            ('los ribosomas', False, 'Fabrican proteínas.'),
            ('el núcleo', False, 'Guarda el ADN.')]),
        dict(q='Solo la célula vegetal tiene…', o=[
            ('pared de celulosa', True, 'Y cloroplastos.'),
            ('membrana', False, 'Todas.'),
            ('núcleo', False, 'Todas las eucariotas.'),
            ('ribosomas', False, 'Todas las células.')]),
        dict(q='En la ósmosis se mueve…', o=[
            ('el agua', True, 'Hacia donde hay más solutos.'),
            ('la sal', False, 'No atraviesa la membrana en la ósmosis.'),
            ('el ADN', False, 'No.'),
            ('la pared', False, 'No.')]),
    ],
    trucos=['Pro = antes (del núcleo); eu = verdadero (núcleo).', 'Vegetal = pared + cloroplastos + gran vacuola.', 'El agua «persigue» a la sal.'],
    errores=['Pensar que las bacterias no tienen ADN.', 'Creer que las células vegetales no tienen mitocondrias.', 'Decir que en la ósmosis pasa la sal.'],
    videos=[('nrdk7vWwPwM', 'La célula: eucariotas y orgánulos (animal y vegetal), 4.º ESO', 'Ángel Bardasco')],
    mas=r'''<p>Observa al microscopio (o con una lupa potente) la epidermis de una cebolla teñida con unas gotas de yodo: verás paredes y núcleos.</p>''',
)
