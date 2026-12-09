from svgs import *
from ._fig import tabla, rejilla


def figs():
    P = Plot(420, 240, (1925, 1936), (0, 400), pad=34)
    P.axes(xt=[1926, 1928, 1930, 1932, 1934], yt=[100, 200, 300], xl='año', yl='índice')
    pts = [(1925, 160), (1926, 180), (1927, 220), (1928, 280), (1929.7, 380), (1929.9, 240), (1930.5, 190), (1931.5, 120), (1932.5, 70), (1933.5, 100), (1935, 140)]
    for a, b in zip(pts, pts[1:]):
        P.seg(a[0], a[1], b[0], b[1], AC, 3)
    P.dot(1929.8, 380, C4, 5, label='octubre 1929', dx=8, dy=-6)
    f1 = P.render('Índice bursátil aproximado de Wall Street entre 1925 y 1935')
    filas = [('Líder', ['Mussolini', 'Hitler', 'Stalin']), ('Ideología', ['fascismo', 'nazismo', 'comunismo']), ('Rasgos', ['partido único', 'racismo, antisemitismo', 'economía planificada']),
             ('Represión', ['camisas negras', 'SS, campos', 'gulag, purgas'])]
    f2 = rejilla(['Italia', 'Alemania', 'URSS'], filas, w0=80, cw=125, rh=28, size=11, label='Regímenes totalitarios')
    return [('El crac', f1, 'Curva orientativa: subida especulativa y desplome a partir de octubre de 1929.'),
            ('Totalitarismos', f2, 'Partido único, culto al líder, propaganda y represión.')]


T = dict(
    n=8, id='entreguerras', titulo='Entreguerras: la crisis de 1929 y los totalitarismos', bloque='Sociedades y territorios', saberes=['B4', 'C1'],
    objetivo='Explicar los felices años veinte, el crac de 1929 y la Gran Depresión, el New Deal y el ascenso del fascismo, el nazismo y el estalinismo.',
    flash=[
        'Años 20: prosperidad en EE. UU., consumo, crédito y especulación.',
        'Jueves negro, 24 de octubre de 1929: hundimiento de la bolsa de Nueva York.',
        'Gran Depresión: paro masivo; New Deal de Roosevelt.',
        'Totalitarismos: partido único, líder carismático, propaganda, represión.',
        'Fascismo (Mussolini, 1922), nazismo (Hitler, 1933), estalinismo (URSS).',
    ],
    cero=[
        'Tras la guerra, EE. UU. vivió unos años de bonanza y mucha gente compró acciones a crédito.',
        'En 1929 la burbuja estalló y el mundo entró en una gran crisis.',
        'La desesperación ayudó a que llegaran al poder dictadores totalitarios.',
    ],
    fondo=[
        ('Del auge al crac', r'''<p>En los años veinte EE. UU. producía y consumía como nunca (automóviles, radio, electrodomésticos). Muchos compraban acciones con dinero prestado esperando que siguieran subiendo. En octubre de 1929 comenzó el pánico vendedor: las acciones se hundieron, los bancos quebraron y las empresas cerraron. En 1932 había unos 13 millones de parados en EE. UU. La crisis se extendió a Europa.</p>'''),
        ('Respuestas', r'''<p>El presidente <b>Roosevelt</b> aplicó el <b>New Deal</b> (1933): obras públicas, ayudas sociales y control de los bancos, con ideas de intervención del Estado. En otros países, la crisis desacreditó la democracia y reforzó a los extremistas.</p>'''),
        ('Los totalitarismos', r'''<p><b>Mussolini</b> llegó al poder en Italia en 1922 (marcha sobre Roma). <b>Hitler</b> fue nombrado canciller en 1933 y en pocos meses eliminó la democracia; su ideología, el nazismo, era racista y antisemita, y quería expandir Alemania. En la URSS, <b>Stalin</b> impuso la colectivización forzosa, los planes quinquenales y el terror (gulag, purgas). Todos compartían partido único, culto al líder, propaganda y represión de la oposición.</p>
<div class="box trap"><b>Cuidado</b> Hitler llegó al poder legalmente (fue nombrado canciller), y desde allí destruyó la democracia.</div>'''),
    ],
    reel='gh4-t8-crisis', sim=('crack', 'La burbuja de 1929', 'Compra acciones a crédito mientras suben… y descubre qué pasa cuando todo el mundo quiere vender a la vez.'),
    ejemplos=[
        dict(t='Causas del crac', enun='Explica por qué la compra de acciones a crédito agravó el crac.',
             sol='<p>Cuando bajaron las acciones, los compradores no podían devolver los préstamos; los bancos perdieron dinero y quebraron en cadena.</p><p class="sol-ok">El crédito multiplicó las pérdidas.</p>'),
        dict(t='Comparar', enun='Señala dos rasgos comunes al fascismo y al estalinismo.',
             sol='<p>Partido único, culto al líder, represión, propaganda, control de la sociedad.</p><p class="sol-ok">Totalitarismo.</p>'),
        dict(t='Fuente', enun='Un cartel nazi culpa a los judíos de la crisis. ¿Qué rasgo del nazismo muestra?',
             sol='<p>La búsqueda de un chivo expiatorio basada en el antisemitismo.</p><p class="sol-ok">Racismo y propaganda.</p>'),
    ],
    test=[
        dict(q='El crac de la bolsa de Nueva York fue en…', o=[
            ('1929', True, 'Octubre.'),
            ('1919', False, 'Versalles.'),
            ('1933', False, 'Hitler canciller.'),
            ('1939', False, 'Segunda Guerra Mundial.')]),
        dict(q='El New Deal fue impulsado por…', o=[
            ('Roosevelt', True, 'Desde 1933.'),
            ('Hitler', False, 'No.'),
            ('Lenin', False, 'No.'),
            ('Churchill', False, 'No.')]),
        dict(q='Mussolini fue el líder del…', o=[
            ('fascismo italiano', True, 'Desde 1922.'),
            ('nazismo', False, 'Era Hitler.'),
            ('comunismo', False, 'No.'),
            ('liberalismo', False, 'No.')]),
        dict(q='Un rasgo de los totalitarismos es…', o=[
            ('el partido único', True, 'Se prohíben los demás.'),
            ('la división de poderes', False, 'La eliminan.'),
            ('la libertad de prensa', False, 'La suprimen.'),
            ('elecciones libres', False, 'No.')]),
    ],
    trucos=['Burbuja: sube por especulación, cae por pánico.', 'Totalitarismo = control total de la vida.', 'Relaciona crisis económica y auge de extremismos.'],
    errores=['Pensar que Hitler ganó una guerra para llegar al poder.', 'Confundir fascismo y comunismo en la economía.', 'Creer que la crisis solo afectó a EE. UU.'],
    videos=[('GqBUp5APOOM', 'El crac del 29 y la Gran Depresión', 'Clases Particulares en Ávila')],
    mas=r'''<p>Analiza un cartel de propaganda de los años treinta (de cualquier régimen): ¿qué colores, símbolos y mensajes usa para convencer?</p>''',
)
