from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1914.5, 'Sarajevo', C5, 0), (1914.8, 'Marne', AC, 1), (1916, 'Verdún', AC, 2), (1917.2, 'Revolución de febrero', C4, 3),
              (1917.3, 'EE. UU. entra', C2, 0), (1917.8, 'Revolución de octubre', C4, 1), (1918.9, 'Armisticio', C6, 2), (1919.5, 'Versalles', C3, 3)], 1914, 1920,
             label='Cronología de la Primera Guerra Mundial y la Revolución rusa')
    rows = [('Triple Alianza', 'Alemania, Austria-Hungría (Italia)', C5), ('Triple Entente', 'Francia, Reino Unido, Rusia', AC),
            ('Guerra de movimientos', '1914: avance alemán, Marne', C3), ('Guerra de trincheras', '1915-1917: desgaste', C4), ('Fin', '1918: armisticio', C6)]
    f2 = tabla(rows, x2=195, size=13, label='Bloques y fases de la guerra')
    return [('Cronología', f1, 'La guerra y la revolución se cruzan en 1917.'),
            ('Bloques y fases', f2, 'Italia cambió de bando en 1915.')]


T = dict(
    n=7, id='gran-guerra', titulo='La Primera Guerra Mundial y la Revolución rusa', bloque='Sociedades en el tiempo', saberes=['A5'],
    objetivo='Explicar las causas, fases y consecuencias de la Primera Guerra Mundial y el proceso de la Revolución rusa hasta la creación de la URSS.',
    flash=[
        'Causas: imperialismo, nacionalismos, carrera de armamentos, sistema de alianzas.',
        'Detonante: asesinato del archiduque Francisco Fernando en Sarajevo (28 de junio de 1914).',
        'Guerra total y de trincheras; 1917: entra EE. UU. y sale Rusia.',
        'Tratado de Versalles (1919): Alemania culpable, reparaciones; Sociedad de Naciones.',
        'Rusia 1917: febrero (cae el zar) y octubre (bolcheviques de Lenin). URSS en 1922.',
    ],
    cero=[
        'Fue la primera guerra industrial: ametralladoras, gases, tanques.',
        'Murieron más de nueve millones de soldados.',
        'En Rusia, la guerra provocó una revolución comunista.',
    ],
    fondo=[
        ('Causas', r'''<p>Rivalidades <b>imperialistas</b> (crisis marroquíes), <b>nacionalismos</b> (revancha francesa por Alsacia y Lorena, paneslavismo en los Balcanes), <b>carrera de armamentos</b> (rivalidad naval anglo-alemana) y un sistema de <b>alianzas</b> que convertía cualquier conflicto local en general. Era la «paz armada». El 28 de junio de 1914 un nacionalista serbio asesinó en Sarajevo al heredero austrohúngaro; Austria declaró la guerra a Serbia y las alianzas se activaron.</p>'''),
        ('Desarrollo', r'''<p>Alemania intentó vencer rápido a Francia, pero fue frenada en el <b>Marne</b> (1914). El frente occidental se estancó en una <b>guerra de trincheras</b> (Verdún, el Somme, 1916). Fue una <b>guerra total</b>: economía dirigida, propaganda y mujeres ocupando puestos industriales. En 1917 entró <b>EE. UU.</b> (guerra submarina alemana) y Rusia se retiró. Alemania firmó el armisticio el 11 de noviembre de 1918. España fue neutral y su economía se benefició.</p>'''),
        ('La paz', r'''<p>En la <b>Conferencia de París</b> los vencedores impusieron el <b>Tratado de Versalles</b> (1919): Alemania, declarada culpable, perdió territorios y colonias, fue desmilitarizada y tuvo que pagar enormes reparaciones. Desaparecieron los imperios austrohúngaro, otomano y ruso, y nacieron nuevos Estados (Polonia, Checoslovaquia, Yugoslavia). Se creó la <b>Sociedad de Naciones</b>, sin EE. UU.</p>'''),
        ('La Revolución rusa', r'''<p>Rusia era un imperio autocrático, campesino y atrasado. La derrota y el hambre provocaron la <b>revolución de febrero de 1917</b>: abdicó el zar Nicolás II y gobernó un Gobierno provisional, junto a los <b>sóviets</b>. En <b>octubre</b>, los bolcheviques de <b>Lenin</b> tomaron el poder: paz con Alemania (Brest-Litovsk), reparto de tierras, nacionalizaciones. Tras una guerra civil (1918-1921) contra los «blancos», nació la <b>URSS</b> en 1922. A la muerte de Lenin (1924), Stalin impuso una dictadura totalitaria con planes quinquenales, colectivización forzosa y el terror del Gulag.</p>
<div class="box trap"><b>Cuidado</b> Febrero y octubre de 1917 son dos revoluciones distintas: la primera liberal, la segunda bolchevique.</div>'''),
    ],
    reel='hm1-t7-guerra', sim=('alianzas', 'Del atentado a la guerra', 'Sigue paso a paso cómo el atentado de Sarajevo activó las alianzas y arrastró a Europa a la guerra en cinco semanas.'),
    ejemplos=[
        dict(t='Causas', enun='Distingue causas profundas y detonante de la Primera Guerra Mundial.',
             sol=r'''<p class="sol-ok">Profundas: imperialismo, nacionalismos, armamentos, alianzas. Detonante: el atentado de Sarajevo.</p>'''),
        dict(t='Versalles', enun='¿Por qué se dice que Versalles sembró la Segunda Guerra Mundial?',
             sol=r'''<p class="sol-ok">Humilló a Alemania (culpa, reparaciones, pérdidas territoriales) y alimentó el revanchismo que explotó el nazismo.</p>'''),
        dict(t='Rusia', enun='¿Qué prometían los bolcheviques con el lema «paz, pan y tierra»?',
             sol=r'''<p class="sol-ok">Salir de la guerra, acabar con el hambre y repartir la tierra entre los campesinos.</p>'''),
    ],
    test=[
        dict(q='El detonante de la guerra fue…', o=[('el atentado de Sarajevo', True, '28 de junio de 1914.'), ('la invasión de Polonia', False, '1939.'), ('la Revolución rusa', False, 'No.'), ('el hundimiento del Lusitania', False, '1915.')]),
        dict(q='EE. UU. entró en la guerra en…', o=[('1917', True, 'Guerra submarina.'), ('1914', False, 'No.'), ('1918', False, 'No.'), ('1916', False, 'No.')]),
        dict(q='En octubre de 1917 tomaron el poder…', o=[('los bolcheviques', True, 'Lenin.'), ('los zaristas', False, 'No.'), ('los liberales', False, 'Febrero.'), ('los mencheviques', False, 'No.')]),
        dict(q='La Sociedad de Naciones nació…', o=[('tras la Primera Guerra Mundial', True, '1919-1920.'), ('tras la Segunda', False, 'ONU.'), ('en 1815', False, 'No.'), ('en 1949', False, 'OTAN.')]),
    ],
    trucos=['Causas: IMNA (imperialismo, militarismo, nacionalismo, alianzas).', 'Fases: movimientos → trincheras → 1917 → 1918.', 'Rusia: febrero (zar cae), octubre (Lenin).'],
    errores=['Decir que España participó en la guerra.', 'Confundir las dos revoluciones de 1917.', 'Olvidar los nuevos Estados de 1919.'],
    videos=[('dTWqQeHs1Dc','¿Qué ocurrió durante la Primera Guerra Mundial?','Belén Montilla')],
    mas=r'''<p>Lee cartas de soldados de las trincheras (hay colecciones en línea) y escribe qué te sorprende de su vida diaria.</p>''',
)
