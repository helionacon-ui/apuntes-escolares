from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 230, (0, 10), (0, 10), pad=34)
    P.axes(xt=[], yt=[], xl='avance de la reacción', yl='energía')
    P.curve(lambda x: 3 + 5.5 * 2.718 ** (-((x - 5) / 1.4) ** 2) - 2 * (1 / (1 + 2.718 ** (-(x - 5) * 1.6))), 0.3, 9.7, C4)
    P.curve(lambda x: 3 + 2.8 * 2.718 ** (-((x - 5) / 1.4) ** 2) - 2 * (1 / (1 + 2.718 ** (-(x - 5) * 1.6))), 0.3, 9.7, C6)
    P.label(0.6, 3.6, 'reactivos', FG, 12, 'start', True)
    P.label(9.4, 1.6, 'productos', FG, 12, 'end', True)
    P.label(5, 8.4, 'sin catalizador', C4, 12, 'middle', True)
    P.label(6.6, 5.4, 'con catalizador', C6, 12, 'start', True)
    f1 = P.render('Diagrama de energía de una reacción exotérmica con y sin catalizador')
    rows = [('Temperatura', 'más rápida: choques más energéticos', C4), ('Concentración', 'más rápida: más choques', AC), ('Superficie', 'más rápida si está troceado', C2),
            ('Catalizador', 'baja la energía de activación', C6), ('Exotérmica', 'desprende energía (combustión)', C5), ('Endotérmica', 'absorbe energía (cocinar un huevo)', C3)]
    f2 = tabla(rows, x2=120, size=12.5, label='Velocidad y energía')
    return [('Energía de activación', f1, 'El catalizador abre un camino con una «colina» más baja.'),
            ('Factores', f2, 'Todo lo que aumenta los choques eficaces acelera la reacción.')]


T = dict(
    n=5, id='reacciones', titulo='Las reacciones químicas', bloque='El cambio', saberes=['E1'],
    objetivo='Interpretar una reacción con la teoría de colisiones, ajustar ecuaciones químicas aplicando la ley de conservación de la masa, y explicar la energía y los factores que influyen en la velocidad de reacción.',
    flash=[
        'Reacción química: los reactivos se transforman en productos nuevos.',
        'Lavoisier: la masa se conserva → hay que ajustar la ecuación.',
        'Teoría de colisiones: reaccionan los choques con energía y orientación adecuadas.',
        'Exotérmica (desprende energía) o endotérmica (absorbe).',
        'Velocidad: temperatura, concentración, superficie y catalizadores.',
    ],
    cero=[
        'En una reacción química unas sustancias se convierten en otras.',
        'Los átomos no se crean ni se destruyen: solo se reorganizan.',
        'Algunas reacciones son rápidas (explosión) y otras lentas (oxidación del hierro).',
    ],
    fondo=[
        ('Ajustar ecuaciones', r'''<p>Según la <b>ley de Lavoisier</b>, la masa total se conserva. Por eso en la ecuación debe haber el mismo número de átomos de cada elemento a cada lado. Se ajusta con coeficientes, nunca cambiando subíndices: CH₄ + 2 O₂ → CO₂ + 2 H₂O.</p>'''),
        ('Teoría de colisiones y energía', r'''<p>Las partículas deben chocar con suficiente energía (la <b>energía de activación</b>) y orientación adecuada para romper enlaces y formar otros nuevos. Si los productos tienen menos energía que los reactivos, la reacción es <b>exotérmica</b> (combustiones, la cal viva con agua); si tienen más, es <b>endotérmica</b> (fotosíntesis, descomposición del carbonato de calcio en un horno).</p>'''),
        ('Velocidad de reacción', r'''<p>Aumenta con la <b>temperatura</b> (choques más energéticos), la <b>concentración</b> (más choques), la <b>superficie de contacto</b> (trocear o moler) y los <b>catalizadores</b>, que rebajan la energía de activación sin consumirse. El frigorífico frena las reacciones que estropean los alimentos; el catalizador de los coches transforma gases tóxicos; las enzimas son catalizadores biológicos.</p>
<div class="box trap"><b>Cuidado</b> El catalizador no cambia cuánta energía se desprende: solo hace la reacción más rápida.</div>'''),
    ],
    reel='fq2-t5-reacciones', sim=('reaccion', 'Acelera la reacción', 'Cambia la temperatura, la concentración del ácido, el tamaño del mármol y añade catalizador: verás cómo cambia la velocidad de la reacción.'),
    ejemplos=[
        dict(t='Ajuste', enun='Ajusta: H₂ + O₂ → H₂O.',
             sol='<p>2 H₂ + O₂ → 2 H₂O (4 H y 2 O a cada lado).</p><p class="sol-ok">2, 1, 2.</p>'),
        dict(t='Conservación', enun='Quemamos 12 g de carbono con 32 g de oxígeno. ¿Cuánto CO₂ se forma si reaccionan por completo?',
             sol='<p>Por conservación de la masa: 12 + 32 = 44 g.</p><p class="sol-ok">44 g de CO₂.</p>'),
        dict(t='Velocidad', enun='¿Por qué una pastilla efervescente se disuelve antes en agua caliente y triturada?',
             sol='<p>La temperatura da más energía a los choques y triturarla aumenta la superficie de contacto.</p><p class="sol-ok">Temperatura y superficie.</p>'),
    ],
    test=[
        dict(q='Para ajustar una ecuación se cambian…', o=[
            ('los coeficientes', True, 'Delante de las fórmulas.'),
            ('los subíndices', False, '¡Cambiarías la sustancia!'),
            ('los símbolos', False, 'No.'),
            ('las flechas', False, 'No.')]),
        dict(q='Una reacción exotérmica…', o=[
            ('desprende energía', True, 'Como una combustión.'),
            ('absorbe energía', False, 'Endotérmica.'),
            ('no cambia la energía', False, 'No.'),
            ('crea masa', False, 'No.')]),
        dict(q='Un catalizador…', o=[
            ('acelera la reacción sin gastarse', True, 'Baja la energía de activación.'),
            ('se consume como un reactivo', False, 'No.'),
            ('cambia los productos', False, 'No.'),
            ('aumenta la energía desprendida', False, 'No.')]),
        dict(q='En el frigorífico los alimentos duran más porque…', o=[
            ('baja la temperatura y la velocidad de reacción', True, 'Menos choques eficaces.'),
            ('no hay oxígeno', False, 'Sí hay.'),
            ('aumenta la concentración', False, 'No.'),
            ('hay catalizadores', False, 'No.')]),
    ],
    trucos=['Ajusta primero los elementos que aparecen en un solo compuesto y deja H y O para el final.', 'Cada 10 °C la velocidad se duplica, más o menos.', 'Catalizador = atajo.'],
    errores=['Cambiar subíndices para ajustar.', 'Pensar que la masa se pierde al quemar.', 'Creer que el catalizador se gasta.'],
    videos=[('bUCZHrVJnB4', 'Velocidad de reacción y teoría de colisiones', 'AntonioProfe')],
    mas=r'''<p>Experimento casero: echa una pastilla efervescente entera y otra triturada en vasos de agua fría y caliente, y cronometra cuánto tardan.</p>''',
)
