from svgs import *
from ._fig import tabla


def figs():
    D = [(1929, 100), (1930, 81), (1931, 68), (1932, 54), (1933, 63), (1934, 68), (1935, 79), (1936, 93), (1937, 100)]
    p = Plot(430, 260, (1928.5, 1937.5), (0, 115), pad=38)
    p.axes(xt=[1929, 1931, 1933, 1935, 1937], yt=[0, 50, 100], xl='año', yl='índice')
    for (x1, y1), (x2, y2) in zip(D, D[1:]):
        p.seg(x1, y1, x2, y2, AC, 3)
    for x, y in D:
        p.dot(x, y, AC, 4)
    p.dot(1932, 54, C5, 6, 'mínimo', dx=8, dy=18)
    p.label(1933, 108, 'New Deal (1933) →', C6, 12, 'start', True)
    f1 = p.render('Producción industrial de EE. UU., 1929 = 100 (valores aproximados)')
    rows = [('Fascismo italiano', 'Mussolini, marcha sobre Roma (1922)', C5), ('Nazismo', 'Hitler, canciller en 1933', C4), ('Estalinismo', 'Stalin, URSS desde h. 1927', C3),
            ('Rasgos comunes', 'partido único, líder, terror, propaganda', AC)]
    f2 = tabla(rows, x2=160, size=13, label='Totalitarismos de entreguerras')
    return [('Gran Depresión', f1, 'Valores aproximados: la producción cayó casi a la mitad entre 1929 y 1932.'),
            ('Totalitarismos', f2, 'El Estado controla todos los aspectos de la vida.')]


