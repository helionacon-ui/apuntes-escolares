from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1947, 'Plan Marshall', AC, 0), (1949, 'OTAN', AC, 1), (1950, 'Corea', C5, 2), (1955, 'Pacto de Varsovia', C4, 3),
              (1961, 'Muro de Berlín', C4, 0), (1962, 'misiles de Cuba', C5, 1), (1975, 'fin de Vietnam', C3, 2), (1989, 'cae el Muro', C6, 3)], 1945, 1992,
             label='Cronología de la Guerra Fría')
    rows = [('Bloque occidental', 'EE. UU., capitalismo, democracia, OTAN', AC), ('Bloque oriental', 'URSS, comunismo, partido único, Varsovia', C4),
            ('Descolonización', 'India (1947), África (h. 1960)', C3), ('No alineados', 'Bandung (1955)', C6)]
    f2 = tabla(rows, x2=160, size=13, label='Bloques y Tercer Mundo')
    return [('Cronología', f1, 'Cuatro décadas de tensión sin guerra directa entre superpotencias.'),
            ('Bloques', f2, 'Muchos países nuevos intentaron no alinearse.')]


T = dict(
    n=10, id='guerra-fria', titulo='La Guerra Fría y la descolonización', bloque='Sociedades en el tiempo', saberes=['A8'],
    objetivo='Explicar la formación de los bloques, las crisis de la Guerra Fría y el proceso de descolonización de Asia y África.',
    flash=[
        'Guerra Fría (1947-1991): EE. UU. frente a URSS sin enfrentamiento directo.',
        'Doctrina Truman y Plan Marshall (1947); OTAN (1949) y Pacto de Varsovia (1955).',
        'Crisis: bloqueo de Berlín, Corea, misiles de Cuba (1962), Vietnam.',
        'Descolonización: India (1947), África (años 60), Argelia (1962).',
        'Conferencia de Bandung (1955): nacen los países no alineados.',
    ],
    cero=[
        'Tras 1945, dos superpotencias se repartieron la influencia mundial.',
        'Se amenazaban con armas nucleares, pero no luchaban directamente.',
        'A la vez, las colonias se independizaron.',
    ],
    fondo=[
        ('Dos bloques', r'''<p>El bloque <b>occidental</b> (EE. UU., Europa occidental): capitalismo y democracia liberal. El <b>oriental</b> (URSS y Europa del Este): comunismo y partido único. La <b>doctrina Truman</b> (1947) buscó contener el comunismo y el <b>Plan Marshall</b> ayudó a reconstruir Europa occidental. Alemania se dividió en dos Estados (1949). Se formaron alianzas militares: <b>OTAN</b> (1949) y <b>Pacto de Varsovia</b> (1955). Churchill habló de un «telón de acero».</p>'''),
        ('Crisis y coexistencia', r'''<p>Hubo conflictos indirectos: bloqueo de Berlín (1948-1949), guerra de <b>Corea</b> (1950-1953), construcción del <b>muro de Berlín</b> (1961), crisis de los <b>misiles de Cuba</b> (1962), la más cercana a una guerra nuclear, y guerra de <b>Vietnam</b> (hasta 1975). Hubo también etapas de distensión, carrera espacial (Sputnik, 1957; Luna, 1969) e intervenciones soviéticas en Hungría (1956) y Checoslovaquia (1968).</p>'''),
        ('La descolonización', r'''<p>Causas: debilidad de las metrópolis tras la guerra, nacionalismos, apoyo de la ONU y de las superpotencias. En Asia: <b>India</b> y Pakistán (1947), con la resistencia no violenta de <b>Gandhi</b>; Indonesia, Indochina (guerra contra Francia). En África, la mayoría de países se independizaron hacia <b>1960</b>; Argelia tras una dura guerra con Francia (1962).</p>'''),
        ('Tercer Mundo', r'''<p>En la <b>Conferencia de Bandung</b> (1955) países asiáticos y africanos defendieron la independencia y la neutralidad: los <b>no alineados</b>. Muchos sufrieron neocolonialismo (dependencia económica), dictaduras y conflictos fronterizos.</p>
<div class="box trap"><b>Cuidado</b> «Fría» no significa sin muertes: hubo guerras muy sangrientas como Corea y Vietnam, aunque las superpotencias no se enfrentaron directamente.</div>'''),
    ],
    reel='hm1-t10-fria', sim=('bloques', '¿Este u Oeste?', 'Clasifica países, organizaciones y líderes según su bloque, y explora las crisis de la Guerra Fría.'),
    ejemplos=[
        dict(t='Plan Marshall', enun='¿Qué objetivos económicos y políticos tenía el Plan Marshall?',
             sol=r'''<p class="sol-ok">Reconstruir Europa occidental y crear mercados para EE. UU.; y frenar el avance del comunismo.</p>'''),
        dict(t='Cuba', enun='¿Por qué la crisis de los misiles fue tan peligrosa?',
             sol=r'''<p class="sol-ok">La URSS instaló misiles nucleares en Cuba, a 150 km de EE. UU.; el mundo estuvo a punto de una guerra nuclear hasta que se retiraron.</p>'''),
        dict(t='Descolonización', enun='¿Qué método empleó Gandhi para la independencia de la India?',
             sol=r'''<p class="sol-ok">La resistencia no violenta y la desobediencia civil (marcha de la sal, boicot).</p>'''),
    ],
    test=[
        dict(q='La OTAN se fundó en…', o=[('1949', True, 'Bloque occidental.'), ('1955', False, 'Varsovia.'), ('1945', False, 'ONU.'), ('1961', False, 'Muro.')]),
        dict(q='El muro de Berlín se construyó en…', o=[('1961', True, 'Cayó en 1989.'), ('1949', False, 'No.'), ('1945', False, 'No.'), ('1989', False, 'Cayó.')]),
        dict(q='La India se independizó en…', o=[('1947', True, 'Gandhi, Nehru.'), ('1960', False, 'África.'), ('1955', False, 'Bandung.'), ('1962', False, 'Argelia.')]),
        dict(q='Los países no alineados nacieron en…', o=[('Bandung, 1955', True, 'Conferencia afroasiática.'), ('Yalta', False, 'No.'), ('Potsdam', False, 'No.'), ('Ginebra', False, 'No.')]),
    ],
    trucos=['Cada crisis con su década: 40 Berlín, 50 Corea, 60 Cuba y Muro, 70 Vietnam.', 'OTAN 49, Varsovia 55.', 'Descolonización: Asia en los 40, África en los 60.'],
    errores=['Creer que EE. UU. y la URSS lucharon directamente.', 'Confundir la construcción y la caída del Muro.', 'Olvidar a los países no alineados.'],
    videos=[('e3aHWoNLZ6g','La Guerra Fría, resumen en 5 minutos','Clases Particulares en Ávila')],
    mas=r'''<p>Investiga la carrera espacial: ¿qué logró primero la URSS y qué logró EE. UU.?</p>''',
)
