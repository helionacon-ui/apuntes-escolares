from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Masa (g)', ['÷ masa molar'], C4), ('Moles (mol)', ['× 6,022·10²³'], AC), ('Partículas', ['moléculas', 'o átomos'], C2)], label='Del gramo a las partículas', bw=120)
    rows = [('Masa molar H₂O', '2·1 + 16 = 18 g/mol', C2), ('1 mol', '6,022 · 10²³ partículas', AC), ('g/L', 'gramos de soluto por litro de disolución', C5),
            ('% en masa', '(masa soluto / masa disolución) · 100', C6), ('Molaridad', 'moles de soluto / litros de disolución', C4)]
    f2 = tabla(rows, x2=130, size=12.5, label='Mol y concentración')
    return [('Cambio de unidades', f1, 'La masa molar es el puente entre gramos y moles.'),
            ('Fórmulas', f2, 'Siempre por litro de disolución, no de disolvente.')]


T = dict(
    n=3, id='mol', titulo='El mol y las disoluciones', bloque='La materia', saberes=['B3'],
    objetivo='Usar el mol y la masa molar para relacionar masa, cantidad de sustancia y número de partículas, y calcular y preparar disoluciones expresando su concentración en g/L, % en masa y molaridad.',
    flash=[
        'Mol: cantidad que contiene 6,022 · 10²³ partículas (número de Avogadro).',
        'Masa molar (g/mol) = suma de masas atómicas.',
        'n = m / M.',
        'Concentración: g/L, % en masa y molaridad (mol/L).',
        'Disolución = soluto + disolvente; diluir es añadir disolvente.',
    ],
    cero=[
        'Los átomos son tan pequeños que se cuentan por paquetes enormes: los moles.',
        'Un mol de cualquier sustancia tiene el mismo número de partículas.',
        'La concentración dice cuánto soluto hay en una disolución.',
    ],
    fondo=[
        ('El mol', r'''<p>Igual que una docena son 12 cosas, un <b>mol</b> son 6,022 · 10²³ partículas. La <b>masa molar</b> es la masa de un mol en gramos y coincide numéricamente con la masa atómica o molecular: agua (H₂O) = 2 · 1 + 16 = 18 g/mol. Para pasar de gramos a moles: n = m / M.</p>'''),
        ('Disoluciones', r'''<p>Una disolución es una mezcla homogénea de un <b>soluto</b> en un <b>disolvente</b>. La concentración puede expresarse en <b>g/L</b> (gramos de soluto por litro de disolución), <b>% en masa</b> y <b>molaridad</b> (mol de soluto por litro de disolución). El agua del Mediterráneo tiene unos 38 g de sales por litro; la del Mar Menor, algo más.</p>'''),
        ('Preparar en el laboratorio', r'''<p>Para preparar 250 mL de disolución 0,5 M de NaCl (M = 58,5 g/mol): n = 0,5 · 0,25 = 0,125 mol → 7,3 g. Se pesan, se disuelven en parte del agua en un vaso, se pasan a un matraz aforado de 250 mL y se enrasa. Hay que usar gafas y etiquetar el recipiente.</p>
<div class="box trap"><b>Cuidado</b> La molaridad se calcula con el volumen de disolución, no con el volumen de agua añadido.</div>'''),
    ],
    reel='fq3-t3-mol', sim=('mol', 'Calculadora de moles', 'Elige una sustancia y escribe una masa: verás los moles, las moléculas, los átomos de cada elemento y la composición centesimal.'),
    ejemplos=[
        dict(t='Moles', enun='¿Cuántos moles y moléculas hay en 36 g de agua?',
             sol='<p>n = 36 / 18 = 2 mol. Moléculas = 2 · 6,022 · 10²³ = 1,2 · 10²⁴.</p><p class="sol-ok">2 mol; 1,2 · 10²⁴ moléculas.</p>'),
        dict(t='Molaridad', enun='Disolvemos 20 g de NaOH (M = 40 g/mol) hasta tener 500 mL. ¿Molaridad?',
             sol='<p>n = 20 / 40 = 0,5 mol; M = 0,5 / 0,5 L = 1 mol/L.</p><p class="sol-ok">1 M.</p>'),
        dict(t='% en masa', enun='Mezclamos 10 g de azúcar con 190 g de agua. ¿% en masa?',
             sol='<p>10 / 200 · 100 = 5 %.</p><p class="sol-ok">5 %.</p>'),
    ],
    test=[
        dict(q='Un mol de cualquier sustancia contiene…', o=[
            ('6,022 · 10²³ partículas', True, 'Número de Avogadro.'),
            ('1 gramo', False, 'Depende de la sustancia.'),
            ('22,4 partículas', False, 'No.'),
            ('1 000 partículas', False, 'No.')]),
        dict(q='La masa molar del CO₂ (C = 12, O = 16) es…', o=[
            ('44 g/mol', True, '12 + 2 · 16.'),
            ('28 g/mol', False, 'Es la del CO.'),
            ('32 g/mol', False, 'O₂.'),
            ('60 g/mol', False, 'No.')]),
        dict(q='La molaridad se expresa en…', o=[
            ('mol/L', True, 'Moles por litro de disolución.'),
            ('g/L', False, 'Es otra forma.'),
            ('%', False, 'Es otra forma.'),
            ('g/mol', False, 'Masa molar.')]),
        dict(q='Al diluir una disolución, la cantidad de soluto…', o=[
            ('no cambia', True, 'Solo aumenta el volumen.'),
            ('aumenta', False, 'No.'),
            ('disminuye', False, 'No.'),
            ('desaparece', False, 'No.')]),
    ],
    trucos=['n = m / M: «moles = masa entre masa molar».', 'Pasa siempre mL a L.', 'Al diluir: c₁·V₁ = c₂·V₂.'],
    errores=['Usar el volumen de disolvente.', 'Olvidar multiplicar por los subíndices al calcular M.', 'Confundir g/L con densidad.'],
    videos=[('ni4KlRkBoVg', 'Conceptos de mol, número de Avogadro y masa molar', 'EL PROFE DH - QUÍMICA')],
    mas=r'''<p>Mira la etiqueta de un agua mineral: ¿qué concentraciones aparecen y en qué unidades? Calcula cuántos mg de calcio bebes con 1,5 L.</p>''',
)
