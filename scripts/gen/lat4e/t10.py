from svgs import *
from ._fig import tabla, eje


def figs():
    ev = [(-753, 'fundación (leyenda)', C4, 0), (-509, 'República', AC, 1), (-264, 'guerras púnicas', C3, 0), (-218, 'Hispania', C6, 1),
          (-44, 'muerte de César', C5, 2), (-27, 'Augusto', C4, 3), (212, 'ciudadanía', C2, 0), (395, 'división', MU, 1), (476, 'fin de Occidente', C4, 2)]
    f1 = eje(ev, -800, 500, 520, 'Historia de Roma')
    rows = [('Monarquía', '753-509 a. C.: siete reyes, senado de ancianos', C3), ('República', '509-27 a. C.: cónsules, senado, comicios', AC),
            ('Magistraturas', 'cuestor → edil → pretor → cónsul (cursus honorum)', C2), ('Tribunos', 'de la plebe: derecho de veto', C5),
            ('Imperio', '27 a. C.-476 d. C.: el emperador concentra el poder', C4), ('Bajo Imperio', 'crisis del s. III, Diocleciano, Constantino', MU)]
    f2 = tabla(rows, x2=120, size=12, label='Etapas e instituciones')
    return [('Línea del tiempo', f1, 'Roma pasó de pequeña ciudad del Lacio a dominar todo el Mediterráneo, al que llamaban mare nostrum.'),
            ('Etapas e instituciones', f2, 'En la República nadie debía concentrar el poder: las magistraturas eran anuales y colegiadas (dos cónsules).')]


T = dict(
    n=10, id='historia', titulo='Historia de Roma: monarquía, república e imperio', bloque='La Antigüedad clásica', saberes=['D1'],
    objetivo='Situar en el tiempo las tres etapas de la historia de Roma, explicar sus instituciones principales y relacionar algunos hechos clave con Hispania.',
    flash=[
        'Monarquía (753-509 a. C.): siete reyes, según la tradición.',
        'República (509-27 a. C.): dos cónsules, senado y asambleas.',
        'Guerras púnicas contra Cartago: Roma domina el Mediterráneo.',
        'Imperio (27 a. C.-476 d. C.): Augusto, primer emperador.',
        '476: cae el Imperio de Occidente.',
    ],
    cero=[
        'Roma empezó como una aldea junto al río Tíber.',
        'En mil años llegó a dominar todo el Mediterráneo.',
        'Pasó por tres formas de gobierno: reyes, república y emperadores.',
    ],
    fondo=[
        ('Monarquía', r'''<p>Según la leyenda, Rómulo fundó Roma en el 753 a. C. Siguieron siete reyes, aconsejados por un senado de ancianos. El último, Tarquinio el Soberbio, fue expulsado en el 509 a. C. Desde entonces los romanos desconfiaron de la palabra «rey» (<i>rex</i>).</p>'''),
        ('República', r'''<p>El poder se repartió entre magistrados elegidos por un año y de dos en dos, como los <b>cónsules</b>; el <b>senado</b>, formado por antiguos magistrados; y las <b>asambleas</b> del pueblo. Los plebeyos lucharon por la igualdad con los patricios. Roma venció a Cartago en las <b>guerras púnicas</b> (264-146 a. C.): en la segunda, Escipión tomó Carthago Nova (209 a. C.). Las guerras civiles del siglo I a. C., con figuras como Julio César, acabaron con la República.</p>'''),
        ('Imperio', r'''<p>En el 27 a. C., Octavio recibió el título de <b>Augusto</b> y concentró el poder. Comenzó una larga etapa de paz (<i>pax Romana</i>). En el siglo III llegó una grave crisis; en el 395 el Imperio se dividió en Occidente y Oriente, y en el 476 cayó el de Occidente. El de Oriente (bizantino) duró hasta 1453.</p>
<div class="box trap"><b>Cuidado</b> Julio César nunca fue emperador: fue dictador. El primer emperador fue Augusto.</div>'''),
    ],
    reel='la4-t10-historia', sim=('cronologia', 'Ordena la historia de Roma', 'Pulsa los acontecimientos del más antiguo al más reciente. Si te equivocas, verás la fecha.'),
    ejemplos=[
        dict(t='Etapas', enun='Ordena: Augusto, fundación, caída de Occidente, expulsión de Tarquinio.',
             sol='<p>Fundación (753 a. C.) → expulsión de Tarquinio (509 a. C.) → Augusto (27 a. C.) → caída (476 d. C.).</p><p class="sol-ok">Monarquía, República, Imperio.</p>'),
        dict(t='Instituciones', enun='¿Por qué había dos cónsules y no uno?',
             sol='<p>Para que nadie concentrara el poder: cada uno podía frenar al otro, y solo duraban un año.</p><p class="sol-ok">Colegialidad y anualidad.</p>'),
        dict(t='Hispania', enun='¿Qué relación tienen las guerras púnicas con Cartagena?',
             sol='<p>Cartagena era la Qart Hadasht cartaginesa; Escipión la conquistó en el 209 a. C., durante la segunda guerra púnica.</p><p class="sol-ok">209 a. C.</p>'),
    ],
    test=[
        dict(q='El primer emperador fue…', o=[
            ('Augusto', True, '27 a. C.'),
            ('Julio César', False, 'Fue dictador.'),
            ('Rómulo', False, 'Rey legendario.'),
            ('Nerón', False, 'Posterior.')]),
        dict(q='En la República gobernaban…', o=[
            ('dos cónsules elegidos cada año', True, 'Colegialidad.'),
            ('un rey', False, 'Eso era la Monarquía.'),
            ('un emperador', False, 'Imperio.'),
            ('el papa', False, 'No.')]),
        dict(q='Las guerras púnicas enfrentaron a Roma con…', o=[
            ('Cartago', True, 'Púnico = cartaginés.'),
            ('Grecia', False, 'No.'),
            ('Egipto', False, 'No.'),
            ('los galos', False, 'No.')]),
        dict(q='El Imperio romano de Occidente cayó en…', o=[
            ('476', True, 'Fin de la Edad Antigua.'),
            ('753 a. C.', False, 'Fundación.'),
            ('1453', False, 'Cae el de Oriente.'),
            ('27 a. C.', False, 'Comienzo.')]),
    ],
    trucos=['753 – 509 – 27 a. C. – 476: cuatro fechas clave.', 'Púnico = cartaginés.', 'César, dictador; Augusto, emperador.'],
    errores=['Llamar emperador a Julio César.', 'Pensar que Roma cayó entera en 476.', 'Confundir Cartago (Túnez) con Carthago Nova (Cartagena).'],
    videos=[('CKqx-VMqJwE', 'Antigua Roma: monarquía, república e imperio (resumen)', 'Chelsea Barker')],
    mas=r'''<p>Haz una línea del tiempo con diez hechos de la historia de Roma y marca en otro color los que ocurrieron en Hispania.</p>''',
)
