from svgs import *
from ._fig import tabla
import math


def figs():
    b = arrow_defs()
    X0, Y0, W, H = 40, 170, 380, 140
    b += line(X0, Y0, X0 + W, Y0, FG, 1.5, arrow=True) + line(X0, Y0, X0, Y0 - H - 8, FG, 1.5, arrow=True)

    def curva(t0, lag, pico, dur):
        pts = []
        for i in range(0, 201):
            t = t0 + i * dur / 200
            u = t - t0 - lag
            v = 0 if u < 0 else pico * (1 - math.exp(-u / 3)) * math.exp(-max(0, u - 6) / 12)
            pts.append(f'{X0 + t * W / 60:.1f},{Y0 - v * H:.1f}')
        return ' '.join(pts)
    b += f'<polyline points="{curva(0, 6, .22, 28)}" fill="none" stroke="{AC}" stroke-width="3"/>'
    b += f'<polyline points="{curva(30, 2, .95, 30)}" fill="none" stroke="{C4}" stroke-width="3"/>'
    b += line(X0, Y0 + 2, X0, Y0 + 10, AC, 2) + txt(X0, Y0 + 22, '1.er contacto', AC, 10.5, 'start', True)
    xs = X0 + 30 * W / 60
    b += line(xs, Y0, xs, Y0 - H, MU, 1, '4 3') + txt(xs, Y0 + 22, '2.º contacto', C4, 10.5, 'middle', True)
    b += txt(110, 108, 'primaria: lenta,', AC, 11, 'middle') + txt(110, 122, 'poca IgM e IgG', AC, 11, 'middle')
    b += txt(330, 30, 'secundaria: rápida, intensa,', C4, 11, 'middle') + txt(330, 44, 'duradera (memoria)', C4, 11, 'middle')
    b += txt(X0 + 6, 20, 'anticuerpos', FG, 11, 'start', True) + txt(X0 + W, Y0 + 22, 'tiempo', FG, 11, 'end', True)
    f1 = svg(440, 200, b, 'Respuesta inmunitaria primaria lenta y débil y respuesta secundaria rápida e intensa gracias a las células de memoria')
    rows = [('Natural activa', 'pasar la enfermedad: se forman células de memoria', C4),
            ('Artificial activa', 'vacuna: antígenos inofensivos; memoria duradera', AC),
            ('Natural pasiva', 'anticuerpos de la madre (placenta y leche)', C6),
            ('Artificial pasiva', 'suero con anticuerpos ya hechos; efecto inmediato y corto', C3)]
    f2 = tabla(rows, x2=140, size=11.5, label='Tipos de inmunidad adquirida')
    return [('La memoria inmunitaria', f1, 'La segunda vez el sistema inmunitario responde antes y con más anticuerpos: esa es la base de las vacunas.'),
            ('Activa o pasiva', f2, 'Activa: el cuerpo fabrica sus anticuerpos y guarda memoria. Pasiva: los recibe hechos y no hay memoria.')]


