from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += f'<ellipse cx="130" cy="95" rx="110" ry="72" fill="{C2}" opacity=".12" stroke="{C2}" stroke-width="2"/>' + txt(130, 18, 'Célula animal', C2, 13.5, 'middle', True)
    b += f'<circle cx="130" cy="95" r="24" fill="{C5}" opacity=".35"/>' + txt(130, 99, 'núcleo', FG, 11.5, 'middle')
    b += f'<ellipse cx="70" cy="70" rx="16" ry="8" fill="{C4}" opacity=".5"/>' + txt(70, 52, 'mitocondria', FG, 10.5, 'middle')
    b += txt(190, 140, 'citoplasma', MU, 11, 'middle')
    b += f'<rect x="300" y="25" width="220" height="140" rx="6" fill="{C6}" opacity=".12" stroke="{C6}" stroke-width="4"/>' + txt(410, 18, 'Célula vegetal', C6, 13.5, 'middle', True)
    b += f'<rect x="340" y="55" width="90" height="80" rx="10" fill="{AC}" opacity=".15"/>' + txt(385, 99, 'vacuola', FG, 11, 'middle')
    b += f'<circle cx="475" cy="60" r="18" fill="{C5}" opacity=".35"/>' + txt(475, 64, 'núcleo', FG, 10.5, 'middle')
    for x, y in [(460, 115), (490, 140), (320, 150)]:
        b += f'<ellipse cx="{x}" cy="{y}" rx="12" ry="7" fill="{C6}" opacity=".7"/>'
    b += txt(470, 160, 'cloroplastos', C6, 10.5, 'middle') + txt(410, 182, 'pared celular', C6, 11, 'middle')
    f1 = svg(540, 192, b, 'Célula animal y vegetal')
    rows = [('Nutrición', 'tomar materia y energía del medio', AC), ('Relación', 'captar estímulos y responder', C2), ('Reproducción', 'originar nuevos seres', C3),
            ('Unicelulares', 'una sola célula: bacterias, amebas', C4), ('Pluricelulares', 'muchas células: plantas, animales', C5), ('Procariota', 'sin núcleo: bacterias · eucariota: con núcleo', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Funciones vitales y tipos de célula')
    return [('Dos células eucariotas', f1, 'La vegetal tiene pared celular, cloroplastos y una gran vacuola.'),
            ('Funciones vitales', f2, 'Todo ser vivo nace, se nutre, se relaciona, puede reproducirse y muere.')]


T = dict(
    n=5, id='seres-vivos', titulo='Los seres vivos y la célula', bloque='La célula y los seres vivos', saberes=['C1', 'A1'],
    objetivo='Reconocer las características y funciones vitales de los seres vivos, su composición química básica, la célula como unidad de vida y las diferencias entre células procariotas y eucariotas, animales y vegetales, y usar el microscopio.',
    flash=[
        'Funciones vitales: nutrición, relación y reproducción.',
        'Todos los seres vivos están formados por células.',
        'Procariota: sin núcleo (bacterias). Eucariota: con núcleo.',
        'Vegetal: pared celular, cloroplastos, vacuola grande.',
        'Nutrición autótrofa (fabrica su alimento) o heterótrofa.',
    ],
    cero=[
        'Una piedra no se alimenta ni se reproduce; una seta, sí.',
        'Las células son tan pequeñas que necesitamos el microscopio.',
        'Tu cuerpo tiene billones de células.',
    ],
    fondo=[
        ('Características de los seres vivos', r'''<p>Los seres vivos están formados por <b>células</b>, tienen una composición química parecida (agua, sales, glúcidos, lípidos, proteínas y ácidos nucleicos) y realizan tres <b>funciones vitales</b>: <b>nutrición</b> (obtener materia y energía), <b>relación</b> (percibir el medio y responder) y <b>reproducción</b>. La nutrición puede ser <b>autótrofa</b> (plantas y algas fabrican su materia orgánica con la luz) o <b>heterótrofa</b> (animales y hongos la toman de otros seres).</p>'''),
        ('La célula', r'''<p>Es la unidad más pequeña con vida. Partes comunes: <b>membrana</b>, <b>citoplasma</b> y material genético (ADN). Las <b>procariotas</b> (bacterias) no tienen núcleo y son muy pequeñas. Las <b>eucariotas</b> tienen núcleo y orgánulos como las <b>mitocondrias</b> (obtienen energía). La <b>célula vegetal</b> añade <b>pared celular</b>, <b>cloroplastos</b> (fotosíntesis) y una gran <b>vacuola</b>.</p>'''),
        ('El microscopio', r'''<p>El microscopio óptico aumenta la imagen con dos lentes: <b>ocular</b> y <b>objetivo</b>. Aumento total = aumento del ocular × aumento del objetivo. Se empieza siempre por el objetivo de menos aumentos. Con él se ven fácilmente las células de la piel de la cebolla o las del interior de la mejilla (teñidas).</p>
<div class="box trap"><b>Cuidado</b> Los virus no son células y no realizan funciones vitales por sí solos: necesitan una célula para multiplicarse.</div>'''),
    ],
    reel='bg1e-t5-celula', sim=('celula', 'Explora la célula', 'Elige un orgánulo: verás qué hace, si está en la célula animal, en la vegetal o en las dos, y un ejemplo.'),
    ejemplos=[
        dict(t='¿Vivo?', enun='¿Es un ser vivo una semilla? ¿Y el fuego?',
             sol='<p>Mira las funciones vitales y si tiene células.</p><p class="sol-ok">La semilla sí (está viva, en reposo). El fuego no: crece y consume, pero no tiene células ni se reproduce.</p>'),
        dict(t='Microscopio', enun='Ocular de 10× y objetivo de 40×. ¿Cuántos aumentos?',
             sol=r'<p>\(10\cdot40\).</p><p class="sol-ok">400 aumentos.</p>'),
        dict(t='Comparar', enun='Di dos diferencias entre una célula de hoja y una de músculo.',
             sol='<p>Vegetal frente a animal.</p><p class="sol-ok">La de la hoja tiene pared celular y cloroplastos; la del músculo no.</p>'),
    ],
    test=[
        dict(q='¿Qué orgánulo hace la fotosíntesis?', o=[
            ('el cloroplasto', True, 'Solo en células vegetales y algas.'),
            ('la mitocondria', False, 'Obtiene energía.'),
            ('el núcleo', False, 'Guarda el ADN.'),
            ('la vacuola', False, 'Almacena.')]),
        dict(q='Las bacterias son células…', o=[
            ('procariotas', True, 'Sin núcleo.'),
            ('eucariotas vegetales', False, 'No.'),
            ('eucariotas animales', False, 'No.'),
            ('sin ADN', False, 'Sí tienen ADN.')]),
        dict(q='La nutrición autótrofa es propia de…', o=[
            ('plantas y algas', True, 'Fabrican materia orgánica.'),
            ('hongos', False, 'Son heterótrofos.'),
            ('animales', False, 'Heterótrofos.'),
            ('bacterias patógenas', False, 'Heterótrofas.')]),
        dict(q='¿Cuál NO es una función vital?', o=[
            ('la fotografía', True, 'No.'),
            ('la nutrición', False, 'Sí.'),
            ('la relación', False, 'Sí.'),
            ('la reproducción', False, 'Sí.')]),
    ],
    trucos=['Nutrición, relación, reproducción: las tres R… y una N.', 'Vegetal = pared + cloroplastos + vacuola.', 'Pro = antes del núcleo; eu = núcleo verdadero.'],
    errores=['Decir que las plantas no respiran.', 'Pensar que los virus son células.', 'Empezar por el objetivo de más aumentos.'],
    videos=[('nrdk7vWwPwM', 'La célula: eucariotas y orgánulos (animal y vegetal)', 'Ángel Bardasco')],
    mas=r'''<p>Si tu instituto tiene microscopio, prepara una muestra de piel de cebolla con una gota de agua y dibuja lo que ves a 100 y a 400 aumentos.</p>''',
)
