from svgs import *
from ._fig import tabla


def vistas():
    s, ox, oy = 2, 40, 130
    P = lambda pts, X0, Y0: ' '.join(f'{X0 + s * a:.0f},{Y0 - s * b:.0f}' for a, b in pts)
    b = arrow_defs()
    alz = [(0, 0), (60, 0), (60, 15), (15, 15), (15, 45), (0, 45)]
    b += f'<polygon points="{P(alz, ox, oy)}" fill="none" stroke="{FG}" stroke-width="2.2"/>'
    b += txt(ox + 60, oy - 100, 'ALZADO', AC, 11, 'middle', True)
    py = oy + 24
    b += f'<rect x="{ox}" y="{py}" width="{60 * s}" height="{40 * s}" fill="none" stroke="{FG}" stroke-width="2.2"/>' + line(ox + 15 * s, py, ox + 15 * s, py + 40 * s, FG, 2.2)
    b += txt(ox + 60, py + 80 + 16, 'PLANTA', AC, 11, 'middle', True)
    px = ox + 60 * s + 30
    b += f'<rect x="{px}" y="{oy - 45 * s}" width="{40 * s}" height="{45 * s}" fill="none" stroke="{FG}" stroke-width="2.2"/>' + line(px, oy - 15 * s, px + 40 * s, oy - 15 * s, FG, 1.2, '5 3')
    b += txt(px + 40, oy - 100, 'PERFIL IZQ.', AC, 11, 'middle', True)
    b += line(ox, oy + 12, ox + 120, oy + 12, MU, .8) + txt(ox + 60, oy + 10, '60', MU, 10)
    b += line(ox - 10, oy, ox - 10, oy - 90, MU, .8) + txt(ox - 14, oy - 42, '45', MU, 10, 'end')
    b += txt(px + 40, oy + 40, 'discontinua: arista oculta', MU, 10)
    return svg(px + 40 * s + 20, py + 40 * s + 26, b, 'Vistas de una pieza en L')


def figs():
    rows = [('Continua gruesa', 'aristas y contornos visibles', FG), ('Continua fina', 'cotas, líneas auxiliares, rayados', MU),
            ('Discontinua', 'aristas ocultas', C2), ('Trazo y punto fino', 'ejes de simetría y de piezas', C4),
            ('Formatos UNE-EN ISO 216', 'A4 210 × 297 mm · A3 297 × 420 mm', AC), ('Escalas', '1:2, 1:5, 1:10 reducen · 2:1, 5:1 amplían', C3)]
    return [('Vistas de una pieza', vistas(), 'Sistema europeo: la planta va debajo del alzado y el perfil izquierdo a su derecha. Las vistas comparten medidas: el alzado y la planta, el ancho; el alzado y el perfil, la altura.'),
            ('Normalización', tabla(rows, x2=190, size=12, label='Líneas, formatos y escalas'), 'Las normas hacen que un plano se entienda igual en cualquier taller del mundo.')]