T = dict(
    n=8, id='entreguerras', titulo='Entreguerras: la crisis de 1929 y los totalitarismos', bloque='Sociedades en el tiempo', saberes=['A6', 'C1'],
    objetivo='Explicar los felices años veinte, el crac de 1929 y la Gran Depresión, el New Deal y el ascenso del fascismo y el nazismo.',
    flash=[
        'Años veinte: prosperidad en EE. UU., especulación en bolsa.',
        'Crac de Wall Street: octubre de 1929; Gran Depresión mundial.',
        'New Deal de Roosevelt (1933): intervención del Estado (Keynes).',
        'Mussolini en el poder en 1922; Hitler canciller en enero de 1933.',
        'Totalitarismo: partido único, culto al líder, terror, propaganda, control de la sociedad.',
    ],
    cero=[
        'Tras la guerra hubo unos años de optimismo y consumo.',
        'En 1929 la bolsa se hundió y millones de personas quedaron en paro.',
        'La crisis ayudó a que llegaran al poder dictadores como Hitler.',
    ],
    fondo=[
        ('De los felices años veinte al crac', r'''<p>EE. UU. salió de la guerra como primera potencia. Hubo consumo de masas, crédito fácil y una <b>especulación</b> bursátil desbocada: se compraban acciones a crédito esperando que siempre subieran. Pero había sobreproducción y salarios estancados. En <b>octubre de 1929</b> la bolsa de Wall Street se desplomó (jueves negro, 24; martes negro, 29).</p>'''),
        ('La Gran Depresión', r'''<p>Los bancos quebraron, las empresas cerraron y el paro en EE. UU. llegó a un cuarto de la población activa. EE. UU. retiró sus préstamos de Europa y la crisis se extendió, sobre todo a Alemania. El presidente <b>Roosevelt</b> aplicó el <b>New Deal</b> (1933): obras públicas, subsidios, regulación bancaria y derechos laborales, en la línea de <b>Keynes</b>: el Estado debe gastar para reactivar la economía.</p>'''),
        ('Fascismo y nazismo', r'''<p>En Italia, <b>Mussolini</b> aprovechó el descontento de posguerra y el miedo al comunismo; tras la marcha sobre Roma (1922) creó un Estado fascista. En Alemania, la frágil República de Weimar sufrió la hiperinflación (1923) y la crisis de 1929. El partido nazi de <b>Hitler</b> ganó votos con un discurso nacionalista, antisemita y anticomunista; en enero de 1933 Hitler fue nombrado canciller y en meses implantó una dictadura. Las leyes de Núremberg (1935) privaron de derechos a los judíos.</p>'''),
        ('El totalitarismo', r'''<p>Rasgos comunes: <b>partido único</b>, culto al <b>líder</b>, supresión de libertades, policía política y terror, <b>propaganda</b> y control de la educación y la cultura, exaltación de la nación o la raza y militarismo. El estalinismo compartió los métodos con una ideología opuesta. Hannah Arendt los estudió en <i>Los orígenes del totalitarismo</i>.</p>
<div class="box trap"><b>Cuidado</b> Hitler no dio un golpe de Estado en 1933: fue nombrado canciller legalmente y después destruyó la democracia desde dentro.</div>'''),
    ],
    reel='hm1-t8-crisis', sim=('crack', 'La burbuja de 1929', 'Compra acciones a crédito mientras suben… y descubre qué pasa cuando todos quieren vender a la vez.'),
    ejemplos=[
        dict(t='Especulación', enun='Compras acciones por 1000 $ poniendo 100 $ y pidiendo prestados 900 $. Si caen un 30 %, ¿qué ocurre?',
             sol=r'''<p>Valen 700 $ y debes 900 $: has perdido tus 100 $ y debes 200 $ más.</p><p class="sol-ok">La compra a crédito multiplicó las pérdidas en 1929.</p>'''),
        dict(t='New Deal', enun='¿Por qué el New Deal rompe con el liberalismo clásico?',
             sol=r'''<p class="sol-ok">Porque el Estado interviene en la economía (gasto público, regulación), en lugar de dejar que el mercado se ajuste solo.</p>'''),
        dict(t='Fuente', enun='Un cartel nazi muestra a una familia rubia y feliz con el lema «Un pueblo, un imperio, un líder». ¿Qué rasgos del totalitarismo refleja?',
             sol=r'''<p class="sol-ok">Propaganda, culto al líder, nacionalismo y racismo (ideal de pureza racial).</p>'''),
    ],
    test=[
        dict(q='El crac de Wall Street fue en…', o=[('octubre de 1929', True, 'Jueves y martes negros.'), ('1919', False, 'No.'), ('1933', False, 'New Deal.'), ('1923', False, 'Hiperinflación.')]),
        dict(q='El New Deal lo aplicó…', o=[('Roosevelt', True, 'Desde 1933.'), ('Hoover', False, 'Anterior.'), ('Keynes', False, 'Economista.'), ('Wilson', False, 'No.')]),
        dict(q='Hitler llegó a canciller en…', o=[('enero de 1933', True, 'Nombrado por Hindenburg.'), ('1922', False, 'Mussolini.'), ('1939', False, 'Guerra.'), ('1929', False, 'No.')]),
        dict(q='No es un rasgo del totalitarismo…', o=[('la separación de poderes', True, 'Es democrática.'), ('el partido único', False, 'Sí lo es.'), ('la propaganda', False, 'Sí.'), ('el culto al líder', False, 'Sí.')]),
    ],
    trucos=['Crisis: especulación → crac → bancos → paro → mundo.', 'New Deal = Estado interviene (Keynes).', 'Totalitarismo: partido, líder, terror, propaganda.'],
    errores=['Decir que Hitler tomó el poder con un golpe.', 'Confundir la hiperinflación de 1923 con la crisis de 1929.', 'Olvidar el estalinismo como totalitarismo.'],
    videos=[('GqBUp5APOOM','El crac del 29 y la Gran Depresión','Clases Particulares en Ávila')],
    mas=r'''<p>Busca fotografías de Dorothea Lange sobre la Gran Depresión, como «Madre migrante» (1936). ¿Qué cuentan de la crisis?</p>''',
)
