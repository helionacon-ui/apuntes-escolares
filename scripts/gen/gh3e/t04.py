from svgs import *
from ._fig import tabla


def figs():
    b = ''
    datos = [('Etiopía', 63, 9, 28), ('India', 43, 25, 32), ('España', 4, 20, 76), ('Región de Murcia', 13, 19, 68)]
    for k, (pais, p, s, t) in enumerate(datos):
        y = 20 + k * 40
        b += txt(118, y + 16, pais, FG, 12, 'end')
        x = 125
        for v, c in [(p, C6), (s, C2), (t, AC)]:
            b += f'<rect x="{x}" y="{y}" width="{v * 2.9}" height="24" fill="{c}" opacity=".6"/>'
            if v >= 8:
                b += txt(x + v * 1.45, y + 16, f'{v} %', FG, 10.5)
            x += v * 2.9
    b += txt(125, 188, 'primario', C6, 11, 'start', True) + txt(205, 188, 'secundario', C2, 11, 'start', True) + txt(300, 188, 'terciario', AC, 11, 'start', True)
    f1 = svg(440, 198, b, 'Empleo por sectores (valores aproximados)')
    rows = [('Factores de producción', 'recursos naturales, trabajo, capital y conocimiento', AC), ('Agentes', 'familias, empresas y Estado', C2), ('Primario', 'agricultura, ganadería, pesca, minería', C6),
            ('Secundario', 'industria, construcción, energía', C3), ('Terciario', 'comercio, transporte, turismo, educación, sanidad', C4), ('Cuaternario', 'investigación, información y tecnología', C5)]
    f2 = tabla(rows, x2=160, size=12.5, label='La actividad económica')
    return [('Sectores y desarrollo', f1, 'Cuanto más desarrollado es un país, menor es el peso del empleo agrario. Datos orientativos de la OIT y el INE.'),
            ('Conceptos básicos', f2, 'La economía estudia cómo producimos, distribuimos y consumimos bienes y servicios.')]


T = dict(
    n=4, id='economia', titulo='La actividad económica y los sistemas económicos', bloque='Retos del mundo actual', saberes=['A1', 'A4'],
    objetivo='Explicar los factores y agentes de la actividad económica, clasificar las actividades en sectores, comparar sistemas económicos y relacionar la estructura del empleo con el nivel de desarrollo.',
    flash=[
        'Necesidades, bienes y servicios; recursos escasos.',
        'Factores: tierra (recursos), trabajo, capital y tecnología.',
        'Agentes: familias (consumen y trabajan), empresas (producen) y Estado (regula y presta servicios).',
        'Sectores: primario, secundario, terciario (y cuaternario).',
        'Sistemas: economía de mercado, planificada y mixta.',
    ],
    cero=[
        'La economía decide qué se produce, cómo y para quién.',
        'Tu bocadillo pasa por los tres sectores: campo, fábrica y tienda.',
        'Los recursos son limitados: hay que elegir.',
    ],
    fondo=[
        ('Agentes y mercado', r'''<p>Las <b>familias</b> aportan trabajo y consumen; las <b>empresas</b> combinan factores para producir y obtener beneficio; el <b>Estado</b> cobra impuestos, regula y presta servicios públicos (educación, sanidad, pensiones). En el <b>mercado</b>, el precio depende de la oferta y la demanda: si hay poca cosecha de limón, su precio sube.</p>'''),
        ('Sistemas económicos', r'''<p>En la <b>economía de mercado</b> (capitalismo), los medios de producción son privados y deciden la oferta y la demanda. En la <b>planificada</b>, el Estado es propietario y decide qué producir (la antigua URSS, Corea del Norte). Hoy casi todos los países tienen <b>economías mixtas</b>: mercado con intervención del Estado, como la Unión Europea.</p>'''),
        ('Trabajo y desarrollo', r'''<p>La <b>población activa</b> son las personas que trabajan o buscan trabajo; la <b>tasa de paro</b>, el porcentaje de activos sin empleo. En los países menos desarrollados predomina el empleo agrario; en los desarrollados, los servicios. La Región de Murcia tiene un peso agrario mayor que la media española gracias a su agricultura de regadío y su industria agroalimentaria. El trabajo cambia con la automatización y el teletrabajo.</p>
<div class="box trap"><b>Cuidado</b> Un parado no es cualquier persona sin trabajo: tiene que estar buscándolo. Un estudiante no es parado.</div>'''),
    ],
    reel='gh3-t4-economia', sim=('sectores', '¿Qué sector es?', 'Clasifica cada actividad en el sector económico que le corresponde y lee la explicación.'),
    ejemplos=[
        dict(t='Sectores', enun='Sigue un limón desde el árbol hasta tu mesa y clasifica cada paso: recogerlo en Fortuna, envasarlo en una fábrica de Molina, transportarlo y venderlo en un supermercado.',
             sol='<p>Campo, industria y servicios.</p><p class="sol-ok">Primario · secundario · terciario · terciario.</p>'),
        dict(t='Paro', enun='Una población tiene 50 000 activos y 6000 parados. ¿Cuál es la tasa de paro?',
             sol=r'''<p>\(6000/50\,000\cdot100\).</p><p class="sol-ok">12 %.</p>'''),
        dict(t='Sistemas', enun='Un país en el que el Estado fija los precios del pan y es dueño de todas las fábricas, ¿qué sistema tiene?',
             sol='<p>Propiedad estatal y planificación.</p><p class="sol-ok">Economía planificada.</p>'),
    ],
    test=[
        dict(q='Una profesora de instituto trabaja en el sector…', o=[
            ('terciario', True, 'Servicios.'),
            ('primario', False, 'No.'),
            ('secundario', False, 'No.'),
            ('ninguno', False, 'Sí trabaja en uno.')]),
        dict(q='En una economía mixta…', o=[
            ('conviven mercado e intervención del Estado', True, 'Como en la UE.'),
            ('todo lo decide el Estado', False, 'Eso es planificada.'),
            ('no hay impuestos', False, 'No.'),
            ('no hay empresas privadas', False, 'No.')]),
        dict(q='Si la demanda de un producto sube y la oferta no cambia, el precio…', o=[
            ('sube', True, 'Más gente lo quiere.'),
            ('baja', False, 'No.'),
            ('no cambia', False, 'No.'),
            ('desaparece', False, 'No.')]),
        dict(q='En los países más desarrollados predomina el empleo en…', o=[
            ('servicios', True, 'Sector terciario.'),
            ('agricultura', False, 'Es minoritario.'),
            ('minería', False, 'No.'),
            ('pesca', False, 'No.')]),
    ],
    trucos=['Pregunta: ¿extrae, transforma o presta un servicio?', 'Paro = parados / activos.', 'Oferta y demanda deciden el precio en el mercado.'],
    errores=['Incluir a estudiantes y jubilados entre los parados.', 'Pensar que la construcción es terciario: es secundario.', 'Confundir economía de mercado y mixta.'],
    videos=[('tv2T_or2VjY', 'Los sectores económicos', 'Economia Desde Casa')],
    mas=r'''<p>Investiga en qué trabajan cinco adultos de tu entorno y clasifica sus empleos por sectores. ¿Se parece el resultado al de España o al de la Región?</p>''',
)
