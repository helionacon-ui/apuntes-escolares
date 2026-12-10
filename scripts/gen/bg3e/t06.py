from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Riñones', ['filtran la sangre', '(nefronas)'], AC), ('Uréteres', ['llevan la orina'], C2), ('Vejiga', ['la almacena'], C3), ('Uretra', ['la expulsa'], C4)],
               label='Aparato urinario', bw=110, h=72)
    rows = [('Pulmones', 'eliminan CO₂ y vapor de agua', AC), ('Riñones', 'orina: agua, urea y sales', C2), ('Glándulas sudoríparas', 'sudor: agua, sales y algo de urea', C3),
            ('Hígado', 'transforma sustancias tóxicas; produce urea', C4)]
    f2 = tabla(rows, x2=170, size=12.5, label='Órganos excretores')
    return [('Del riñón al exterior', f1, 'Cada riñón tiene alrededor de un millón de nefronas, sus unidades filtrantes.'),
            ('Quién excreta', f2, 'Excretar es eliminar los desechos que fabrican las células al funcionar.')]


T = dict(
    n=6, id='excrecion', titulo='La excreción', bloque='El cuerpo humano', saberes=['C2'],
    objetivo='Explicar qué es la excreción, describir el aparato urinario y la formación de la orina en la nefrona, y relacionar la hidratación y los hábitos con la salud renal.',
    flash=[
        'Excreción: eliminar los desechos del metabolismo celular (urea, CO₂).',
        'Aparato urinario: riñones, uréteres, vejiga y uretra.',
        'Nefrona: filtración, reabsorción y secreción.',
        'Los riñones filtran unos 180 L de plasma al día y producen 1,5 L de orina.',
        'Otros órganos excretores: pulmones, piel (sudor) e hígado.',
    ],
    cero=[
        'Las células producen «basura» al trabajar, como una fábrica.',
        'La sangre recoge esa basura y los riñones la limpian.',
        'Por eso el color de la orina indica si bebes suficiente agua.',
    ],
    fondo=[
        ('El aparato urinario', r'''<p>Los <b>riñones</b>, con forma de judía, están en la parte posterior del abdomen. Reciben mucha sangre por la arteria renal y la devuelven limpia por la vena renal. La orina baja por los <b>uréteres</b> hasta la <b>vejiga</b>, que puede guardar unos 400-500 mL, y sale por la <b>uretra</b>.</p>'''),
        ('Cómo se forma la orina', r'''<p>En cada <b>nefrona</b>: 1) <b>filtración</b>: en el glomérulo pasan del plasma agua, sales, glucosa y urea; 2) <b>reabsorción</b>: el túbulo recupera casi toda el agua y la glucosa; 3) <b>secreción</b>: se añaden algunas sustancias de desecho. De los 180 L filtrados al día, se reabsorbe más del 99 %.</p>'''),
        ('Equilibrio de agua y salud', r'''<p>Ganamos agua al beber y comer, y la perdemos con orina, sudor, respiración y heces. En verano en Murcia se suda mucho: hay que beber antes de tener sed. Las infecciones de orina, los cálculos renales y la insuficiencia renal son problemas frecuentes. La <b>diálisis</b> y el <b>trasplante</b> sustituyen la función del riñón; los trasplantes de riñón son los más frecuentes en España.</p>
<div class="box trap"><b>Cuidado</b> El hígado no expulsa la urea: la fabrica, y son los riñones los que la eliminan.</div>'''),
    ],
    reel='bg3-t6-excrecion', sim=('rinon', 'Balance de agua', 'Ajusta lo que bebes y la temperatura del día: verás las pérdidas de agua por cada vía y el color aproximado de la orina.'),
    ejemplos=[
        dict(t='Reabsorción', enun='Si se filtran 180 L al día y se orinan 1,5 L, ¿qué porcentaje del filtrado se reabsorbe?',
             sol=r'''<p>\(\frac{180-1,5}{180}\cdot100\).</p><p class="sol-ok">≈ 99,2 %.</p>'''),
        dict(t='Recorrido', enun='Ordena: uretra, nefrona, vejiga, uréter.',
             sol='<p>La orina se forma en la nefrona.</p><p class="sol-ok">Nefrona → uréter → vejiga → uretra.</p>'),
        dict(t='Excretor o no', enun='¿Es el aparato digestivo un aparato excretor?',
             sol='<p>Las heces son restos no digeridos, no desechos celulares.</p><p class="sol-ok">No: expulsar heces es egestión.</p>'),
    ],
    test=[
        dict(q='La unidad funcional del riñón es…', o=[
            ('la nefrona', True, 'Filtra y forma la orina.'),
            ('la neurona', False, 'Es del sistema nervioso.'),
            ('el alveolo', False, 'Es del pulmón.'),
            ('la vejiga', False, 'Almacena la orina.')]),
        dict(q='Normalmente la orina no contiene…', o=[
            ('glucosa', True, 'Se reabsorbe toda.'),
            ('agua', False, 'Es su componente principal.'),
            ('urea', False, 'Es el principal desecho.'),
            ('sales', False, 'Sí lleva.')]),
        dict(q='¿Qué órgano excreta CO₂?', o=[
            ('pulmones', True, 'Al espirar.'),
            ('riñones', False, 'Excretan urea.'),
            ('vejiga', False, 'No.'),
            ('estómago', False, 'No.')]),
        dict(q='La urea se fabrica en…', o=[
            ('el hígado', True, 'A partir de los restos de las proteínas.'),
            ('los riñones', False, 'La eliminan.'),
            ('la vejiga', False, 'No.'),
            ('la piel', False, 'No.')]),
    ],
    trucos=['Filtrar, recuperar, añadir: las tres fases de la nefrona.', 'Orina muy oscura = bebe más agua.', 'Excreción ≠ egestión.'],
    errores=['Decir que el riñón fabrica la urea.', 'Confundir uréter y uretra.', 'Pensar que la piel no excreta.'],
    videos=[('vuZKtSE8kpI', 'Nutrición: sistema linfático, aparato respiratorio y excretor (3.º ESO)', 'Manuel Greciano')],
    mas=r'''<p>Busca en la web de la Organización Nacional de Trasplantes los datos del último año: ¿cuántos trasplantes de riñón se hicieron en España? Prepara un mural sobre la donación de órganos.</p>''',
)
