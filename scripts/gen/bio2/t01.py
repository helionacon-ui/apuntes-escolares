from svgs import *
from ._fig import tabla


def _agua(cx, cy, giro=0, c=AC):
    import math
    b = ''
    for s in (-1, 1):
        a = math.radians(90 + giro + s * 52.25)
        hx, hy = cx + 34 * math.cos(a), cy + 34 * math.sin(a)
        b += line(cx, cy, hx, hy, FG, 3) + f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="10" fill="{C6}" opacity=".85"/>' + txt(hx, hy + 4, 'H', '#fff', 11, 'middle', True)
    b += f'<circle cx="{cx}" cy="{cy}" r="17" fill="{c}" opacity=".9"/>' + txt(cx, cy + 5, 'O', '#fff', 14, 'middle', True)
    return b


def figs():
    b = _agua(110, 70) + txt(110, 40, 'δ−', C4, 15, 'middle', True) + txt(60, 128, 'δ+', C6, 14, 'middle', True) + txt(160, 128, 'δ+', C6, 14, 'middle', True)
    b += txt(110, 160, '104,5°', MU, 12) + txt(110, 182, 'molécula polar (dipolo)', FG, 12, 'middle', True)
    b += _agua(320, 60, 180, AC) + _agua(320, 160, 0, AC)
    b += line(320, 95, 320, 142, C5, 2, '4 3') + txt(312, 122, 'puente de H', C5, 11.5, 'end', True)
    b += txt(320, 208, 'cohesión entre moléculas', FG, 12, 'middle', True)
    f1 = svg(440, 220, b, 'Molécula de agua con sus cargas parciales y un puente de hidrógeno entre dos moléculas')
    rows = [('Disolvente universal', 'transporte y medio de reacción', AC),
            ('Alto calor específico', 'amortigua la temperatura', C4),
            ('Alto calor de vaporización', 'el sudor enfría', C5),
            ('Cohesión y adhesión', 'capilaridad en el xilema', C6),
            ('Menor densidad del hielo', 'el hielo flota y aísla', C3),
            ('Ionización (pH)', 'H₂O ⇌ H⁺ + OH⁻: pH', MU)]
    f2 = tabla(rows, x2=190, size=11.5, label='Propiedades del agua y funciones biológicas que explican')
    return [('Una molécula polar', f1, 'El oxígeno atrae más los electrones: queda con carga parcial negativa y los hidrógenos con carga parcial positiva. De ahí los puentes de hidrógeno.'),
            ('Propiedad → función', f2, 'Cada propiedad del agua se explica por los puentes de hidrógeno, y cada una tiene una función biológica.')]


