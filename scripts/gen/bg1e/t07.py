from svgs import *
from ._fig import tabla


def figs():
    rows = [('Bacterias', 'procariotas: yogur, descomponedores', MU), ('Protozoos', 'unicelulares heterótrofos: ameba', C3), ('Algas', 'autótrofas: mucho oxígeno', C6),
            ('Hongos', 'levaduras, mohos, setas', C4), ('Virus', 'no son células', C2)]
    f1 = tabla(rows, x2=110, size=13, label='Microorganismos y virus')
    b = ''
    for i in range(7):
        n = 2 ** i
        x = 30 + i * 72
        h = min(130, 8 * n ** 0.75)
        b += f'<rect x="{x}" y="{150 - h:.0f}" width="44" height="{h:.0f}" fill="{AC}" opacity=".55"/>' + txt(x + 22, 168, f'{i * 20} min', FG, 11, 'middle') + txt(x + 22, 142 - h, str(n), AC, 12, 'middle', True)
    f2 = svg(540, 180, b, 'Una bacteria que se divide cada 20 minutos')
    return [('Pequeños pero importantes', f1, 'La mayoría de los microorganismos son inofensivos o beneficiosos.'),
            ('Crecimiento', f2, 'En 2 horas, de 1 a 64. Por eso la comida se estropea rápido fuera de la nevera.')]


T = dict(
    n=7, id='microorganismos', titulo='Microorganismos, hongos y virus', bloque='Biodiversidad', saberes=['D1', 'C2'],
    objetivo='Describir las bacterias, los protozoos, las algas y los hongos, explicar qué son los virus, y valorar la importancia de los microorganismos para la salud, los alimentos, la industria y los ecosistemas.',
    flash=[
        'Bacterias: procariotas, se dividen muy rápido.',
        'Protoctistas: protozoos (heterótrofos) y algas (autótrofas).',
        'Hongos: heterótrofos; levaduras, mohos y setas.',
        'Virus: no son células; parásitos obligados.',
        'Antibióticos: contra bacterias, no contra virus.',
    ],
    cero=[
        'Hay más bacterias en tu cuerpo que células propias, o casi.',
        'El yogur, el pan y el queso existen gracias a microorganismos.',
        'Lavarse las manos evita muchas infecciones.',
    ],
    fondo=[
        ('Bacterias', r'''<p>Son <b>procariotas</b> unicelulares; pueden tener forma de bola (cocos), bastón (bacilos), coma (vibrios) o espiral. Se reproducen por <b>bipartición</b>, a veces cada 20 minutos. Muchas son útiles: descomponen restos (cierran los ciclos de materia), fabrican yogur y queso, viven en nuestro intestino. Algunas causan enfermedades (tuberculosis, salmonelosis) que se tratan con <b>antibióticos</b>.</p>'''),
        ('Protoctistas y hongos', r'''<p>Los <b>protozoos</b> (ameba, paramecio) son unicelulares heterótrofos; algunos causan enfermedades como la malaria. Las <b>algas</b> hacen la fotosíntesis y producen gran parte del oxígeno del planeta; en la costa mediterránea hay praderas de <i>Posidonia oceanica</i>, que no es un alga sino una planta con flores. Los <b>hongos</b> tienen pared de quitina y se nutren de materia orgánica: <b>levaduras</b> (pan), <b>mohos</b> (de uno de ellos se obtuvo la penicilina) y <b>setas</b>, el cuerpo reproductor de algunos hongos.</p>'''),
        ('Virus', r'''<p>Los <b>virus</b> son partículas formadas por material genético y una cubierta de proteínas. No se nutren ni se relacionan: solo se multiplican dentro de una célula, a la que dañan. Causan la gripe, el resfriado, el sarampión o la COVID-19. Se previenen con <b>vacunas</b> e higiene; los antibióticos no sirven contra ellos.</p>
<div class="box trap"><b>Cuidado</b> Nunca comas setas recogidas en el campo sin que las identifique un experto: algunas son mortales.</div>'''),
    ],
    reel='bg1e-t7-microorganismos', sim=('bacterias', 'Crecimiento de bacterias', 'Mueve el tiempo y el tiempo de división: verás cuántas bacterias hay y por qué la nevera frena su crecimiento.'),
    ejemplos=[
        dict(t='Crecimiento', enun='Una bacteria se divide cada 30 minutos. ¿Cuántas habrá a las 3 horas?',
             sol=r'<p>3 h = 6 divisiones: \(2^6\).</p><p class="sol-ok">64 bacterias.</p>'),
        dict(t='Antibiótico', enun='Tienes un resfriado (virus). ¿Sirve un antibiótico?',
             sol='<p>Antibióticos solo contra bacterias.</p><p class="sol-ok">No; además, usarlos sin necesidad favorece bacterias resistentes.</p>'),
        dict(t='Clasificar', enun='¿Qué es cada uno: levadura del pan, ameba, alga verde, bacilo?',
             sol='<p>Mira reino y nutrición.</p><p class="sol-ok">Hongo; protozoo; alga (protoctista); bacteria (monera).</p>'),
    ],
    test=[
        dict(q='Los antibióticos sirven contra…', o=[
            ('bacterias', True, 'Solo bacterias.'),
            ('virus', False, 'No funcionan.'),
            ('hongos y virus', False, 'No.'),
            ('cualquier enfermedad', False, 'No.')]),
        dict(q='La levadura del pan es…', o=[
            ('un hongo', True, 'Unicelular.'),
            ('una bacteria', False, 'No.'),
            ('un virus', False, 'No.'),
            ('una planta', False, 'No.')]),
        dict(q='Los virus…', o=[
            ('solo se multiplican dentro de células', True, 'Parásitos obligados.'),
            ('son bacterias pequeñas', False, 'No son células.'),
            ('hacen la fotosíntesis', False, 'No.'),
            ('se curan con antibióticos', False, 'No.')]),
        dict(q='¿Qué organismos producen mucho oxígeno del planeta?', o=[
            ('las algas', True, 'Fotosíntesis en el mar.'),
            ('los protozoos', False, 'Heterótrofos.'),
            ('los hongos', False, 'Heterótrofos.'),
            ('los virus', False, 'No.')]),
    ],
    trucos=['Antibiótico ≠ antiviral.', 'Bacteria: bipartición = se duplica.', 'Seta = «fruto» del hongo.'],
    errores=['Pedir antibióticos para la gripe.', 'Llamar planta a un hongo.', 'Pensar que todas las bacterias son malas.'],
    videos=[('e_5-WYp8tYg', 'Los cinco reinos: moneras, protoctistas y hongos (1.º ESO)', 'Bio[ESO]sfera')],
    mas=r'''<p>Deja una rebanada de pan húmeda en una bolsa cerrada (sin abrirla después) y observa cada día cómo crece el moho. Dibújalo y tira la bolsa cerrada al terminar.</p>''',
)