T = dict(
    n=2, id='documentacion', titulo='Expresión gráfica y documentación técnica', bloque='Proyectos de investigación y desarrollo', saberes=['A2'],
    objetivo='Comunicar un diseño con bocetos, croquis y planos: obtener las vistas normalizadas de una pieza, acotarla, elegir escala y formato, conocer el papel del diseño asistido por ordenador y redactar la documentación técnica de un proyecto.',
    flash=[
        'Boceto: a mano alzada, rápido, para pensar. Croquis: a mano alzada pero proporcionado y acotado. Plano: a escala y normalizado.',
        'Sistema europeo: planta debajo del alzado, perfil izquierdo a la derecha.',
        'Escala = medida en el dibujo / medida real. 1:10 reduce diez veces; 2:1 amplía al doble.',
        'Cotas en milímetros, sin escribir la unidad; cada medida una sola vez.',
        'Memoria técnica: descripción, planos, cálculos, presupuesto, instrucciones y evaluación.',
    ],
    cero=[
        'Para que otra persona fabrique lo que has pensado necesita un dibujo que no deje dudas.',
        'Un objeto 3D se describe con varias vistas 2D: de frente, desde arriba y de lado.',
        'Las normas (UNE, ISO) fijan cómo se dibujan las líneas, las medidas y los tamaños del papel.',
    ],
    fondo=[
        ('Del boceto al plano', r'''<p>El <b>boceto</b> es un dibujo a mano alzada para explorar ideas; no importa la precisión. El <b>croquis</b> sigue siendo a mano alzada, pero respeta las proporciones e incluye las <b>cotas</b> (medidas) necesarias para fabricar: es lo que se lleva al taller o se pasa a ordenador. El <b>plano</b> está dibujado a escala con instrumentos o con un programa de diseño asistido (<b>CAD</b>), lleva un <b>cuadro de rotulación</b> (título, autor, escala, fecha, número) y cumple las normas. En un proyecto también hay planos de conjunto, despieces con lista de piezas y esquemas eléctricos.</p>'''),
        ('Vistas y perspectivas', r'''<p>Las <b>vistas</b> son proyecciones ortogonales de la pieza vista desde cada lado. Las principales son el <b>alzado</b> (vista de frente, la que mejor describe la pieza), la <b>planta</b> (desde arriba) y el <b>perfil</b> (desde un lado). En el <b>sistema europeo</b> la planta se coloca debajo del alzado y el perfil izquierdo a la derecha del alzado; en el americano, al revés. Se dibujan las vistas mínimas que definen la pieza sin dudas. Las <b>perspectivas</b> (isométrica, caballera) muestran el objeto en un único dibujo con aspecto tridimensional: son más intuitivas, pero deforman medidas y ángulos.</p>'''),
        ('Normalización y acotación', r'''<p>La normalización (normas <b>UNE</b> en España, <b>EN</b> europeas, <b>ISO</b> internacionales) fija los tipos de línea, los formatos de papel (la serie A parte del A0 de 1 m² y cada formato es la mitad del anterior: A4 = 210 × 297 mm), las escalas, la rotulación y la acotación. Reglas de <b>acotación</b>: medidas en mm sin unidad, línea de cota paralela a la medida y separada de la pieza, cifras encima de la línea, cada medida una sola vez y en la vista donde mejor se ve, sin acotar sobre aristas ocultas. Los diámetros llevan el símbolo ⌀ y los radios la letra R.</p>
<div class="box trap"><b>Cuidado</b> La cota indica siempre la medida real de la pieza, aunque el dibujo esté a escala 1:5.</div>'''),
        ('Diseño asistido y documentación', r'''<p>Los programas de <b>CAD</b> permiten modelar en 3D (extrusiones, revoluciones, operaciones booleanas), obtener las vistas automáticamente, simular esfuerzos y enviar la pieza a una impresora 3D o a una máquina de control numérico. Hay opciones libres que se instalan sin cuenta, como FreeCAD. La <b>memoria técnica</b> de un proyecto recoge: descripción del problema y de la solución, planos, cálculos, lista de materiales y presupuesto, plan de fabricación, instrucciones de uso y mantenimiento, normas de seguridad y una evaluación final con propuestas de mejora.</p>'''),
    ],
    reel='tec1-t2-documentacion', sim=('escala', 'Escalas y formatos', 'Elige la medida real de un objeto y una escala: calcula cuánto mide en el dibujo y si cabe en un A4 o un A3.'),
    ejemplos=[
        dict(t='Escala de reducción', enun=r'''<p>La fachada de un pequeño quiosco de la plaza de San Francisco de Cartagena mide 4,2 m de ancho. ¿Cuánto mide en un plano a escala 1:50? ¿Cabe a lo ancho en un A4 apaisado?</p>''',
             sol=r'''<p>4,2 m = 4200 mm. En el dibujo: 4200 / 50 = <b>84 mm</b>. Un A4 apaisado tiene 297 mm de ancho: cabe de sobra. Incluso cabría a 1:20 (210 mm).</p>'''),
        dict(t='Escala de ampliación', enun=r'''<p>Un engranaje de reloj mide 6 mm de diámetro. Se dibuja a escala 5:1. ¿Qué diámetro tiene en el papel y qué cota se escribe?</p>''',
             sol=r'''<p>En el papel: 6 × 5 = <b>30 mm</b>. Pero la cota indica la medida real: se escribe <b>⌀6</b>.</p>'''),
        dict(t='Elegir escala', enun=r'''<p>Hay que dibujar una mesa de 1,6 m × 0,8 m en planta dentro de un A4 vertical dejando 20 mm de margen. ¿Sirve la escala 1:5? ¿Y 1:10?</p>''',
             sol=r'''<p>Espacio útil: 210 − 40 = 170 mm de ancho y 297 − 40 = 257 mm de alto. A 1:5: 320 × 160 mm → el largo (320) no cabe en 257. A <b>1:10</b>: 160 × 80 mm, que cabe girando la mesa (160 en vertical). Se elige <b>1:10</b>, una escala normalizada.</p>'''),
    ],
    test=[
        dict(q='En el sistema europeo, la planta se dibuja…', o=[
            ('Debajo del alzado', True, 'Y el perfil izquierdo, a la derecha.'),
            ('Encima del alzado', False, 'Eso es el sistema americano.'),
            ('A la izquierda del alzado', False, 'No.'),
            ('Donde quepa', False, 'La posición está normalizada.')]),
        dict(q='Las aristas ocultas se dibujan con línea…', o=[
            ('Discontinua', True, 'Trazos cortos.'),
            ('Continua gruesa', False, 'Esa es para las visibles.'),
            ('De trazo y punto', False, 'Esa es para los ejes.'),
            ('No se dibujan nunca', False, 'Se dibujan si aclaran la pieza.')]),
        dict(q='Una pieza de 80 mm se dibuja a escala 1:2. En el plano se escribe la cota…', o=[
            ('80', True, 'La cota es la medida real.'),
            ('40', False, 'Eso es lo que mide en el papel.'),
            ('160', False, 'No.'),
            ('40 mm (1:2)', False, 'No se escribe la escala en cada cota.')]),
        dict(q='¿Qué diferencia un croquis de un boceto?', o=[
            ('El croquis es proporcionado y lleva cotas', True, 'Sirve para fabricar.'),
            ('El croquis se hace con ordenador', False, 'Es a mano alzada.'),
            ('El boceto está a escala', False, 'Al revés: ninguno de los dos.'),
            ('No hay diferencia', False, 'Sí la hay.')]),
    ],
    trucos=['Elige como alzado la vista con más detalles y menos líneas ocultas.', 'Las vistas se alinean: traza líneas finas de referencia entre ellas.', 'Para elegir escala, divide la medida real entre el hueco disponible y redondea a una escala normalizada.'],
    errores=['Escribir la medida del papel en vez de la real.', 'Repetir la misma cota en dos vistas.', 'Colocar el perfil izquierdo a la izquierda del alzado (en el sistema europeo va a la derecha).'],
    videos=[('CIND0TViFZw', 'Vistas de un plano: alzado, planta y perfil en los sistemas europeo y americano', 'elmaestrodetecno')],
    mas=r'''<p>Practica el modelado en 3D con <a href="https://www.freecad.org/" rel="noopener" target="_blank">FreeCAD</a>, un programa libre que se instala sin crear cuenta. Prueba a modelar la pieza en L de la figura y a sacar sus vistas automáticamente.</p>''',
)
