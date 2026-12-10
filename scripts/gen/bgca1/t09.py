from svgs import *
from ._fig import tabla


def figs():
    rows = [('Epitelial', 'reviste y forma glándulas', AC), ('Conjuntivo', 'une y sostiene: hueso, cartílago, sangre', C3), ('Muscular', 'contracción: liso, estriado, cardiaco', C5),
            ('Nervioso', 'neuronas y glía: transmite impulsos', C4)]
    f1 = tabla(rows, x2=120, size=13, label='Tejidos animales')
    rows = [('Digestivo', 'digestión y absorción de nutrientes', C3), ('Respiratorio', 'intercambio de O₂ y CO₂', AC), ('Circulatorio', 'transporte: abierto o cerrado, simple o doble', C5),
            ('Excretor', 'elimina desechos: nefridios, túbulos, riñones', C2)]
    f2 = tabla(rows, x2=120, size=13, label='Aparatos de la nutrición')
    return [('Tejidos', f1, 'Los tejidos forman órganos y estos, aparatos.'),
            ('Nutrición', f2, 'Cuatro aparatos coordinados llevan nutrientes y oxígeno a cada célula.')]


T = dict(
    n=9, id='nutricion-animal', titulo='Tejidos animales y nutrición', bloque='Fisiología e histología animal', saberes=['E1'],
    objetivo='Reconocer los tejidos animales y comparar los aparatos digestivo, respiratorio, circulatorio y excretor en distintos grupos de animales.',
    flash=[
        'Cuatro tejidos: epitelial, conjuntivo, muscular, nervioso.',
        'Digestión intracelular (esponjas) y extracelular (tubo digestivo).',
        'Respiración cutánea, traqueal, branquial y pulmonar.',
        'Circulación abierta (artrópodos, moluscos) o cerrada; simple (peces) o doble (aves, mamíferos).',
        'Excreción: amoniaco (acuáticos), urea (mamíferos), ácido úrico (aves, reptiles, insectos).',
    ],
    cero=[
        'Todas las células de un animal necesitan nutrientes y oxígeno.',
        'Los aparatos de la nutrición trabajan en equipo.',
        'Cada grupo animal tiene soluciones distintas según su ambiente.',
    ],
    fondo=[
        ('Tejidos', r'''<p>El <b>epitelial</b> reviste superficies (piel, intestino) y forma glándulas. El <b>conjuntivo</b> une y sostiene; incluye el adiposo, el cartilaginoso, el óseo y la sangre. El <b>muscular</b> puede ser liso (involuntario, vísceras), estriado esquelético (voluntario) y cardiaco. El <b>nervioso</b> lo forman neuronas, que transmiten impulsos, y células de glía, que las protegen y nutren.</p>'''),
        ('Digestión y respiración', r'''<p>En esponjas la digestión es <b>intracelular</b>; en la mayoría hay un <b>tubo digestivo</b> con boca y ano: ingestión, digestión mecánica y química (enzimas), absorción (intestino con vellosidades) y egestión. La <b>respiración</b> puede ser cutánea (lombriz, anfibios en parte), traqueal (insectos: tubos que llevan el aire a los tejidos), branquial (peces, contracorriente muy eficaz) o pulmonar (aves con sacos aéreos y flujo unidireccional; mamíferos con alveolos).</p>'''),
        ('Circulación', r'''<p>En la circulación <b>abierta</b> (artrópodos, la mayoría de moluscos) la hemolinfa sale de los vasos y baña los tejidos. En la <b>cerrada</b> (anélidos, cefalópodos, vertebrados) la sangre va siempre por vasos. Los peces tienen circulación <b>simple</b> (un corazón de dos cavidades); anfibios y reptiles, doble e incompleta; aves y mamíferos, <b>doble y completa</b> (cuatro cavidades, sin mezcla de sangre).</p>'''),
        ('Excreción', r'''<p>Los desechos nitrogenados se eliminan como <b>amoniaco</b> (muy tóxico, necesita mucha agua: peces óseos), <b>urea</b> (mamíferos, anfibios adultos) o <b>ácido úrico</b> (aves, reptiles, insectos: ahorra agua). Órganos: protonefridios (planarias), metanefridios (lombriz), túbulos de Malpighi (insectos) y riñones con nefronas (vertebrados).</p>
<div class="box trap"><b>Cuidado</b> Las aves eliminan ácido úrico, no urea: por eso sus excrementos son blanquecinos.</div>'''),
    ],
    reel='bg1-t9-nutricion', sim=('nutricion', 'Compara animales', 'Elige un animal y compara su respiración, su circulación y su excreción con las de otros grupos.'),
    ejemplos=[
        dict(t='Excreción', enun='¿Por qué los animales de zonas secas excretan ácido úrico?',
             sol=r'''<p class="sol-ok">Porque es poco tóxico y poco soluble: se elimina casi sin agua.</p>'''),
        dict(t='Circulación', enun='¿Qué ventaja tiene la circulación doble y completa?',
             sol=r'''<p class="sol-ok">No se mezcla la sangre oxigenada con la desoxigenada y se mantiene alta la presión: permite un metabolismo alto (animales de sangre caliente).</p>'''),
        dict(t='Tejidos', enun='¿A qué tejido pertenece la sangre?',
             sol=r'''<p class="sol-ok">Al conjuntivo: células en una matriz líquida (plasma).</p>'''),
    ],
    test=[
        dict(q='Los insectos respiran mediante…', o=[('tráqueas', True, 'Tubos aéreos.'), ('branquias', False, 'Peces.'), ('pulmones', False, 'Vertebrados.'), ('la piel', False, 'Lombriz.')]),
        dict(q='La circulación abierta es típica de…', o=[('artrópodos', True, 'Hemolinfa.'), ('mamíferos', False, 'Cerrada.'), ('peces', False, 'Cerrada.'), ('aves', False, 'Cerrada.')]),
        dict(q='Los mamíferos excretan sobre todo…', o=[('urea', True, 'Por la orina.'), ('amoniaco', False, 'Acuáticos.'), ('ácido úrico', False, 'Aves.'), ('CO₂', False, 'Es respiratorio.')]),
        dict(q='El músculo de las vísceras es…', o=[('liso', True, 'Involuntario.'), ('estriado esquelético', False, 'Voluntario.'), ('cardiaco', False, 'Corazón.'), ('conjuntivo', False, 'No.')]),
    ],
    trucos=['Agua disponible ↔ tipo de excreción.', 'Circulación: abierta/cerrada y simple/doble.', 'Tejidos: «Epi-Con-Mus-Ner».'],
    errores=['Decir que los peces tienen circulación doble.', 'Confundir tráqueas de insectos con tráquea humana.', 'Olvidar que la sangre es un tejido.'],
    videos=[('-FHyl9pWFYQ', 'Cómo funcionan los tejidos animales', 'Academia La Profe Mónica')],
    mas=r'''<p>Observa al microscopio (o en imágenes) un corte de intestino y señala epitelio, conjuntivo y músculo liso.</p>''',
)
