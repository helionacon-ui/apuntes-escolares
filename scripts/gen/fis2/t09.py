from svgs import *
import math


def figs():
    P = Plot(410, 260, (-40, 30), (-12, 12), 20)
    P.seg(-40, 0, 30, 0, MU, 1.2)
    P.raw(arrow_defs() + line(P.X(0), P.Y(10), P.X(0), P.Y(-8), AC, 3, arrow=True) + line(P.X(0), P.Y(-8), P.X(0), P.Y(10), AC, 3, arrow=True))
    P.dot(10, 0, MU, 3, "F'", -4, 16).dot(-10, 0, MU, 3, 'F', -4, 16)
    P.seg(-30, 0, -30, 6, C4, 3, arrow=True).label(-30, 8, 'objeto', C4, 12, bold=True)
    P.seg(15, 0, 15, -3, C6, 3, arrow=True).label(15, -6, 'imagen', C6, 12, bold=True)
    P.seg(-30, 6, 0, 6, FG, 1.5).seg(0, 6, 15, -3, FG, 1.5).seg(-30, 6, 15, -3, FG, 1.5, '4 3')
    P.label(-5, -11, "s = −30 cm · f' = 10 cm · s' = 15 cm", FG, 12, bold=True)
    f1 = P.render('Lente convergente: un objeto a 30 cm forma una imagen real, invertida y de la mitad de tamaño a 15 cm')
    b = arrow_defs()
    for k, (t, ln, col, nota) in enumerate((('Miopía', 'divergente', C4, 'la imagen se forma delante de la retina'), ('Hipermetropía', 'convergente', AC, 'la imagen se forma detrás de la retina'), ('Presbicia', 'convergente (cerca)', C3, 'el cristalino pierde elasticidad con la edad'))):
        y = 40 + k * 65
        b += f'<rect x="10" y="{y - 22}" width="390" height="52" rx="8" fill="{col}" opacity=".12"/>' + txt(20, y, t, col, 15, anchor='start', bold=True) + txt(160, y, 'lente ' + ln, FG, 13, anchor='start', bold=True) + txt(20, y + 20, nota, MU, 12, anchor='start')
    f2 = svg(410, 215, b, 'Defectos de la visión y lentes que los corrigen')
    return [('Lente convergente', f1, 'Rayo paralelo al eje → pasa por F′; rayo por el centro → no se desvía. Donde se cortan está la imagen.'),
            ('Defectos del ojo', f2, 'El ojo es una lente convergente que enfoca sobre la retina. Las gafas corrigen dónde se forma la imagen.')]


