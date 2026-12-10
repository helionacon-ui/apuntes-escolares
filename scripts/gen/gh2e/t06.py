from svgs import *
from ._fig import tabla


def figs():
    rows = [('722', 'Covadonga: nace el reino de Asturias', AC), ('1085', 'Alfonso VI conquista Toledo', C2), ('1137', 'unión de Aragón y Cataluña: Corona de Aragón', C3),
            ('1212', 'Navas de Tolosa: derrota almohade', C4), ('1230', 'unión definitiva de Castilla y León (Fernando III)', C5), ('1236-1248', 'Córdoba y Sevilla, cristianas', C6),
            ('1243-1266', 'el reino de Murcia pasa a Castilla', AC)]
    f1 = tabla(rows, x2=100, size=12.5, label='Expansión de los reinos cristianos')
    rows2 = [('Presura', 'ocupar tierras vacías (s. VIII-X)', AC), ('Concejil', 'fueros y concejos en ciudades (s. XI-XII)', C2), ('Órdenes militares', 'Santiago, Calatrava… en La Mancha y Murcia', C3),
             ('Repartimiento', 'reparto de tierras y casas (Andalucía, Murcia, s. XIII)', C4), ('Mudéjares', 'musulmanes que se quedan en tierra cristiana', C5)]
    f2 = tabla(rows2, x2=120, size=12.5, label='Formas de repoblación')
    return [('Una expansión de siglos', f1, 'Los historiadores usan «conquista y repoblación» además del término tradicional «Reconquista».'),
            ('Repoblar el territorio', f2, 'Cada etapa de la expansión se repobló de una forma distinta.')]


T = dict(
    n=6, id='reinos-cristianos', titulo='Los reinos cristianos peninsulares', bloque='Sociedades y territorios: la Edad Media', saberes=['B4'],
    objetivo='Explicar el origen de los núcleos cristianos del norte, ordenar las etapas de su expansión hacia el sur, comparar las formas de repoblación y conocer la organización de las Coronas de Castilla y de Aragón.',
    flash=[
        'Núcleos: Asturias (722), Navarra, Aragón y los condados catalanes.',
        'Hitos: Toledo 1085, Navas de Tolosa 1212, Córdoba 1236, Sevilla 1248.',
        'Corona de Castilla (1230) y Corona de Aragón (1137).',
        'Repoblación: presura, concejos, órdenes militares, repartimientos.',
        'Las Cortes: asambleas de los estamentos convocadas por el rey.',
    ],
    cero=[
        'Mientras al-Ándalus dominaba el sur, en el norte surgieron pequeños reinos.',
        'Durante siglos hubo guerras, pero también pactos y comercio.',
        'Conquistar no bastaba: había que repoblar.',
    ],
    fondo=[
        ('Los primeros núcleos', r'''<p>En las montañas del norte surgieron núcleos de resistencia: el <b>reino de Asturias</b>, tras la batalla de <b>Covadonga</b> (722), que dio lugar después al reino de <b>León</b>; <b>Castilla</b>, primero un condado de León; el reino de <b>Pamplona</b> (Navarra); <b>Aragón</b>, y los <b>condados catalanes</b>, nacidos de la Marca Hispánica.</p>'''),
        ('La expansión hacia el sur', r'''<p>Aprovechando la crisis del califato, <b>Alfonso VI</b> conquistó <b>Toledo</b> (1085). La victoria de las <b>Navas de Tolosa</b> (1212) abrió el valle del Guadalquivir: <b>Fernando III</b> tomó Córdoba (1236) y Sevilla (1248), y su hijo Alfonso incorporó el reino de Murcia. La Corona de Aragón, formada en 1137, conquistó Mallorca y Valencia con <b>Jaime I</b>. Desde mediados del siglo XIII solo quedaba el reino nazarí de Granada.</p>'''),
        ('Repoblación e instituciones', r'''<p>Para asentar población se usaron distintos sistemas: la <b>presura</b> (ocupación de tierras vacías), los <b>fueros</b> con privilegios para atraer pobladores, las <b>órdenes militares</b> (Santiago, Calatrava) en zonas fronterizas como el noroeste murciano, y los <b>repartimientos</b> de tierras entre los conquistadores. Los reyes gobernaban con su consejo y convocaban las <b>Cortes</b>, donde participaban representantes de la nobleza, el clero y las ciudades.</p>
<div class="box trap"><b>Cuidado</b> La expansión cristiana no fue continua: hubo siglos de frontera estable, treguas y alianzas entre reinos cristianos y musulmanes.</div>'''),
    ],
    reel='gh2-t6-reinos', sim=('reconquista', 'Ordena la expansión', 'Coloca los hitos de los reinos cristianos en orden cronológico.'),
    ejemplos=[
        dict(t='Ordenar', enun='Ordena: Navas de Tolosa, Covadonga, toma de Sevilla, toma de Toledo.',
             sol='<p>Busca los años.</p><p class="sol-ok">Covadonga (722), Toledo (1085), Navas de Tolosa (1212), Sevilla (1248).</p>'),
        dict(t='Repoblación', enun='¿Por qué los reyes entregaron grandes territorios a las órdenes militares en la frontera?',
             sol='<p>Defensa.</p><p class="sol-ok">Porque eran zonas peligrosas y poco pobladas; las órdenes podían defenderlas con sus caballeros y castillos (como Caravaca, de los templarios y luego de Santiago, o Moratalla).</p>'),
        dict(t='Cortes', enun='¿Quiénes participaban en las Cortes medievales?',
             sol='<p>Tres estamentos.</p><p class="sol-ok">Representantes de la nobleza, del clero y de las ciudades, convocados por el rey.</p>'),
    ],
    test=[
        dict(q='La batalla de Covadonga se sitúa en…', o=[
            ('722', True, 'Origen del reino de Asturias.'),
            ('1212', False, 'Navas de Tolosa.'),
            ('1085', False, 'Toledo.'),
            ('711', False, 'Guadalete.')]),
        dict(q='Alfonso VI conquistó Toledo en…', o=[
            ('1085', True, 'Tras la crisis del califato.'),
            ('1248', False, 'Sevilla.'),
            ('1492', False, 'Granada.'),
            ('929', False, 'No.')]),
        dict(q='La victoria cristiana de 1212 fue…', o=[
            ('las Navas de Tolosa', True, 'Contra los almohades.'),
            ('Covadonga', False, 'No.'),
            ('Guadalete', False, 'Victoria musulmana de 711.'),
            ('Lepanto', False, 'Es de 1571.')]),
        dict(q='Jaime I de Aragón conquistó…', o=[
            ('Mallorca y Valencia', True, 'Siglo XIII.'),
            ('Toledo', False, 'Alfonso VI.'),
            ('Sevilla', False, 'Fernando III.'),
            ('Granada', False, 'Reyes Católicos.')]),
    ],
    trucos=['722-1085-1212-1248-1492.', 'Castilla mira al sur; Aragón, al Mediterráneo.', 'Frontera → órdenes militares.'],
    errores=['Pensar que la expansión fue rápida y continua.', 'Confundir Castilla y Aragón.', 'Creer que todos los musulmanes se fueron.'],
    videos=[('_3VLHHAilyI', 'Los reinos cristianos (2.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Busca un mapa de la península en 1000, 1150 y 1270. Dibújalos y colorea los reinos cristianos y al-Ándalus. ¿Qué observas?</p>''',
)
