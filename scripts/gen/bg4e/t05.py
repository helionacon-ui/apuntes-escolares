from svgs import *
from ._fig import tabla


def figs():
    b = ''
    g = ['A', 'a']
    for i, x in enumerate(g):
        b += txt(150 + i * 90, 40, x, C4, 16, 'middle', True)
        b += txt(80, 95 + i * 60, g[i], C2, 16, 'middle', True)
    for i in range(2):
        for j in range(2):
            gt = ''.join(sorted(g[j] + g[i], key=lambda c: (c.islower(), c)))
            c = C6 if 'A' in gt else C5
            b += f'<rect x="{110 + j * 90}" y="{65 + i * 60}" width="80" height="50" rx="6" fill="{c}" opacity=".18" stroke="{c}"/>' + txt(150 + j * 90, 97 + i * 60, gt, c, 16, 'middle', True)
    b += txt(150 + 45, 20, 'gametos del padre (Aa)', C4, 11.5, 'middle') + txt(40, 200, 'gametos de la madre (Aa)', C2, 11.5, 'start')
    b += txt(330, 100, '3/4 dominante', C6, 12, 'start', True) + txt(330, 120, '1/4 recesivo', C5, 12, 'start', True)
    f1 = svg(440, 215, b, 'Cuadro de Punnett de Aa por Aa')
    rows = [('Gen', 'fragmento de ADN para un carácter', AC), ('Alelo', 'cada variante de un gen (A, a)', C2), ('Homocigoto', 'dos alelos iguales (AA, aa)', C5),
            ('Heterocigoto', 'dos alelos distintos (Aa)', C6), ('Genotipo', 'los alelos que tiene', C3), ('Fenotipo', 'lo que se ve o se mide', C4)]
    f2 = tabla(rows, x2=120, size=12.5, label='Vocabulario de genética')
    return [('Punnett', f1, 'El cruce de dos heterocigotos da la proporción 3:1.'),
            ('Vocabulario', f2, 'Domina estas palabras antes de resolver problemas.')]