T = dict(
    n=9, id='optica-geometrica', titulo='Óptica geométrica: espejos, lentes y el ojo', bloque='Vibraciones y ondas', saberes=['C5'],
    objetivo='Usar las ecuaciones de espejos y lentes delgadas con el criterio de signos DIN, construir imágenes con rayos, calcular potencias y explicar los defectos de la visión y su corrección.',
    flash=[
        'Criterio DIN: distancias desde la lente o el espejo; positivas a la derecha (sentido de la luz).',
        'Lente delgada: \\(\\frac1{s\'}-\\frac1s=\\frac1{f\'}\\); aumento \\(A=\\frac{y\'}{y}=\\frac{s\'}{s}\\).',
        'Espejo: \\(\\frac1{s\'}+\\frac1s=\\frac1f\\), \\(f=\\frac R2\\); aumento \\(A=-\\frac{s\'}{s}\\).',
        'Potencia: \\(P=\\frac1{f\'}\\) en dioptrías (\\(f\'\\) en metros).',
        'Miopía → divergente; hipermetropía y presbicia → convergente.',
    ],
    cero=[
        'La óptica geométrica trata la luz como rayos rectos que se reflejan en espejos o se desvían en lentes. Con tres rayos fáciles se puede dibujar dónde se forma una imagen y si sale derecha o al revés.',
        'Una lente convergente (más gruesa en el centro) junta los rayos: es la lupa o la lente de una cámara. Una divergente (más fina en el centro) los separa: es la de las gafas de un miope.',
        'El ojo funciona como una cámara: el cristalino es una lente convergente que forma una imagen invertida en la retina, y el cerebro le da la vuelta.',
    ],
    fondo=[
        ('Criterio de signos y lentes delgadas', r'''<p>La luz va de izquierda a derecha. Las distancias se miden desde la lente: a la izquierda negativas, a la derecha positivas; alturas hacia arriba positivas.</p>
<div class="eqd">\[\frac1{s'}-\frac1s=\frac1{f'}\qquad A=\frac{y'}{y}=\frac{s'}{s}\qquad P=\frac{1}{f'}\ (\mathrm D)\]</div><p>Convergente: \(f'&gt;0\). Divergente: \(f'&lt;0\), siempre da imágenes virtuales, derechas y menores.</p>'''),
        ('Espejos esféricos', r'''<div class="eqd">\[\frac1{s'}+\frac1s=\frac1f=\frac2R\qquad A=-\frac{s'}{s}\]</div><p>Cóncavo: \(f&lt;0\) (foco delante); convexo: \(f&gt;0\), da imágenes virtuales y menores (retrovisores).</p>
<div class="box key"><b>Idea clave</b> Imagen real: \(s'\) del lado donde realmente llega la luz y se puede proyectar en una pantalla. Virtual: solo se ve mirando a través del sistema.</div>'''),
        ('El ojo y sus defectos', r'''<p>El ojo enfoca cambiando la potencia del cristalino (acomodación). Punto remoto: lo más lejos que ve nítido (infinito en un ojo normal); punto próximo: unos 25 cm.</p>
<p>Un miope tiene el punto remoto cerca: necesita una lente divergente que forme la imagen de objetos lejanos en ese punto. Un hipermétrope no ve bien de cerca: lente convergente.</p>
<div class="box trap"><b>Cuidado</b> Una potencia negativa (−2 D) indica lente divergente; \(f'=-0{,}5\) m.</div>'''),
    ],
    reel='f-t9-lentes', sim=('lente', 'Banco óptico', 'Mueve el objeto y cambia la focal (positiva o negativa): verás los rayos, la imagen y si es real o virtual.'),
    ejemplos=[
        dict(t='Lente convergente', enun=r'Un objeto de 2 cm está a 30 cm de una lente convergente de 10 cm de focal. ¿Dónde está la imagen y cómo es?',
             sol=r'''<p>\(s=-30\), \(f'=10\): \(\frac1{s'}=\frac1{10}-\frac1{30}=\frac2{30}\Rightarrow s'=15\) cm. \(A=\frac{15}{-30}=-0{,}5\Rightarrow y'=-1\) cm.</p><p class="sol-ok">Real (a 15 cm detrás), invertida y de la mitad de tamaño.</p>'''),
        dict(t='Gafas de miope', enun=r'Una lente de \(-4\) D forma la imagen de un objeto situado a 50 cm. ¿Dónde y cómo es la imagen? ¿Qué defecto corrige?',
             sol=r'''<p>\(f'=-0{,}25\) m, \(s=-0{,}5\) m: \(\frac1{s'}=-4+\frac1{-0{,}5}=-6\Rightarrow s'\approx-0{,}167\) m. \(A=\frac{-0{,}167}{-0{,}5}\approx0{,}33\).</p><p class="sol-ok">Virtual, derecha, un tercio del tamaño, a 16,7 cm delante de la lente. Corrige la miopía.</p>'''),
        dict(t='Espejo cóncavo', enun=r'Un espejo cóncavo tiene radio 40 cm. Un objeto está a 60 cm. ¿Dónde se forma la imagen?',
             sol=r'''<p>\(f=-20\), \(s=-60\): \(\frac1{s'}=-\frac1{20}+\frac1{60}=-\frac2{60}\Rightarrow s'=-30\) cm. \(A=-\frac{-30}{-60}=-0{,}5\).</p><p class="sol-ok">Real, a 30 cm delante del espejo, invertida y de mitad de tamaño.</p>'''),
    ],
    test=[
        dict(q='Una lente de +5 D tiene una focal de…', o=[
            ('20 cm y es convergente', True, "\\(f'=1/5\\) m."),
            ('5 cm', False, 'La potencia es la inversa en metros.'),
            ('−20 cm', False, 'El signo + indica convergente.'),
            ('5 m', False, 'Es la inversa.')]),
        dict(q='Una lente divergente siempre da imágenes…', o=[
            ('Virtuales, derechas y menores', True, 'Para objetos reales.'),
            ('Reales e invertidas', False, 'Eso lo hace la convergente con el objeto lejos.'),
            ('Mayores', False, 'Siempre menores.'),
            ('Depende de la distancia', False, 'En la divergente no.')]),
        dict(q='Un miope tiene problemas para ver…', o=[
            ('De lejos', True, 'Su punto remoto está cerca.'),
            ('De cerca', False, 'Eso es hipermetropía o presbicia.'),
            ('Los colores', False, 'Eso es otra cosa.'),
            ('Con poca luz', False, 'No es la definición.')]),
        dict(q='Si el aumento lateral es −2, la imagen es…', o=[
            ('Invertida y el doble de grande', True, 'Signo menos: invertida.'),
            ('Derecha y el doble', False, 'El signo indica inversión.'),
            ('La mitad', False, '|A| = 2.'),
            ('Virtual seguro', False, 'En lentes, A&lt;0 indica imagen real.')]),
    ],
    trucos=['Haz siempre el trazado de rayos para comprobar el signo del resultado.', 'Pasa la potencia a focal en metros antes de usar la ecuación.', 'El objeto real está a la izquierda: \\(s\\) negativo.'],
    errores=['Mezclar la ecuación de lentes (con −) y la de espejos (con +).', 'Olvidar el signo de \\(s\\).', 'Mezclar cm y m al usar dioptrías.'],
    videos=[('GoFIW0AW5-s', 'Óptica geométrica 7 · Ecuación fundamental de las lentes delgadas', 'AntonioProfe'),
            ('4HcQHUm18vE', 'Óptica geométrica: espejos y lentes desde cero', 'profesor10demates')],
    mas=r'''<p>La cirugía refractiva con láser corrige la miopía cambiando la curvatura de la córnea, la primera «lente» del ojo, que aporta unas 40 dioptrías de las casi 60 del ojo completo.</p>''',
)
