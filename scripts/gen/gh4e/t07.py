from svgs import *
from ._fig import tabla, eje


def figs():
    rows = [('Triple Alianza', 'Alemania, Austria-Hungría, Italia', C4), ('Triple Entente', 'Francia, Gran Bretaña, Rusia', C2),
            ('Detonante', 'asesinato del archiduque en Sarajevo (1914)', AC), ('Trincheras', 'frente occidental estancado', MU),
            ('1917', 'entra EE. UU.; sale Rusia', C5), ('1918', 'armisticio; tratado de Versalles (1919)', C6)]
    f1 = tabla(rows, x2=140, size=12.5, label='La Gran Guerra')
    f2 = eje([(1905, 'Revolución de 1905', MU, 0), (1914, 'Rusia entra en guerra', C4, 1), (1917.1, 'Febrero: cae el zar', C5, 0),
              (1917.8, 'Octubre: bolcheviques', C4, 3), (1918.2, 'Guerra civil rusa', MU, 2), (1922, 'Nace la URSS', C2, 1), (1924, 'Muere Lenin', AC, 0)],
             1904, 1926, w=560, label='La Revolución rusa')
    return [('Bloques y fases', f1, 'Un conflicto europeo que se convirtió en mundial.'),
            ('Revolución rusa', f2, 'De la caída del zar a la creación de la URSS.')]


T = dict(
    n=7, id='gran-guerra', titulo='La Primera Guerra Mundial y la Revolución rusa', bloque='Sociedades y territorios', saberes=['B4'],
    objetivo='Explicar las causas, fases y consecuencias de la Primera Guerra Mundial, la paz de Versalles y las revoluciones rusas de 1917 hasta la formación de la URSS.',
    flash=[
        'Causas: rivalidades imperialistas, nacionalismos, carrera de armamentos, alianzas.',
        'Detonante: atentado de Sarajevo (28 de junio de 1914).',
        'Guerra de movimientos y de trincheras (Verdún, Somme); guerra total.',
        '1917: EE. UU. entra, Rusia sale; 1918: armisticio. Versalles (1919) culpa a Alemania.',
        'Rusia: revolución de febrero (cae el zar) y de octubre (Lenin y los bolcheviques).',
    ],
    cero=[
        'En 1914 estalló la primera guerra que afectó a casi todo el mundo.',
        'Millones de soldados murieron en las trincheras.',
        'En Rusia la guerra provocó una revolución que creó el primer Estado comunista.',
    ],
    fondo=[
        ('Causas y fases', r'''<p>Las potencias competían por colonias y mercados; los nacionalismos (sobre todo en los Balcanes) y la carrera de armamentos crearon un clima explosivo. Los sistemas de <b>alianzas</b> hicieron que el atentado de Sarajevo arrastrara a todos. Tras una breve guerra de movimientos, el frente occidental se estancó en las <b>trincheras</b>. Fue una <b>guerra total</b>: se movilizaron economías, mujeres en las fábricas y propaganda. En 1917 entró EE. UU. y Rusia firmó la paz; en noviembre de 1918, Alemania pidió el armisticio.</p>'''),
        ('Consecuencias', r'''<p>Unos 10 millones de soldados muertos, destrucción y crisis. El <b>Tratado de Versalles</b> impuso a Alemania la culpa, pérdidas territoriales y reparaciones. Desaparecieron los imperios austrohúngaro, ruso y otomano; nacieron nuevos Estados y la <b>Sociedad de Naciones</b>. España fue neutral y exportó a los dos bandos.</p>'''),
        ('La Revolución rusa', r'''<p>Rusia era un imperio autocrático y campesino. La guerra agravó el hambre: en <b>febrero de 1917</b> cayó el zar Nicolás II. En <b>octubre</b>, los bolcheviques de <b>Lenin</b> tomaron el poder con el lema «Paz, pan y tierra». Tras una guerra civil, en 1922 se creó la <b>URSS</b>. A la muerte de Lenin, Stalin impuso una dictadura totalitaria.</p>
<div class="box trap"><b>Cuidado</b> Por el calendario juliano, la revolución de «octubre» fue en noviembre según nuestro calendario.</div>'''),
    ],
    reel='gh4-t7-guerra', sim=('alianzas', 'Del atentado a la guerra', 'Sigue paso a paso cómo el atentado de Sarajevo activó las alianzas y llevó a Europa a la guerra.'),
    ejemplos=[
        dict(t='Causas', enun='Distingue causa profunda y detonante de la Primera Guerra Mundial.',
             sol='<p>Causas profundas: imperialismo, nacionalismo, armamentismo, alianzas. Detonante: el atentado de Sarajevo.</p><p class="sol-ok">El atentado fue la chispa, no la causa.</p>'),
        dict(t='Versalles', enun='¿Por qué el Tratado de Versalles se considera una de las causas de la Segunda Guerra Mundial?',
             sol='<p>Humilló a Alemania con culpa, reparaciones y pérdidas, lo que alimentó el resentimiento que aprovechó el nazismo.</p><p class="sol-ok">Paz punitiva y revanchismo.</p>'),
        dict(t='Rusia', enun='¿Qué prometía el lema «Paz, pan y tierra»?',
             sol='<p>Salir de la guerra, acabar con el hambre y repartir la tierra a los campesinos.</p><p class="sol-ok">Las tres grandes demandas populares.</p>'),
    ],
    test=[
        dict(q='El atentado de Sarajevo fue en…', o=[
            ('1914', True, 'Junio de 1914.'),
            ('1917', False, 'Año de las revoluciones rusas.'),
            ('1918', False, 'Armisticio.'),
            ('1939', False, 'Segunda Guerra Mundial.')]),
        dict(q='La Triple Entente la formaban…', o=[
            ('Francia, Gran Bretaña y Rusia', True, 'Frente a la Triple Alianza.'),
            ('Alemania, Austria e Italia', False, 'Es la Triple Alianza.'),
            ('EE. UU., Japón y China', False, 'No.'),
            ('España, Portugal e Italia', False, 'No.')]),
        dict(q='Los bolcheviques estaban dirigidos por…', o=[
            ('Lenin', True, 'Tomaron el poder en octubre de 1917.'),
            ('Nicolás II', False, 'Era el zar.'),
            ('Marx', False, 'Murió en 1883.'),
            ('Bismarck', False, 'Fue canciller alemán.')]),
        dict(q='En la Primera Guerra Mundial, España…', o=[
            ('fue neutral', True, 'Y comerció con ambos bandos.'),
            ('luchó con Alemania', False, 'No.'),
            ('luchó con Francia', False, 'No.'),
            ('fue invadida', False, 'No.')]),
    ],
    trucos=['Causas profundas con «MAIN»: militarismo, alianzas, imperialismo, nacionalismo.', 'Separa febrero y octubre de 1917.', 'Relaciona Versalles con la Segunda Guerra Mundial.'],
    errores=['Confundir detonante con causa.', 'Pensar que la revolución de octubre trajo la democracia.', 'Olvidar el papel de las mujeres en la retaguardia.'],
    videos=[('dTWqQeHs1Dc', '¿Qué ocurrió durante la Primera Guerra Mundial?', 'Belén Montilla')],
    mas=r'''<p>Lee cartas de soldados de la Gran Guerra (muchas están digitalizadas en archivos europeos) y escribe una carta imaginaria desde las trincheras.</p>''',
)
