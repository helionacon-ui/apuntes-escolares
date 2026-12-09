from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    X0, Y0, W, H = 50, 170, 340, 140
    b += line(X0, Y0, X0 + W, Y0, FG, 1.5, arrow=True) + line(X0, Y0, X0, Y0 - H - 10, FG, 1.5, arrow=True)
    vmax, km = 1.0, 0.18
    pts = []
    for i in range(0, 101):
        s = i / 100
        v = vmax * s / (km + s)
        pts.append(f'{X0 + s * W:.1f},{Y0 - v * H * .82:.1f}')
    b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{AC}" stroke-width="3"/>'
    yv = Y0 - vmax * H * .82
    b += line(X0, yv, X0 + W, yv, C4, 1.5, '6 4') + txt(X0 + W - 4, yv - 6, 'Vmáx', C4, 12, 'end', True)
    yh = Y0 - .5 * H * .82
    xk = X0 + km * W
    b += line(X0, yh, xk, yh, C6, 1.5, '4 3') + line(xk, yh, xk, Y0, C6, 1.5, '4 3') + txt(X0 - 4, yh + 4, 'Vmáx/2', C6, 10.5, 'end', True) + txt(xk, Y0 + 16, 'Km', C6, 12, 'middle', True)
    b += txt(X0 + W, Y0 + 16, '[S]', FG, 12, 'end', True) + txt(X0 + 6, Y0 - H - 4, 'v', FG, 12, 'start', True)
    b += txt(260, 120, 'saturación: todas las', MU, 11) + txt(260, 134, 'enzimas están ocupadas', MU, 11)
    f1 = svg(420, 200, b, 'Curva de Michaelis-Menten: la velocidad aumenta con el sustrato hasta la velocidad máxima; Km es la concentración que da la mitad de Vmáx')
    rows = [('Primaria', 'secuencia de aminoácidos (enlaces peptídicos)', C4),
            ('Secundaria', 'hélice α u hoja β (puentes de H en el esqueleto)', AC),
            ('Terciaria', 'plegamiento 3D (puentes disulfuro, iónicos, hidrofóbicos)', C6),
            ('Cuaternaria', 'unión de varias cadenas (hemoglobina: 4)', C3),
            ('Desnaturalización', 'pierde la forma y la función; la primaria se conserva', C5)]
    f2 = tabla(rows, x2=140, size=11.5, label='Niveles estructurales de las proteínas y desnaturalización')
    return [('La cinética enzimática', f1, 'Una Km baja indica mucha afinidad de la enzima por el sustrato.'),
            ('Cuatro niveles', f2, 'La función depende de la forma, y la forma depende de la secuencia.')]


