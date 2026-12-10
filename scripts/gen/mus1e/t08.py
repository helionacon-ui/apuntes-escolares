from svgs import *
from ._fig import tabla


def figs():
    rows = [('Fechas', '1600-1750 aproximadamente', AC), ('Rasgo clave', 'bajo continuo: una línea grave y acordes que acompañan', C2), ('Contraste', 'fuerte / piano, solista / grupo', C3),
            ('Formas vocales', 'ópera, oratorio, cantata', C4), ('Formas instr.', 'concierto, suite, fuga, sonata barroca', C5), ('Nombres', 'Monteverdi, Vivaldi, Bach, Händel', C6)]
    f1 = tabla(rows, x2=120, size=12, label='El Barroco')
    rows2 = [('1607', 'Orfeo, de Monteverdi: una de las primeras óperas', AC), ('1725', 'se publican Las cuatro estaciones, de Vivaldi', C2), ('1721', 'Conciertos de Brandemburgo, de Bach', C3),
             ('1742', 'El Mesías, de Händel, se estrena en Dublín', C4), ('1750', 'muere J. S. Bach: fin convencional del Barroco', C5)]
    f2 = tabla(rows2, x2=90, size=12, label='Hitos del Barroco')
    return [('Rasgos', f1, 'El bajo continuo lo tocaban un clave u órgano y un instrumento grave.'),
            ('Hitos', f2, 'El Barroco inventa la ópera y el concierto.')]


T = dict(
    n=8, id='barroco', titulo='El Barroco', bloque='Historia de la música', saberes=['A2', 'A3'],
    objetivo='Reconocer los rasgos de la música barroca (bajo continuo, contraste, ornamentación), las formas vocales e instrumentales y los principales compositores.',
    flash=[
        'Barroco: 1600-1750.',
        'Bajo continuo: base armónica que acompaña toda la obra.',
        'Nace la ópera (Monteverdi, 1607).',
        'Concierto: solista o grupo frente a la orquesta (Vivaldi).',
        'Bach y Händel: cumbres del final del Barroco.',
    ],
    cero=[
        'El Barroco es la época de los contrastes y los adornos.',
        'Muchos músicos trabajaban para iglesias o cortes.',
        'Las cuatro estaciones es una de sus obras más conocidas.',
    ],
    fondo=[
        ('Rasgos', r'''<p>La música barroca busca <b>emocionar</b> con contrastes: fuerte y piano, rápido y lento, solista y conjunto. Su base es el <b>bajo continuo</b>: una línea grave que suena sin parar y sobre la que el clave o el órgano improvisan acordes. Las melodías se llenan de <b>adornos</b> y el ritmo es enérgico y regular. Se consolida el sistema de tonalidades mayor y menor.</p>'''),
        ('Formas', r'''<p><b>Vocales</b>: la <b>ópera</b> (teatro cantado con orquesta: recitativos y arias), el <b>oratorio</b> (como la ópera pero religioso y sin escena: <i>El Mesías</i> de Händel) y la <b>cantata</b>. <b>Instrumentales</b>: el <b>concierto</b> (un solista o un pequeño grupo dialoga con la orquesta), la <b>suite</b> (serie de danzas), la <b>fuga</b> (un tema que entra imitado en cada voz) y la sonata.</p>'''),
        ('Compositores', r'''<p><b>Claudio Monteverdi</b> (<i>Orfeo</i>), <b>Antonio Vivaldi</b> (<i>Las cuatro estaciones</i>), <b>Johann Sebastian Bach</b> (fugas, cantatas, <i>Conciertos de Brandemburgo</i>), <b>Georg Friedrich Händel</b> (<i>El Mesías</i>, <i>Música acuática</i>). En España nace la <b>zarzuela</b> en el siglo XVII y Domenico Scarlatti compone en la corte de Madrid cientos de sonatas para clave.</p>
<div class="box trap"><b>Cuidado</b> El violín, el clave y el órgano son instrumentos protagonistas; el piano aún no se usaba de forma habitual.</div>'''),
    ],
    reel='mu1-t8-barroco', sim=('barroco', 'Detective del Barroco', 'Lee cada pista y decide si se refiere a una ópera, un concierto, un oratorio, una fuga o una suite.'),
    ejemplos=[
        dict(t='Forma', enun='Una obra en tres movimientos (rápido-lento-rápido) en la que un violín dialoga con la orquesta. ¿Qué forma es?',
             sol='<p>Solista frente a orquesta.</p><p class="sol-ok">Un concierto para solista (como los de Vivaldi).</p>'),
        dict(t='Ópera u oratorio', enun='¿En qué se diferencian?',
             sol='<p>Tema y escena.</p><p class="sol-ok">La ópera es teatro cantado con escenografía; el oratorio suele ser religioso y se canta sin representación.</p>'),
        dict(t='Bajo continuo', enun='¿Qué instrumentos lo tocaban?',
             sol='<p>Armonía + bajo.</p><p class="sol-ok">Un instrumento de teclado o cuerda pulsada (clave, órgano, laúd) y uno grave (violonchelo, viola da gamba, fagot).</p>'),
    ],
    test=[
        dict(q='El Barroco musical va aproximadamente de…', o=[
            ('1600 a 1750', True, 'De Monteverdi a la muerte de Bach.'),
            ('1450 a 1600', False, 'Renacimiento.'),
            ('1750 a 1820', False, 'Clasicismo.'),
            ('1820 a 1900', False, 'Romanticismo.')]),
        dict(q='Las cuatro estaciones son de…', o=[
            ('Vivaldi', True, 'Conciertos para violín.'),
            ('Mozart', False, 'Clasicismo.'),
            ('Beethoven', False, 'Clasicismo-Romanticismo.'),
            ('Victoria', False, 'Renacimiento.')]),
        dict(q='En una fuga…', o=[
            ('un tema entra imitado en distintas voces', True, 'Imitación.'),
            ('se alternan danzas', False, 'Eso es la suite.'),
            ('hay escenografía', False, 'Eso es la ópera.'),
            ('canta un coro de niños', False, 'No.')]),
        dict(q='El Mesías de Händel es…', o=[
            ('un oratorio', True, 'Religioso y sin escena.'),
            ('una ópera cómica', False, 'No.'),
            ('una suite', False, 'No.'),
            ('una sinfonía', False, 'No.')]),
    ],
    trucos=['Barroco = bajo continuo + contraste.', 'Vivaldi concierto, Bach fuga, Händel oratorio.', '1600-1750: de Orfeo a la muerte de Bach.'],
    errores=['Situar a Mozart en el Barroco.', 'Confundir ópera y oratorio.', 'Pensar que el piano era el teclado barroco.'],
    videos=[('yN9CEwmcfpw', 'Barroco musical: Bach, Vivaldi y la ópera', 'Tutoriales Musicales')],
    mas=r'''<p>Escucha «La primavera» de Las cuatro estaciones y anota qué sonidos de la naturaleza imitan los violines (pájaros, tormenta, arroyos).</p>''',
)