T = dict(
    n=5, id='mendel', titulo='Las leyes de Mendel', bloque='Genética y evolución', saberes=['E1'],
    objetivo='Usar el vocabulario básico de genética, enunciar las leyes de Mendel y resolver problemas de herencia de uno y dos caracteres con cuadros de Punnett.',
    flash=[
        'Mendel (1865) cruzó guisantes y descubrió cómo se heredan los caracteres.',
        'Dominante (A) se manifiesta con una copia; recesivo (a) necesita dos (aa).',
        '1.ª ley: cruce de razas puras → todos los hijos iguales (Aa).',
        '2.ª ley: Aa × Aa → 3/4 dominante, 1/4 recesivo (1 AA : 2 Aa : 1 aa).',
        '3.ª ley: caracteres distintos se heredan de forma independiente (9:3:3:1).',
    ],
    cero=[
        'Heredamos la mitad de los genes de cada progenitor.',
        'De cada gen tenemos dos versiones, una de la madre y otra del padre.',
        'Algunas versiones «mandan» sobre otras: son dominantes.',
    ],
    fondo=[
        ('Conceptos', r'''<p>Cada carácter depende de un <b>gen</b>, que puede tener variantes llamadas <b>alelos</b>. Como tenemos los cromosomas por pares, de cada gen llevamos dos alelos. Si son iguales somos <b>homocigotos</b>; si son distintos, <b>heterocigotos</b>. El <b>genotipo</b> es la combinación de alelos; el <b>fenotipo</b>, el rasgo que se observa.</p>'''),
        ('Leyes de Mendel', r'''<p>Gregor Mendel trabajó con guisantes de semilla amarilla (A, dominante) y verde (a). <b>1.ª ley (uniformidad)</b>: AA × aa da todos Aa, amarillos. <b>2.ª ley (segregación)</b>: al cruzar Aa × Aa los alelos se separan en los gametos y reaparecen los verdes: 3 amarillos por cada verde. <b>3.ª ley (transmisión independiente)</b>: con dos caracteres, cruzando dobles heterocigotos sale 9:3:3:1.</p>'''),
        ('Resolver problemas', r'''<p>1) Asigna letras. 2) Escribe genotipos de los padres. 3) Saca los gametos. 4) Haz el cuadro de Punnett. 5) Calcula proporciones. Para saber si un individuo dominante es AA o Aa se hace el <b>cruzamiento prueba</b> con un aa: si sale algún recesivo, era Aa.</p>
<div class="box trap"><b>Cuidado</b> Dominante no significa «más frecuente»: un alelo dominante puede ser raro en la población.</div>'''),
    ],
    reel='bg4-t5-mendel', sim=('punnett', 'Cuadro de Punnett', 'Elige el tipo de herencia y el genotipo del padre y de la madre: el simulador dibuja el cuadro de Punnett y calcula la probabilidad de cada genotipo y fenotipo en los hijos.'),
    ejemplos=[
        dict(t='Monohibridismo', enun='En los tomates, el fruto rojo (R) domina sobre el amarillo (r). Cruzamos Rr × rr. ¿Qué proporción de frutos amarillos?',
             sol='<p>Gametos: R, r × r. Hijos: Rr (rojo) y rr (amarillo) a partes iguales.</p><p class="sol-ok">1/2 amarillos.</p>'),
        dict(t='Cruzamiento prueba', enun='Un perro de pelo negro (dominante) se cruza con uno marrón (bb) y tienen un cachorro marrón. ¿Qué genotipo tenía el negro?',
             sol='<p>El cachorro bb recibió una b de cada padre, así que el negro llevaba una b: era <b>Bb</b>.</p><p class="sol-ok">Heterocigoto.</p>'),
        dict(t='Dos caracteres', enun='¿Qué proporción de AaBb × AaBb muestra los dos caracteres recesivos?',
             sol='<p>1/4 (aa) × 1/4 (bb) = 1/16.</p><p class="sol-ok">1/16.</p>'),
    ],
    test=[
        dict(q='Un individuo Aa es…', o=[
            ('heterocigoto', True, 'Dos alelos distintos.'),
            ('homocigoto dominante', False, 'Sería AA.'),
            ('homocigoto recesivo', False, 'Sería aa.'),
            ('haploide', False, 'No.')]),
        dict(q='Aa × Aa produce recesivos en proporción…', o=[
            ('1/4', True, 'Solo aa.'),
            ('1/2', False, 'No.'),
            ('3/4', False, 'Son los dominantes.'),
            ('0', False, 'No.')]),
        dict(q='Mendel trabajó con…', o=[
            ('guisantes', True, 'Pisum sativum.'),
            ('moscas', False, 'Eso fue Morgan, después.'),
            ('ratones', False, 'No.'),
            ('bacterias', False, 'No.')]),
        dict(q='El fenotipo es…', o=[
            ('el carácter que se observa', True, 'Por ejemplo, color.'),
            ('la pareja de alelos', False, 'Eso es el genotipo.'),
            ('un gameto', False, 'No.'),
            ('un cromosoma', False, 'No.')]),
    ],
    trucos=['Mayúscula = dominante; minúscula = recesivo.', 'Primero gametos, luego cuadro.', 'Probabilidades independientes se multiplican.'],
    errores=['Poner dos alelos en un gameto.', 'Confundir genotipo y fenotipo.', 'Creer que dominante = frecuente.'],
    videos=[('886Sbafjy-Q', 'Las leyes de la herencia: genética mendeliana', 'El Profe De Biología')],
    mas=r'''<p>Mira en tu familia un carácter sencillo (por ejemplo, el lóbulo de la oreja suelto o pegado) y dibuja un árbol genealógico. Ojo: muchos rasgos humanos dependen de varios genes.</p>''',
)
