from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Materia', ['todo lo que', 'tiene masa'], MU), ('Sustancia pura', ['elemento', 'o compuesto'], AC), ('Mezcla homogénea', ['disolución:', 'agua de mar'], C2), ('Mezcla heterogénea', ['se ven las partes:', 'arena y agua'], C5)],
               label='Clasificar la materia', bw=110)
    rows = [('Filtración', 'sólido no disuelto en un líquido: café', AC), ('Decantación', 'líquidos que no se mezclan: agua y aceite', C2), ('Imantación', 'separar hierro con un imán', C3),
            ('Cristalización', 'evaporar el agua: salinas de San Pedro del Pinatar', C4), ('Destilación', 'líquidos con distinto punto de ebullición', C5), ('Cromatografía', 'separar pigmentos de una tinta', C6)]
    f2 = tabla(rows, x2=120, size=12.5, label='Métodos de separación')
    return [('Sustancias y mezclas', f1, 'Una sustancia pura tiene propiedades fijas, como su punto de ebullición; una mezcla no.'),
            ('Separar mezclas', f2, 'Cada método aprovecha una propiedad diferente de los componentes.')]


T = dict(
    n=3, id='mezclas', titulo='Sustancias puras, mezclas y disoluciones', bloque='La materia', saberes=['B3', 'A1'],
    objetivo='Distinguir sustancias puras (elementos y compuestos) de mezclas homogéneas y heterogéneas, calcular la concentración de una disolución en g/L y elegir el método adecuado para separar los componentes de una mezcla.',
    flash=[
        'Sustancia pura: composición fija (elemento o compuesto).',
        'Mezcla heterogénea: se distinguen los componentes; homogénea (disolución): no.',
        'Disolución = soluto + disolvente.',
        r'Concentración: \(c=\frac{m_{\text{soluto}}}{V_{\text{disolución}}}\) (g/L).',
        'Separación: filtración, decantación, imantación, cristalización, destilación.',
    ],
    cero=[
        'El agua del grifo, el aire o un zumo son mezclas.',
        'El azúcar disuelto «desaparece», pero sigue ahí.',
        'En las salinas se obtiene sal evaporando agua de mar.',
    ],
    fondo=[
        ('Sustancias puras y mezclas', r'''<p>Una <b>sustancia pura</b> tiene una composición fija y propiedades características (densidad, punto de fusión y de ebullición). Puede ser un <b>elemento</b> (formado por un solo tipo de átomo: oxígeno, hierro) o un <b>compuesto</b> (varios elementos combinados en proporción fija: agua, sal común). Una <b>mezcla</b> reúne varias sustancias sin combinarse: es <b>heterogénea</b> si se distinguen sus partes (granito, ensalada) y <b>homogénea</b> o <b>disolución</b> si no (aire, agua de mar, bronce).</p>'''),
        ('Disoluciones y concentración', r'''<p>En una disolución, el <b>disolvente</b> es el componente mayoritario y el <b>soluto</b>, el que se disuelve. La <b>concentración en masa</b> indica cuántos gramos de soluto hay en cada litro de disolución: si disolvemos 30 g de sal en agua hasta 0,5 L, \(c=\frac{30}{0,5}=60\) g/L. La <b>solubilidad</b> es la máxima cantidad de soluto que se disuelve a una temperatura; casi siempre aumenta al calentar. El agua del Mar Menor es más salada que la del Mediterráneo porque se evapora mucho y se renueva poco.</p>'''),
        ('Separar mezclas', r'''<p>Para mezclas heterogéneas: <b>filtración</b> (sólido y líquido), <b>decantación</b> (líquidos inmiscibles o sólidos que se depositan), <b>imantación</b>. Para disoluciones: <b>cristalización</b> por evaporación del disolvente (como en las <b>salinas de San Pedro del Pinatar</b>) y <b>destilación</b>, que separa líquidos por su distinto punto de ebullición. Las desaladoras de la Región usan otra técnica, la ósmosis inversa, que hace pasar el agua a presión por una membrana.</p>
<div class="box trap"><b>Cuidado</b> El agua es un compuesto (sustancia pura); el agua del grifo es una mezcla, porque lleva sales disueltas.</div>'''),
    ],
    reel='fq2-t3-mezclas', sim=('concentracion', 'Prepara una disolución', 'Elige la masa de soluto y el volumen: verás la concentración, el color de la disolución y si se ha saturado.'),
    ejemplos=[
        dict(t='Clasificar', enun='Clasifica: oxígeno, agua destilada, granito, aire, leche con cereales, sal común.',
             sol='<p>¿Un tipo de átomo, composición fija o varias sustancias?</p><p class="sol-ok">Elemento: oxígeno. Compuestos: agua destilada y sal común. Homogénea: aire. Heterogéneas: granito y leche con cereales.</p>'),
        dict(t='Concentración', enun='Un suero tiene 9 g de sal en 1 L. ¿Cuánta sal hay en una botella de 250 mL?',
             sol=r'<p>\(m=c\cdot V=9\cdot0,25\).</p><p class="sol-ok">2,25 g de sal.</p>'),
        dict(t='Separar', enun='¿Cómo separarías una mezcla de arena, sal y limaduras de hierro?',
             sol='<p>Una propiedad para cada componente.</p><p class="sol-ok">Imán para el hierro; añadir agua y filtrar para quitar la arena; evaporar el agua para recuperar la sal.</p>'),
    ],
    test=[
        dict(q='El agua de mar es…', o=[
            ('una mezcla homogénea', True, 'Sales disueltas en agua.'),
            ('una sustancia pura', False, 'Tiene sales disueltas.'),
            ('un elemento', False, 'No.'),
            ('una mezcla heterogénea', False, 'No se distinguen los componentes.')]),
        dict(q='20 g de azúcar en 0,4 L de disolución tienen una concentración de…', o=[
            ('50 g/L', True, '20 / 0,4.'),
            ('8 g/L', False, 'Se divide, no se multiplica.'),
            ('20 g/L', False, 'No.'),
            ('0,02 g/L', False, 'No.')]),
        dict(q='Para separar agua y aceite se usa…', o=[
            ('la decantación', True, 'Embudo de decantación.'),
            ('la filtración', False, 'Pasan los dos.'),
            ('un imán', False, 'No.'),
            ('la cristalización', False, 'No.')]),
        dict(q='Un compuesto es…', o=[
            ('una sustancia pura formada por varios elementos combinados', True, 'Como el agua.'),
            ('una mezcla de elementos', False, 'No: están combinados.'),
            ('un solo tipo de átomo', False, 'Eso es un elemento.'),
            ('una disolución', False, 'No.')]),
    ],
    trucos=['¿Lo ves por partes? Heterogénea.', 'g/L: gramos de soluto entre litros de disolución.', 'Cada método de separación usa una propiedad.'],
    errores=['Llamar «agua pura» al agua del grifo.', 'Dividir entre el volumen de disolvente en vez del de disolución.', 'Confundir disolver con fundir.'],
    videos=[('CzDuBEz8-JY', 'Cómo separar mezclas (2.º ESO)', 'AntonioProfe')],
    mas=r'''<p>Haz cromatografía en casa: dibuja un punto con rotulador negro soluble en una tira de papel de filtro de café, mete la punta en un vaso con un poco de agua y observa los colores que aparecen.</p>''',
)