T = dict(
    n=12, id='inmunologia', titulo='El sistema inmunitario', bloque='Inmunología', saberes=['F1'],
    objetivo='Diferenciar la inmunidad innata y la adaptativa, describir la respuesta humoral y celular, la estructura de los anticuerpos y la reacción antígeno-anticuerpo, y explicar las vacunas, las alteraciones del sistema inmunitario y los trasplantes.',
    flash=[
        'Defensas innatas (inespecíficas): barreras (piel, mucosas), inflamación, fagocitos, complemento, interferón, fiebre.',
        'Inmunidad adaptativa (específica y con memoria): humoral (linfocitos B → células plasmáticas → anticuerpos) y celular (linfocitos T).',
        'Anticuerpo (inmunoglobulina): 2 cadenas pesadas + 2 ligeras, forma de Y; región variable que une el antígeno. Tipos: IgG, IgM, IgA, IgE, IgD.',
        'Respuesta primaria (lenta) y secundaria (rápida, intensa) gracias a las células de memoria.',
        'Alteraciones: alergias (IgE, histamina), autoinmunidad, inmunodeficiencias (sida). Rechazo de trasplantes por el MHC/HLA.',
    ],
    cero=[
        'Tu cuerpo tiene murallas (la piel), soldados que atacan a todo lo extraño y un ejército especializado que aprende a reconocer a cada enemigo.',
        'Cuando el ejército especializado vence a un microbio, guarda «fotos» de él en las células de memoria. La segunda vez lo derrota antes de que enfermes.',
        'Las vacunas enseñan esas fotos sin que tengas que pasar la enfermedad.',
    ],
    fondo=[
        ('Defensas innatas', r'''<p>Son las primeras y no distinguen entre patógenos. <b>Barreras</b>: piel, mucosas, lágrimas y saliva (lisozima), acidez del estómago, microbiota. Si un patógeno las atraviesa se produce la <b>inflamación</b>: vasodilatación, más permeabilidad y llegada de <b>fagocitos</b> (neutrófilos y macrófagos), que lo engloban y lo digieren. También actúan las <b>células NK</b>, que destruyen células infectadas o tumorales, el <b>sistema del complemento</b> (proteínas que perforan bacterias y atraen fagocitos), los <b>interferones</b> (frenan la multiplicación de virus) y la fiebre.</p>'''),
        ('Inmunidad adaptativa', r'''<p>Es específica de cada <b>antígeno</b> (molécula que el cuerpo reconoce como extraña y que desencadena la respuesta) y tiene <b>memoria</b>. Los linfocitos se originan en la médula ósea; los <b>B</b> maduran en ella y los <b>T</b> en el timo. Las células presentadoras (macrófagos, células dendríticas) muestran fragmentos del antígeno unidos a moléculas del <b>complejo principal de histocompatibilidad (MHC)</b> a los <b>linfocitos T colaboradores (CD4)</b>, que activan al resto. En la <b>respuesta humoral</b>, el linfocito B que reconoce el antígeno se multiplica (selección clonal) y se diferencia en <b>células plasmáticas</b>, que secretan <b>anticuerpos</b>, y en células de memoria. En la <b>respuesta celular</b>, los <b>linfocitos T citotóxicos (CD8)</b> destruyen células infectadas o tumorales. Un <b>anticuerpo</b> es una glucoproteína en forma de Y con dos cadenas pesadas y dos ligeras unidas por puentes disulfuro; sus extremos variables se unen al antígeno. La reacción antígeno-anticuerpo puede ser de <b>neutralización</b>, <b>aglutinación</b>, <b>precipitación</b> u <b>opsonización</b> (facilita la fagocitosis).</p>'''),
        ('Vacunas, alteraciones y trasplantes', r'''<p>Las <b>vacunas</b> contienen microorganismos muertos o atenuados, toxinas inactivadas (toxoides), fragmentos o, en las de ARNm, las instrucciones para que nuestras células fabriquen un antígeno; provocan una respuesta primaria y dejan memoria. Si se vacuna una gran parte de la población se protege también a quien no puede vacunarse (<b>inmunidad de grupo</b>). Los <b>sueros</b> aportan anticuerpos ya hechos (antiveneno). Alteraciones: <b>hipersensibilidad o alergia</b> (la IgE se une a mastocitos que liberan histamina ante sustancias inocuas como el polen), <b>autoinmunidad</b> (diabetes tipo 1, esclerosis múltiple), <b>inmunodeficiencias</b> congénitas o adquiridas (el VIH destruye los linfocitos T CD4 y causa el sida). En los <b>trasplantes</b>, las moléculas HLA del donante se reconocen como extrañas y puede producirse rechazo; se buscan donantes compatibles y se usan inmunosupresores. El Hospital Virgen de la Arrixaca de Murcia es el centro de referencia regional en trasplantes, y España es líder mundial en donación de órganos.</p>
<div class="box trap"><b>Cuidado</b> Los antibióticos no sirven contra los virus, y las vacunas no curan: previenen. El suero sí actúa de inmediato, pero no deja memoria.</div>'''),
    ],
    reel='b-t12-inmunologia', sim=('inmune', 'Diario de un sistema inmunitario', 'Elige qué le pasa a una persona (infección, segunda infección, vacuna o suero) y el simulador dibuja cómo cambian sus anticuerpos con el tiempo y explica qué células trabajan.'),
    ejemplos=[
        dict(t='Gráfica', enun=r'''<p>Una gráfica muestra los anticuerpos de una persona tras una vacuna y tras la dosis de recuerdo, un mes después. La segunda curva sube antes y llega mucho más alto. Explícalo.</p>''',
             sol=r'''<p>La primera dosis provoca una <b>respuesta primaria</b>: los linfocitos B específicos tardan días en activarse, multiplicarse y diferenciarse; se producen pocos anticuerpos (sobre todo IgM) y se forman <b>células de memoria</b>. En la dosis de recuerdo, esas células responden enseguida: <b>respuesta secundaria</b>, más rápida, intensa y duradera, con predominio de IgG. Por eso muchas vacunas necesitan varias dosis.</p>'''),
        dict(t='Compara', enun=r'''<p>A una persona mordida por una serpiente venenosa, ¿le pondrías una vacuna o un suero? ¿Por qué?</p>''',
             sol=r'''<p>Un <b>suero</b> (antiveneno): contiene anticuerpos ya formados que neutralizan el veneno de inmediato (<b>inmunidad artificial pasiva</b>). Una vacuna tardaría días o semanas en generar anticuerpos, demasiado para una urgencia. El suero no deja memoria.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Explica qué ocurre en una reacción alérgica al polen.</p>''',
             sol=r'''<p>En el primer contacto (sensibilización) el sistema inmunitario produce anticuerpos <b>IgE</b> contra el polen, que se fijan a los <b>mastocitos</b>. En los contactos siguientes, el polen se une a esas IgE y los mastocitos liberan <b>histamina</b> y otras sustancias que causan vasodilatación, picor, estornudos y lagrimeo. Se trata con antihistamínicos.</p>'''),
    ],
    test=[
        dict(q='Las células que fabrican anticuerpos son…', o=[
            ('Las células plasmáticas', True, 'Derivan de linfocitos B.'),
            ('Los linfocitos T citotóxicos', False, 'Destruyen células infectadas.'),
            ('Los neutrófilos', False, 'Son fagocitos.'),
            ('Los glóbulos rojos', False, 'No.')]),
        dict(q='Una vacuna produce inmunidad…', o=[
            ('Artificial activa', True, 'El cuerpo fabrica sus anticuerpos y guarda memoria.'),
            ('Artificial pasiva', False, 'Eso es el suero.'),
            ('Natural pasiva', False, 'Eso es la de la madre.'),
            ('Innata', False, 'No es específica.')]),
        dict(q='El VIH destruye sobre todo…', o=[
            ('Linfocitos T colaboradores (CD4)', True, 'Por eso causa inmunodeficiencia.'),
            ('Linfocitos B', False, 'No principalmente.'),
            ('Glóbulos rojos', False, 'No.'),
            ('Mastocitos', False, 'No.')]),
        dict(q='En la alergia intervienen sobre todo…', o=[
            ('La IgE y la histamina', True, 'Liberada por los mastocitos.'),
            ('La IgG y el interferón', False, 'No.'),
            ('El complemento y la fiebre', False, 'No.'),
            ('Las células NK', False, 'No.')]),
    ],
    trucos=['Activa = fabrico yo (memoria); pasiva = me los dan (sin memoria).', 'B → humoral (anticuerpos); T → celular.', 'Primaria lenta, secundaria rápida: dibuja siempre la gráfica.'],
    errores=['Confundir antígeno con anticuerpo.', 'Decir que el suero deja memoria.', 'Afirmar que los antibióticos curan la gripe.'],
    videos=[('2Hp1f0mRdP4', 'Tipos de respuesta inmune: innata y adaptativa, humoral y celular', 'KhanAcademyEspañol')],
    mas=r'''<p>La <a href="https://www.ont.es/" rel="noopener" target="_blank">Organización Nacional de Trasplantes</a> publica cada año los datos de donación y trasplantes por comunidades, incluida la Región de Murcia.</p>''',
)
