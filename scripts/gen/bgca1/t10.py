from svgs import *
from ._fig import tabla


def figs():
    b = ''
    pasos = [('Estímulo', MU, ''), ('Receptor', C2, ''), ('Nervio', AC, 'sensitivo'), ('Centro', C4, 'nervioso'), ('Nervio', AC, 'motor'), ('Efector', C5, '')]
    for i, (t, c, t2) in enumerate(pasos):
        x = 8 + i * 80
        b += f'<rect x="{x}" y="20" width="72" height="36" rx="8" fill="{c}" opacity=".15" stroke="{c}"/>' + txt(x + 36, 36 if t2 else 43, t, c, 10.5, 'middle', True) + (txt(x + 36, 49, t2, c, 9.5, 'middle') if t2 else '')
        if i < 5:
            b += line(x + 72, 38, x + 80, 38, FG, 1.5)
    b += txt(245, 84, 'Arco reflejo: respuesta rápida e involuntaria', FG, 11, 'middle')
    f1 = svg(490, 100, b, 'Esquema de la función de relación')
    rows = [('Sistema nervioso', 'rápido, impulsos eléctricos', AC), ('Sistema endocrino', 'lento, hormonas por la sangre', C4), ('Reproducción asexual', 'gemación, fragmentación', C3),
            ('Reproducción sexual', 'gametos, fecundación, variabilidad', C5), ('Desarrollo', 'directo o con metamorfosis', C6)]
    f2 = tabla(rows, x2=160, size=13, label='Relación y reproducción')
    return [('Relación', f1, 'Receptores, coordinación y efectores.'),
            ('Coordinación y reproducción', f2, 'La reproducción sexual genera variabilidad genética.')]


T = dict(
    n=10, id='relacion-animal', titulo='Relación y reproducción en animales', bloque='Fisiología e histología animal', saberes=['E2'],
    objetivo='Explicar cómo los animales captan estímulos y responden mediante los sistemas nervioso y endocrino, y comparar los tipos de reproducción y desarrollo.',
    flash=[
        'Relación: receptores → coordinación (nervioso y endocrino) → efectores.',
        'Impulso nervioso: cambio de potencial eléctrico en la membrana de la neurona; sinapsis química.',
        'Hormonas: mensajeros químicos lentos y duraderos.',
        'Reproducción asexual (rápida, clones) y sexual (variabilidad).',
        'Fecundación externa o interna; desarrollo directo o indirecto (metamorfosis).',
    ],
    cero=[
        'Los animales perciben el ambiente y reaccionan.',
        'Los nervios envían mensajes rápidos; las hormonas, lentos.',
        'Reproducirse sexualmente mezcla los genes de dos progenitores.',
    ],
    fondo=[
        ('Receptores y efectores', r'''<p>Los <b>receptores</b> captan estímulos: mecanorreceptores (tacto, oído), quimiorreceptores (olfato, gusto), fotorreceptores (ojos), termorreceptores. Los <b>efectores</b> responden: músculos (movimiento) y glándulas (secreción).</p>'''),
        ('Sistema nervioso', r'''<p>La <b>neurona</b> tiene dendritas, cuerpo celular y axón. El impulso nervioso es una onda de cambio de potencial eléctrico (potencial de acción) que recorre la membrana; la vaina de mielina lo acelera. En la <b>sinapsis</b> se liberan neurotransmisores. Evolución: redes nerviosas difusas (cnidarios), cordones ganglionares (anélidos, artrópodos) y sistema nervioso central con encéfalo y médula (vertebrados). El <b>arco reflejo</b> permite respuestas rápidas sin pasar por el encéfalo.</p>'''),
        ('Sistema endocrino', r'''<p>Las glándulas endocrinas vierten <b>hormonas</b> a la sangre, que actúan sobre células diana. El hipotálamo controla la hipófisis, que regula otras glándulas (tiroides, gónadas, suprarrenales). Ejemplos: insulina (baja la glucosa), adrenalina (respuesta de alarma), ecdisona (muda de insectos). Funciona por <b>retroalimentación</b> negativa.</p>'''),
        ('Reproducción', r'''<p><b>Asexual</b>: un solo progenitor, descendientes idénticos (gemación en hidras, fragmentación en estrellas de mar, partenogénesis en abejas). <b>Sexual</b>: gametos producidos por meiosis; aporta variabilidad. Fecundación <b>externa</b> (en el agua, peces y anfibios) o <b>interna</b>. Desarrollo <b>directo</b> o <b>indirecto</b> con larva y metamorfosis (completa en mariposas; incompleta en saltamontes). Animales ovíparos, ovovivíparos y vivíparos.</p>
<div class="box trap"><b>Cuidado</b> El hermafroditismo no es reproducción asexual: el caracol produce gametos y suele necesitar otro individuo.</div>'''),
    ],
    reel='bg1-t10-relacion', sim=('reflejo', 'Mide tus reflejos', 'Pulsa en cuanto cambie el color: mide tu tiempo de reacción y estima la velocidad del impulso nervioso.'),
    ejemplos=[
        dict(t='Velocidad', enun='Un impulso recorre 1 m de nervio en 0,02 s. ¿Qué velocidad lleva?',
             sol=r'''<p>\(v = 1/0{,}02 = 50\) m/s.</p><p class="sol-ok">50 m/s (fibra mielinizada).</p>'''),
        dict(t='Nervioso o endocrino', enun='Compara la respuesta al tocar algo muy caliente y el crecimiento en la pubertad.',
             sol=r'''<p class="sol-ok">La primera es nerviosa (arco reflejo, milisegundos); la segunda, endocrina (hormonas, años).</p>'''),
        dict(t='Metamorfosis', enun='¿Qué tipo de desarrollo tiene una rana?',
             sol=r'''<p class="sol-ok">Indirecto: renacuajo acuático con branquias que se transforma en adulto con pulmones (metamorfosis).</p>'''),
    ],
    test=[
        dict(q='La sinapsis es…', o=[('la conexión entre neuronas', True, 'Con neurotransmisores.'), ('una hormona', False, 'No.'), ('un receptor', False, 'No.'), ('un músculo', False, 'No.')]),
        dict(q='La insulina…', o=[('baja la glucosa en sangre', True, 'Páncreas.'), ('la sube', False, 'Glucagón.'), ('provoca la muda', False, 'Ecdisona.'), ('es un neurotransmisor', False, 'Hormona.')]),
        dict(q='La partenogénesis es una reproducción…', o=[('asexual', True, 'Sin fecundación.'), ('sexual con fecundación externa', False, 'No.'), ('vivípara', False, 'No.'), ('hermafrodita', False, 'No.')]),
        dict(q='La mielina…', o=[('acelera el impulso nervioso', True, 'Conducción saltatoria.'), ('lo frena', False, 'No.'), ('es una hormona', False, 'No.'), ('es un receptor', False, 'No.')]),
    ],
    trucos=['Nervioso = rápido y breve; endocrino = lento y duradero.', 'Asexual = clones; sexual = variabilidad.', 'Reflejo: receptor → médula → efector.'],
    errores=['Confundir hermafroditismo con reproducción asexual.', 'Pensar que todas las respuestas pasan por el encéfalo.', 'Confundir hormona y neurotransmisor.'],
    videos=[('WUEOFM8pzq0', 'Reproducción sexual y asexual (Crash Course Biología #47)', 'Crash Course en Español')],
    mas=r'''<p>Repite varias veces el simulador de reflejos, calcula la media y compárala con la de tus compañeros: ¿influye el cansancio?</p>''',
)
