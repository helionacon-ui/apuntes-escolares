from svgs import *
from ._fig import tabla, caja


def figs():
    b = arrow_defs()
    pasos = [('Observación', AC), ('Hipótesis', C2), ('Predicción', C3), ('Experimento', C4), ('¿Se cumple?', C6)]
    for i, (t, c) in enumerate(pasos):
        x = 8 + i * 106
        b += caja(x, 40, 96, 44, t, [], c, 11.5)
        if i < 4:
            b += line(x + 97, 62, x + 105, 62, FG, 2, arrow=True)
    b += txt(270, 120, 'Sí → se corrobora (provisionalmente) · No → se refuta (Popper)', FG, 12.5, 'middle', True)
    b += txt(270, 146, 'Ninguna cantidad de cisnes blancos prueba que todos lo sean;', FG, 12, 'middle')
    b += txt(270, 166, 'un solo cisne negro basta para refutarlo.', FG, 12, 'middle')
    f1 = svg(540, 185, b, 'Método hipotético-deductivo')
    rows = [('Inductivismo', 'la ciencia generaliza a partir de observaciones', AC), ('Falsacionismo (Popper)', 'una teoría es científica si se puede refutar', C2),
            ('Paradigmas (Kuhn)', 'ciencia normal → anomalías → crisis → revolución', C3), ('Pseudociencia', 'no admite refutación: astrología, homeopatía', C4)]
    f2 = tabla(rows, x2=170, size=12.5, label='Filosofías de la ciencia')
    return [('Método', f1, 'Las hipótesis se ponen a prueba deduciendo consecuencias observables.'),
            ('Teorías', f2, 'Kuhn: el cambio de Ptolomeo a Copérnico fue un cambio de paradigma.')]


