from svgs import *
from ._fig import tabla


def figs():
    rows = [('Ludismo', 'destrucción de máquinas (h. 1811)', MU), ('Cartismo', 'Carta del Pueblo: sufragio masculino', C2), ('Sindicatos', 'Trade Unions legales en 1824', C3),
            ('I Internacional', '1864, Londres', AC), ('II Internacional', '1889, París: 1.º de Mayo', C4)]
    f1 = tabla(rows, x2=140, size=13, label='Etapas del movimiento obrero')
    rows = [('Socialismo marxista', 'lucha de clases, partido, Estado obrero', C5), ('Anarquismo', 'abolir el Estado, acción directa', C6),
            ('Socialismo utópico', 'comunidades ideales (Owen)', C3), ('Sufragismo', 'voto de la mujer', C4)]
    f2 = tabla(rows, x2=170, size=13, label='Ideologías y movimientos sociales')
    return [('Organización', f1, 'De la protesta espontánea a las organizaciones internacionales.'),
            ('Ideologías', f2, 'Marx y Bakunin se enfrentaron en la I Internacional.')]


T = dict(
    n=5, id='obrero', titulo='El movimiento obrero y las luchas sociales', bloque='Sociedades en el tiempo', saberes=['A3', 'C1'],
    objetivo='Explicar la cuestión social de la industrialización, las ideologías obreras (socialismo y anarquismo), las Internacionales y la lucha por el sufragio femenino.',
    flash=[
        'Cuestión social: jornadas largas, salarios bajos, trabajo infantil.',
        'Ludismo → cartismo → sindicatos → partidos obreros.',
        'Marx: lucha de clases, plusvalía, dictadura del proletariado (Manifiesto, 1848).',
        'Bakunin: anarquismo, abolición inmediata del Estado.',
        'Sufragistas: Emmeline Pankhurst; Nueva Zelanda, primer país con voto femenino (1893).',
    ],
    cero=[
        'Los obreros de las fábricas vivían en condiciones muy duras.',
        'Se organizaron para conseguir mejores salarios y derechos.',
        'Las mujeres lucharon a la vez por el derecho al voto.',
    ],
    fondo=[
        ('La cuestión social', r'''<p>La industrialización creó un <b>proletariado</b> que solo poseía su trabajo: jornadas de 12 a 14 horas, salarios de subsistencia, trabajo de niños y mujeres peor pagado, barrios insalubres y ninguna protección ante el paro o la enfermedad.</p>'''),
        ('Primeras respuestas', r'''<p>El <b>ludismo</b> destruyó máquinas a las que culpaba del paro. Después llegaron las <b>sociedades de socorro mutuo</b>, los <b>sindicatos</b> (Trade Unions en Gran Bretaña) y el <b>cartismo</b>, que pidió el sufragio universal masculino en la Carta del Pueblo (1838).</p>'''),
        ('Marxismo y anarquismo', r'''<p><b>Karl Marx</b> y Engels explicaron la historia como lucha de clases: el capitalista se apropia de la <b>plusvalía</b> del trabajo; el proletariado debe tomar el poder, socializar los medios de producción y llegar a una sociedad sin clases. Proponían partidos obreros y participar en política. <b>Bakunin</b> y el <b>anarquismo</b> querían abolir el Estado de inmediato, mediante la acción directa y la huelga general; tuvo mucha fuerza en España. Ambos chocaron en la <b>I Internacional</b> (1864). La <b>II Internacional</b> (1889), socialista, fijó el 1.º de Mayo como día del trabajador.</p>'''),
        ('Sufragismo', r'''<p>Las mujeres reclamaron el voto y la igualdad legal. En Gran Bretaña, las <b>sufragistas</b> de Emmeline Pankhurst usaron métodos de protesta llamativos. Nueva Zelanda concedió el voto femenino en 1893; Gran Bretaña, parcialmente en 1918; España, en 1931 (Clara Campoamor).</p>
<div class="box trap"><b>Cuidado</b> Socialismo y anarquismo compartían objetivo (sociedad sin clases) pero discrepaban en el camino: partido y Estado obrero frente a abolición del Estado.</div>'''),
    ],
    reel='hm1-t5-obrero', sim=('ideologias', '¿Marx o Bakunin?', 'Lee cada afirmación y decide si es marxista, anarquista o liberal; después explora las etapas del movimiento obrero.'),
    ejemplos=[
        dict(t='Plusvalía', enun='Un obrero produce en una jornada valor por 10 € y cobra 4 €. ¿Qué es la plusvalía según Marx?',
             sol=r'''<p class="sol-ok">Los 6 € de diferencia, que se queda el capitalista.</p>'''),
        dict(t='Comparar', enun='¿Qué pensaría un anarquista de presentarse a las elecciones?',
             sol=r'''<p class="sol-ok">Lo rechazaría: participar en el Estado lo legitima. Prefiere la acción directa.</p>'''),
        dict(t='Fuente', enun='«Proletarios de todos los países, uníos». ¿Quién lo escribió y cuándo?',
             sol=r'''<p class="sol-ok">Marx y Engels, Manifiesto comunista, 1848.</p>'''),
    ],
    test=[
        dict(q='El ludismo consistía en…', o=[('destruir máquinas', True, 'Protesta primitiva.'), ('votar', False, 'No.'), ('fundar partidos', False, 'No.'), ('emigrar', False, 'No.')]),
        dict(q='El 1.º de Mayo lo fijó…', o=[('la II Internacional', True, '1889.'), ('la I Internacional', False, 'No.'), ('el cartismo', False, 'No.'), ('Bakunin', False, 'No.')]),
        dict(q='La abolición inmediata del Estado la defiende…', o=[('el anarquismo', True, 'Bakunin.'), ('el marxismo', False, 'Estado obrero primero.'), ('el liberalismo', False, 'No.'), ('el cartismo', False, 'No.')]),
        dict(q='El primer país con voto femenino fue…', o=[('Nueva Zelanda', True, '1893.'), ('Francia', False, '1944.'), ('España', False, '1931.'), ('Reino Unido', False, '1918, parcial.')]),
    ],
    trucos=['Del ludismo al partido: de lo espontáneo a lo organizado.', 'Marx = partido + Estado; Bakunin = sin Estado.', 'Une la lucha obrera con la sufragista.'],
    errores=['Confundir socialismo y anarquismo.', 'Decir que la II Internacional era anarquista.', 'Olvidar a las mujeres trabajadoras.'],
    videos=[('wyaww1S242o', 'Los orígenes del movimiento obrero (1800-1914)', 'Mundo e Historia')],
    mas=r'''<p>Investiga las huelgas mineras de La Unión a principios del siglo XX. ¿Qué reclamaban los trabajadores?</p>''',
)