T = dict(
    n=3, id='proteinas', titulo='Proteínas, enzimas y vitaminas', bloque='Biomoléculas', saberes=['A3'],
    objetivo='Describir los aminoácidos y el enlace peptídico, los niveles estructurales de las proteínas y sus funciones, y explicar cómo actúan y se regulan las enzimas.',
    flash=[
        '20 aminoácidos proteicos: grupo amino, grupo carboxilo, H y radical R sobre un carbono α.',
        'Enlace peptídico: entre el –COOH de un aminoácido y el –NH₂ del siguiente; se libera agua. Es rígido y plano.',
        'Estructuras: primaria, secundaria (α, β), terciaria, cuaternaria. Desnaturalización: calor, pH, sales.',
        'Enzimas: catalizadores proteicos, específicos; bajan la energía de activación. Km mide la afinidad.',
        'Inhibición competitiva (compite por el centro activo; Km aumenta) y no competitiva (Vmáx disminuye).',
    ],
    cero=[
        'Las proteínas son cadenas de aminoácidos plegadas como una figura de papiroflexia. Si cambia el plegado, dejan de funcionar.',
        'Casi todo lo que hace una célula lo hace una proteína: transportar oxígeno, contraer músculos, defenderse y, sobre todo, acelerar reacciones (enzimas).',
        'Al freír un huevo la clara se vuelve blanca: el calor ha desnaturalizado sus proteínas.',
    ],
    fondo=[
        ('Aminoácidos y enlace peptídico', r'''<p>Un <b>aminoácido</b> tiene un carbono α unido a un grupo amino (–NH₂), un grupo carboxilo (–COOH), un hidrógeno y una cadena lateral <b>R</b> que lo identifica. Son <b>anfóteros</b>: en disolución forman un ion dipolar y pueden actuar como ácido o como base. Los que no podemos fabricar son <b>esenciales</b> y deben estar en la dieta. El <b>enlace peptídico</b> se forma entre el carboxilo de un aminoácido y el amino del siguiente, con pérdida de agua. Tiene carácter parcial de doble enlace: es rígido y los átomos que lo forman están en el mismo plano.</p>'''),
        ('Estructura y funciones', r'''<p>La <b>estructura primaria</b> es la secuencia; determina todas las demás. La <b>secundaria</b> es el plegamiento local del esqueleto: la <b>hélice α</b> y la <b>lámina β</b>, estabilizadas por puentes de hidrógeno. La <b>terciaria</b> es la forma tridimensional global (globular o fibrosa), mantenida por interacciones entre radicales: puentes disulfuro, puentes de hidrógeno, enlaces iónicos e interacciones hidrofóbicas. La <b>cuaternaria</b> aparece si hay varias cadenas (hemoglobina, anticuerpos). La <b>desnaturalización</b> rompe los enlaces débiles: la proteína pierde la forma y la función, pero conserva la secuencia; a veces es reversible (renaturalización).</p>
<p>Funciones: estructural (colágeno, queratina), enzimática, transporte (hemoglobina, proteínas de membrana), hormonal (insulina), defensa (anticuerpos), contráctil (actina, miosina), reserva (ovoalbúmina, caseína) y homeostática.</p>'''),
        ('Enzimas', r'''<p>Las <b>enzimas</b> son biocatalizadores, casi siempre proteínas: aceleran las reacciones al <b>disminuir la energía de activación</b>, no se consumen y son <b>específicas</b> (el sustrato encaja en el <b>centro activo</b>; modelo de ajuste inducido). Muchas necesitan un <b>cofactor</b>: un ion metálico o una molécula orgánica llamada <b>coenzima</b> (NAD⁺, FAD, coenzima A), y muchas coenzimas derivan de <b>vitaminas</b> del grupo B. La velocidad depende de la concentración de sustrato (curva de Michaelis-Menten), de la temperatura y del pH (cada enzima tiene un óptimo; lejos de él se desnaturaliza) y de los <b>inhibidores</b>: reversibles <b>competitivos</b> (se parecen al sustrato; se vencen con más sustrato; aumenta Km) o <b>no competitivos</b> (se unen a otro sitio; baja Vmáx), e irreversibles (venenos). La <b>regulación alostérica</b> y la retroinhibición controlan las rutas metabólicas.</p>
<p>Un ejemplo murciano: para hacer <b>queso de Murcia al vino</b> se añade cuajo, cuya enzima principal, la quimosina, corta la caseína de la leche y hace que coagule.</p>'''),
    ],
    reel='b-t3-proteinas', sim=('enzima', 'Laboratorio de enzimas', 'Cambia la concentración de sustrato, la temperatura, el pH y el tipo de inhibidor, y observa cómo cambia la velocidad de la reacción.'),
    ejemplos=[
        dict(t='Gráfica', enun=r'''<p>Una enzima tiene Vmáx = 100 µmol/min y Km = 2 mM. ¿Qué velocidad tendrá con [S] = 2 mM? ¿Y con [S] = 18 mM?</p>''',
             sol=r'''<p>Con la ecuación v = Vmáx·[S]/(Km + [S]): con 2 mM, v = 100·2/4 = <b>50 µmol/min</b> (es justo la definición de Km: la mitad de Vmáx). Con 18 mM, v = 100·18/20 = <b>90 µmol/min</b>: la enzima se acerca a la saturación.</p>'''),
        dict(t='Experimento', enun=r'''<p>Se mide la actividad de una enzima a 20, 37 y 70 °C: resulta media, máxima y nula. Explícalo.</p>''',
             sol=r'''<p>Al subir la temperatura aumenta la energía de las moléculas y los choques entre enzima y sustrato, por eso la actividad sube de 20 a 37 °C (temperatura óptima). A 70 °C la enzima se ha <b>desnaturalizado</b>: se rompen los enlaces que mantienen su estructura terciaria, el centro activo pierde su forma y no puede unir el sustrato.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Diferencia la inhibición competitiva de la no competitiva.</p>''',
             sol=r'''<p>En la <b>competitiva</b> el inhibidor se parece al sustrato y ocupa el centro activo; si se añade mucho sustrato se alcanza la misma Vmáx, pero hace falta más sustrato para la mitad (<b>Km aumenta</b>). En la <b>no competitiva</b> el inhibidor se une a otro lugar y cambia la forma de la enzima; aunque se añada sustrato, la <b>Vmáx disminuye</b> y Km no cambia.</p>'''),
    ],
    test=[
        dict(q='El enlace peptídico se forma entre…', o=[
            ('El grupo carboxilo de un aminoácido y el amino del siguiente', True, 'Con salida de agua.'),
            ('Dos radicales R', False, 'Eso son interacciones de la terciaria.'),
            ('Dos grupos amino', False, 'No.'),
            ('Un azúcar y un fosfato', False, 'Eso es en los nucleótidos.')]),
        dict(q='Tras desnaturalizarse, una proteína conserva…', o=[
            ('La estructura primaria', True, 'Los enlaces peptídicos no se rompen.'),
            ('La estructura terciaria', False, 'Es la que se pierde.'),
            ('Su función', False, 'La pierde.'),
            ('La hélice α', False, 'La secundaria también se pierde.')]),
        dict(q='Una enzima con Km bajo…', o=[
            ('Tiene mucha afinidad por su sustrato', True, 'Alcanza Vmáx/2 con poco sustrato.'),
            ('Tiene poca afinidad', False, 'Al revés.'),
            ('Es más lenta siempre', False, 'Km no mide la velocidad máxima.'),
            ('Está desnaturalizada', False, 'No.')]),
        dict(q='Muchas coenzimas derivan de…', o=[
            ('Vitaminas del grupo B', True, 'Por ejemplo, el NAD⁺ deriva de la niacina.'),
            ('Ácidos grasos', False, 'No.'),
            ('Aminoácidos esenciales', False, 'No.'),
            ('Sales minerales', False, 'Los iones son cofactores, pero no coenzimas.')]),
    ],
    trucos=['La forma lo es todo: secuencia → plegamiento → función.', 'Km = [S] que da Vmáx/2.', 'Competitivo cambia Km; no competitivo cambia Vmáx.'],
    errores=['Decir que la desnaturalización rompe los enlaces peptídicos.', 'Confundir coenzima con cofactor metálico.', 'Pensar que las enzimas se gastan en la reacción.'],
    videos=[('wkyF67IfFlw', 'Cinética enzimática (ecuación de Michaelis, Km)', 'DR. CARLOS FUENTES')],
    mas=r'''<p>La <a href="https://www.rcsb.org/" rel="noopener" target="_blank">base de datos de proteínas RCSB PDB</a> (en inglés) permite girar en 3D miles de proteínas reales, como la hemoglobina o la insulina.</p>''',
)