T = dict(
    n=4, id='ciencia', titulo='La ciencia y su método', bloque='Conocimiento y realidad', saberes=['B3'],
    objetivo='Explicar el método hipotético-deductivo, el problema de la inducción, el falsacionismo de Popper y los paradigmas de Kuhn, y distinguir ciencia de pseudociencia.',
    flash=[
        'Método hipotético-deductivo: hipótesis → predicción → contrastación.',
        'Problema de la inducción (Hume): los casos pasados no garantizan los futuros.',
        'Popper: una teoría es científica si es falsable.',
        'Kuhn: la ciencia avanza por revoluciones que cambian el paradigma.',
        'Pseudociencia: se presenta como ciencia pero no admite refutación.',
    ],
    cero=[
        'La ciencia propone explicaciones y las pone a prueba.',
        'Una buena teoría arriesga: dice qué observaciones la harían falsa.',
        'Las teorías científicas pueden cambiar con nuevas pruebas.',
    ],
    fondo=[
        ('El método', r'''<p>Ante un problema, el científico propone una <b>hipótesis</b>, deduce de ella <b>predicciones</b> y las compara con la experiencia mediante <b>experimentos</b> controlados. Si fallan, la hipótesis se rechaza; si se cumplen, se mantiene de forma provisional. Semmelweis comprobó así que lavarse las manos reducía la fiebre puerperal en los partos.</p>'''),
        ('El problema de la inducción', r'''<p>Hume señaló que ningún número de casos observados justifica lógicamente una ley universal: que el sol haya salido siempre no prueba que salga mañana. Bertrand Russell lo ilustró con el pavo que cada día recibe comida y concluye que siempre será así… hasta Navidad.</p>'''),
        ('Popper y Kuhn', r'''<p><b>Karl Popper</b> propuso el <b>falsacionismo</b>: no podemos verificar definitivamente una teoría, pero sí refutarla. Una teoría es científica si prohíbe algo observable. La astrología, que se adapta a cualquier resultado, no lo es. <b>Thomas Kuhn</b> observó que la ciencia trabaja dentro de un <b>paradigma</b> (conjunto de teorías, métodos y problemas compartidos) hasta que se acumulan anomalías y se produce una <b>revolución científica</b>, como la copernicana o la relatividad de Einstein.</p>'''),
        ('Ciencia, técnica y sociedad', r'''<p>La ciencia no es neutral en sus aplicaciones: plantea problemas éticos (energía nuclear, edición genética, IA) y depende de financiación y valores sociales. Su fuerza está en ser un saber público, revisable y autocorrectivo.</p>
<div class="box trap"><b>Cuidado</b> «Es solo una teoría» no significa «es una suposición»: en ciencia, una teoría es un conjunto de explicaciones muy contrastado.</div>'''),
    ],
    reel='fi1-t4-ciencia', sim=('falsacion', 'Cisnes y falsación', 'Pon a prueba la hipótesis «todos los cisnes son blancos»: observa cisnes uno a uno. Verás que muchas confirmaciones no prueban la ley, pero una refutación la derriba.'),
    ejemplos=[
        dict(t='Falsable o no', enun='¿Son falsables? a) «El agua hierve a 100 °C a 1 atm». b) «Los géminis son comunicativos, salvo cuando no lo son».',
             sol=r'''<p class="sol-ok">a) Sí: una medida distinta la refutaría. b) No: cualquier resultado la confirma; no es científica.</p>'''),
        dict(t='Paradigma', enun='Explica por qué el paso del geocentrismo al heliocentrismo es una revolución científica según Kuhn.',
             sol=r'''<p>El modelo de Ptolomeo acumulaba anomalías y añadía epiciclos; Copérnico, Kepler y Galileo propusieron un marco nuevo que cambió problemas, métodos y la imagen del mundo.</p><p class="sol-ok">Cambio de paradigma tras una crisis.</p>'''),
        dict(t='Inducción', enun='¿Qué problema muestra el ejemplo del pavo de Russell?',
             sol=r'''<p class="sol-ok">Que la repetición de casos no garantiza el futuro: la inducción no da certeza lógica.</p>'''),
    ],
    test=[
        dict(q='Según Popper, una teoría es científica si…', o=[('puede ser refutada por la experiencia', True, 'Falsabilidad.'), ('está verificada para siempre', False, 'Imposible.'), ('la cree la mayoría', False, 'No.'), ('es matemática', False, 'No.')]),
        dict(q='El concepto de «paradigma» es de…', o=[('Kuhn', True, 'La estructura de las revoluciones científicas.'), ('Popper', False, 'No.'), ('Hume', False, 'No.'), ('Descartes', False, 'No.')]),
        dict(q='El problema de la inducción lo planteó…', o=[('Hume', True, 'S. XVIII.'), ('Kant', False, 'Respondió a Hume.'), ('Platón', False, 'No.'), ('Kuhn', False, 'No.')]),
        dict(q='La homeopatía se considera…', o=[('una pseudociencia', True, 'Sus resultados no superan el placebo.'), ('una ciencia natural', False, 'No.'), ('una rama de la química', False, 'No.'), ('un paradigma científico', False, 'No.')]),
    ],
    trucos=['Popper: refutar, no verificar.', 'Kuhn: ciencia normal, crisis, revolución.', 'Pon el ejemplo de los cisnes negros.'],
    errores=['Decir que la ciencia demuestra verdades absolutas.', 'Confundir teoría científica con hipótesis sin pruebas.', 'Atribuir el falsacionismo a Kuhn.'],
    videos=[('Qpbz6qmg_H8','Qué es la falsabilidad en Karl Popper','Revista Horizonte Independiente'), ('UUGSqy2RHIA','Thomas Kuhn, los paradigmas y las revoluciones científicas','Lucas Zenz')],
    mas=r'''<p>Investiga el caso de Semmelweis: ¿por qué tardaron tanto los médicos en aceptar su hipótesis? Relaciónalo con la idea de paradigma.</p>''',
)
