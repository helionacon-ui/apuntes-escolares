from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Católicos', 'Luteranos', 'Calvinistas', 'Anglicanos'],
                 [('Autoridad', ['papa', 'Biblia', 'Biblia', 'rey']), ('Salvación', ['fe y obras', 'solo fe', 'predestinación', 'fe']),
                  ('Sacramentos', ['siete', 'dos', 'dos', 'dos']), ('Clero', ['célibe', 'casado', 'pastores', 'casado'])],
                 w0=96, cw=82, rh=30, size=12, label='Confesiones cristianas en el siglo XVI')
    rows = [('1517', 'Lutero publica sus 95 tesis en Wittenberg', AC), ('1534', 'Enrique VIII rompe con Roma: anglicanismo', C2), ('1541', 'Calvino se instala en Ginebra', C3),
            ('1545-1563', 'Concilio de Trento: Contrarreforma', C4), ('1540', 'Ignacio de Loyola: Compañía de Jesús', C5), ('1555', 'Paz de Augsburgo: cada príncipe elige religión', C6)]
    f2 = tabla(rows, x2=100, size=12.5, label='Reforma y Contrarreforma')
    return [('Tres reformas y una respuesta', f1, 'La Biblia traducida y leída por cada creyente es la gran novedad protestante.'),
            ('Cronología', f2, 'La división religiosa provocó guerras en Europa durante más de un siglo.')]


T = dict(
    n=9, id='reformas', titulo='Las reformas religiosas', bloque='Sociedades y territorios: la Edad Moderna', saberes=['B4'],
    objetivo='Explicar las causas de la Reforma protestante, comparar las doctrinas de Lutero, Calvino y el anglicanismo, describir la Contrarreforma católica y valorar la tolerancia religiosa frente a los conflictos que provocó la división.',
    flash=[
        'Causas: críticas a la venta de indulgencias y a la riqueza del clero, Humanismo, imprenta, interés de los príncipes.',
        'Lutero (1517): salvación por la fe, Biblia como única autoridad.',
        'Calvino (Ginebra): predestinación. Enrique VIII: Iglesia anglicana.',
        'Contrarreforma: Concilio de Trento (1545-1563), jesuitas, Inquisición.',
        'Guerras de religión hasta la paz de Westfalia (1648).',
    ],
    cero=[
        'En 1500 la Iglesia occidental estaba unida bajo el papa.',
        'En 1600 Europa estaba dividida en católicos y protestantes.',
        'La religión era también política: los reyes se jugaban su poder.',
    ],
    fondo=[
        ('La Reforma protestante', r'''<p>Muchos criticaban la vida poco ejemplar de parte del clero y la venta de <b>indulgencias</b>. En 1517 el monje alemán <b>Martín Lutero</b> difundió sus <b>95 tesis</b>: la salvación depende solo de la fe, la Biblia es la única autoridad y cada creyente puede leerla (la tradujo al alemán). Los príncipes alemanes lo protegieron; la <b>paz de Augsburgo</b> (1555) permitió que cada príncipe eligiera la religión de su territorio.</p>'''),
        ('Calvinismo y anglicanismo', r'''<p><b>Juan Calvino</b> organizó en Ginebra una iglesia austera basada en la <b>predestinación</b>; se extendió por Suiza, Países Bajos, Escocia y Francia (hugonotes). En Inglaterra, <b>Enrique VIII</b> se separó de Roma en 1534 al no conseguir la anulación de su matrimonio y se proclamó cabeza de la Iglesia anglicana.</p>'''),
        ('La Contrarreforma', r'''<p>La Iglesia católica respondió con el <b>Concilio de Trento</b>: reafirmó sus dogmas (fe y obras, siete sacramentos, autoridad del papa), mejoró la formación del clero con los <b>seminarios</b> y creó el Índice de libros prohibidos. Nacieron nuevas órdenes como la <b>Compañía de Jesús</b> (Ignacio de Loyola). En España, la Monarquía defendió el catolicismo y la Inquisición persiguió a los disidentes. Teresa de Jesús reformó el Carmelo.</p>
<div class="box trap"><b>Cuidado</b> Contrarreforma = respuesta católica; Reforma = movimiento protestante.</div>'''),
    ],
    reel='gh3-t9-reformas', sim=('reforma', '¿Católico o protestante?', 'Lee cada afirmación y decide a qué confesión corresponde.'),
    ejemplos=[
        dict(t='Causas', enun='Explica por qué la imprenta favoreció la Reforma.',
             sol='<p>Difusión rápida.</p><p class="sol-ok">Las tesis de Lutero y su Biblia en alemán se imprimieron por miles y llegaron a toda Alemania en semanas.</p>'),
        dict(t='Comparar', enun='Compara la doctrina luterana y la católica sobre la salvación.',
             sol='<p>Fe frente a fe y obras.</p><p class="sol-ok">Para Lutero basta la fe; para los católicos hacen falta la fe y las buenas obras, con la mediación de la Iglesia.</p>'),
        dict(t='Trento', enun='Cita tres medidas del Concilio de Trento.',
             sol='<p>Doctrina y disciplina.</p><p class="sol-ok">Reafirmar los siete sacramentos, crear seminarios para formar a los sacerdotes y obligar a los obispos a residir en su diócesis.</p>'),
    ],
    test=[
        dict(q='Lutero inició la Reforma en…', o=[
            ('1517', True, '95 tesis.'),
            ('1492', False, 'No.'),
            ('1563', False, 'Fin de Trento.'),
            ('1648', False, 'Westfalia.')]),
        dict(q='La predestinación es una idea de…', o=[
            ('Calvino', True, 'Dios ya ha elegido a los que se salvan.'),
            ('Lutero', False, 'Él defendía la fe.'),
            ('Trento', False, 'No.'),
            ('Enrique VIII', False, 'No.')]),
        dict(q='La Compañía de Jesús la fundó…', o=[
            ('Ignacio de Loyola', True, 'En 1540 la aprobó el papa.'),
            ('Teresa de Jesús', False, 'Reformó el Carmelo.'),
            ('Erasmo', False, 'No.'),
            ('Calvino', False, 'No.')]),
        dict(q='En el anglicanismo, la cabeza de la Iglesia es…', o=[
            ('el rey de Inglaterra', True, 'Desde Enrique VIII.'),
            ('el papa', False, 'No.'),
            ('cada creyente', False, 'No.'),
            ('el obispo de Ginebra', False, 'No.')]),
    ],
    trucos=['L-C-A: Lutero (Alemania), Calvino (Ginebra), Anglicanos (Inglaterra).', 'Trento = Contrarreforma.', 'Augsburgo (1555): «cada región, la religión de su príncipe».'],
    errores=['Confundir Reforma y Contrarreforma.', 'Pensar que la Reforma fue solo religiosa.', 'Atribuir la predestinación a Lutero.'],
    videos=[('58bXRSTCzV0', 'La reforma luterana y la Contrarreforma (3.º ESO)', 'elmosaicodelahistoria-Sergio Paredes')],
    mas=r'''<p>Escribe un diálogo respetuoso entre un luterano y un católico del siglo XVI en el que cada uno explique sus ideas. ¿Qué podrían aprender hoy sobre la tolerancia?</p>''',
)