T = dict(
    n=1, id='agua', titulo='Bioelementos, agua y sales minerales', bloque='Biomoléculas', saberes=['A1'],
    objetivo='Clasificar los bioelementos, relacionar la estructura del agua con sus propiedades y funciones, y explicar el papel de las sales minerales en la ósmosis y en la regulación del pH.',
    flash=[
        'Bioelementos primarios: C, H, O, N, P, S (≈ 96 % de la materia viva). Secundarios: Na, K, Ca, Mg, Cl. Oligoelementos: Fe, I, F, Zn, Cu…',
        'El agua es polar y forma puentes de hidrógeno: por eso es buen disolvente, tiene alto calor específico y cohesión.',
        'Sales minerales: precipitadas (esqueletos), disueltas (iones) y asociadas a moléculas orgánicas.',
        'Ósmosis: el agua pasa a través de una membrana semipermeable desde el medio hipotónico al hipertónico.',
        'Tampones (bicarbonato en la sangre, fosfato dentro de la célula) mantienen el pH casi constante.',
    ],
    cero=[
        'Los seres vivos están hechos sobre todo de unos pocos elementos químicos. Carbono, hidrógeno, oxígeno y nitrógeno forman casi toda nuestra masa.',
        'El agua es la molécula más abundante de una célula: entre el 60 % y el 70 % de nuestro cuerpo. Sus propiedades raras, como que el hielo flote, permiten la vida.',
        'Las sales, disueltas en forma de iones, mueven el agua entre células (ósmosis) y evitan que el pH cambie de golpe.',
    ],
    fondo=[
        ('Bioelementos', r'''<p>Se llaman <b>bioelementos</b> los elementos químicos que forman la materia viva. Los <b>primarios</b> (C, H, O, N, P y S) forman las biomoléculas orgánicas. El carbono es la base porque forma cuatro enlaces covalentes estables, cadenas largas, anillos y enlaces dobles y triples. Los <b>secundarios</b> aparecen en menor cantidad y casi siempre como iones: Na⁺, K⁺ (impulso nervioso), Ca²⁺ (huesos, contracción muscular, coagulación), Mg²⁺ (clorofila, cofactor de enzimas), Cl⁻. Los <b>oligoelementos</b> son imprescindibles en cantidades mínimas: Fe (hemoglobina), I (hormonas tiroideas), F (dientes), Zn, Cu, Co (vitamina B₁₂), Mn.</p>'''),
        ('El agua', r'''<p>El oxígeno es más electronegativo que el hidrógeno, y la molécula tiene forma angular (unos 104,5°): por eso es un <b>dipolo</b>. Cada molécula puede formar hasta cuatro <b>puentes de hidrógeno</b> con sus vecinas. De ahí salen sus propiedades: <b>disolvente</b> de sustancias polares e iónicas (función de transporte y medio de reacción), <b>elevado calor específico</b> (amortiguador térmico), <b>elevado calor de vaporización</b> (refrigeración por sudor), <b>cohesión y adhesión</b> (capilaridad, tensión superficial, esqueleto hidrostático), <b>densidad máxima a 4 °C</b> (el hielo flota y aísla) e <b>ionización</b>: una mínima parte se disocia en H⁺ y OH⁻, base del concepto de pH.</p>
<div class="box trap"><b>Cuidado</b> El puente de hidrógeno es un enlace débil <b>entre</b> moléculas. Dentro de la molécula los enlaces O–H son covalentes.</div>'''),
        ('Sales minerales, ósmosis y pH', r'''<p>Las sales aparecen <b>precipitadas</b> (fosfato y carbonato cálcico en huesos, conchas y dientes), <b>disueltas</b> como iones (equilibrio osmótico, impulso nervioso, tampones) o <b>asociadas</b> a moléculas orgánicas (fosfolípidos, hemoglobina con Fe). En la <b>ósmosis</b> el agua atraviesa una membrana semipermeable desde la disolución menos concentrada (<b>hipotónica</b>) a la más concentrada (<b>hipertónica</b>). En un medio hipertónico una célula animal pierde agua y se arruga (crenación) y una vegetal sufre <b>plasmólisis</b>; en uno hipotónico la animal puede estallar (hemólisis en los glóbulos rojos) y la vegetal queda <b>turgente</b>, porque la pared resiste. Los <b>sistemas tampón</b> son pares ácido débil/base conjugada que captan o liberan H⁺: el bicarbonato (H₂CO₃/HCO₃⁻) en la sangre y el fosfato (H₂PO₄⁻/HPO₄²⁻) en el interior celular.</p>
<p>En la Región de Murcia lo ves en las <b>salinas de San Pedro del Pinatar</b>: solo sobreviven organismos adaptados a medios muy hipertónicos, como el crustáceo <i>Artemia</i> o la microalga <i>Dunaliella salina</i>, que da a algunas balsas su color rojizo.</p>'''),
    ],
    reel='b-t1-agua', sim=('osmosis', 'Laboratorio de ósmosis', 'Cambia la concentración de sal del medio y observa qué le pasa a un glóbulo rojo y a una célula vegetal: hacia dónde va el agua y por qué.'),
    ejemplos=[
        dict(t='Relaciona', enun=r'''<p>Explica por qué los animales que viven en el agua soportan mejor los cambios de temperatura del aire que los terrestres.</p>''',
             sol=r'''<p>Por el <b>elevado calor específico</b> del agua: para subir su temperatura hay que romper muchos puentes de hidrógeno, así que absorbe mucho calor con poca variación de temperatura. Las masas de agua (mares, lagos y también el agua del cuerpo) cambian de temperatura despacio y actúan como <b>amortiguador térmico</b>.</p>'''),
        dict(t='Experimento', enun=r'''<p>Se colocan glóbulos rojos en tres tubos: A con agua destilada, B con suero fisiológico (NaCl 0,9 %) y C con NaCl al 5 %. ¿Qué ocurre en cada uno?</p>''',
             sol=r'''<p><b>A</b>: medio hipotónico; entra agua por ósmosis, la célula se hincha y estalla (<b>hemólisis</b>). <b>B</b>: medio isotónico; entra y sale la misma cantidad de agua y la célula no cambia. <b>C</b>: medio hipertónico; sale agua, la célula se arruga (<b>crenación</b>). Por eso los sueros que se inyectan en vena deben ser isotónicos.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>¿Qué es un sistema tampón? Pon un ejemplo humano.</p>''',
             sol=r'''<p>Es una mezcla de un ácido débil y su base conjugada que evita cambios bruscos de pH: si sobran H⁺, la base los capta; si faltan, el ácido los libera. En la sangre actúa el tampón <b>bicarbonato</b>: H₂CO₃ ⇌ HCO₃⁻ + H⁺, que mantiene el pH cerca de 7,4. Está relacionado con la respiración, porque el H₂CO₃ procede del CO₂ disuelto.</p>'''),
    ],
    test=[
        dict(q='¿Cuál de estos es un bioelemento primario?', o=[
            ('Fósforo', True, 'C, H, O, N, P y S.'),
            ('Hierro', False, 'Es un oligoelemento.'),
            ('Sodio', False, 'Es secundario.'),
            ('Yodo', False, 'Es un oligoelemento.')]),
        dict(q='El agua sube por los vasos del xilema gracias sobre todo a…', o=[
            ('La cohesión y la adhesión', True, 'Capilaridad.'),
            ('Su alto calor específico', False, 'Eso explica la regulación térmica.'),
            ('Su ionización', False, 'Eso explica el pH.'),
            ('Que el hielo flote', False, 'No tiene relación.')]),
        dict(q='Una célula vegetal en un medio hipertónico…', o=[
            ('Pierde agua y sufre plasmólisis', True, 'La membrana se separa de la pared.'),
            ('Gana agua y estalla', False, 'La pared lo impide; además, en hipertónico pierde agua.'),
            ('Queda turgente', False, 'Eso pasa en medio hipotónico.'),
            ('No cambia', False, 'Eso pasa en medio isotónico.')]),
        dict(q='El principal tampón de la sangre es…', o=[
            ('El bicarbonato', True, 'H₂CO₃/HCO₃⁻.'),
            ('El fosfato', False, 'Actúa sobre todo dentro de la célula.'),
            ('El cloruro sódico', False, 'Es una sal neutra, no amortigua el pH.'),
            ('La glucosa', False, 'No.')]),
    ],
    trucos=['Toda propiedad del agua empieza por «puentes de hidrógeno porque es polar».', 'Ósmosis: el agua va hacia donde hay más soluto.', 'Pregunta típica: propiedad + función + ejemplo.'],
    errores=['Decir que en la ósmosis se mueve el soluto: se mueve el agua.', 'Confundir hipotónico e hipertónico al describir el medio y la célula.', 'Llamar «enlace» covalente al puente de hidrógeno.'],
    videos=[('ybNJ6ts7fts', 'Puentes de hidrógeno en el agua', 'KhanAcademyEspañol'), ('crIULw8PLgc', 'Por qué el agua es polar y forma puentes de hidrógeno', 'IB hacks & lessons')],
    mas=r'''<p>El <a href="https://murcianatural.carm.es/" rel="noopener" target="_blank">portal Murcia Natural</a> tiene información sobre el Parque Regional de las Salinas y Arenales de San Pedro del Pinatar, uno de los mejores sitios para ver seres vivos adaptados a la sal.</p>''',
)
