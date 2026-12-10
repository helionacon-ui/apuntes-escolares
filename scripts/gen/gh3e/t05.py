from svgs import *
from ._fig import tabla


def figs():
    rows = [('Agricultura de subsistencia', 'para autoconsumo, poca técnica: África, Asia', AC), ('Agricultura de mercado', 'para vender, mucha técnica y capital', C2),
            ('Regadío intensivo', 'Campo de Cartagena, vega del Segura: hortalizas y cítricos', C6), ('Ganadería intensiva', 'en granjas: porcino en Lorca y el Guadalentín', C3),
            ('Pesca', 'de bajura y altura; acuicultura en el Mediterráneo', C4), ('Minería', 'Sierra Minera de Cartagena-La Unión (hoy cerrada)', C5)]
    f1 = tabla(rows, x2=195, size=12.5, label='Paisajes del sector primario')
    rows2 = [('Revolución industrial', 'siglo XVIII-XIX: carbón, vapor, textil', AC), ('Segunda revolución', 'electricidad, petróleo, cadena de montaje', C2), ('Tercera', 'electrónica, informática, automatización', C3),
             ('Cuarta (industria 4.0)', 'robots, internet de las cosas, inteligencia artificial', C4), ('Energías', 'fósiles (petróleo, gas, carbón) y renovables (sol, viento, agua)', C5)]
    f2 = tabla(rows2, x2=165, size=12.5, label='Industria y energía')
    return [('El sector primario', f1, 'El agua es el gran limitante de la agricultura murciana: de ahí el trasvase Tajo-Segura y las desaladoras.'),
            ('El sector secundario', f2, 'La industria se deslocaliza hacia países con mano de obra barata y se automatiza en los desarrollados.')]


T = dict(
    n=5, id='primario-secundario', titulo='Agricultura, industria y energía', bloque='Retos del mundo actual', saberes=['A4', 'A1'],
    objetivo='Describir los paisajes agrarios y las actividades del sector primario, explicar la evolución y localización de la industria, comparar fuentes de energía y valorar los impactos y la sostenibilidad, con ejemplos de la Región de Murcia.',
    flash=[
        'Sector primario: obtiene recursos de la naturaleza.',
        'Regadío intensivo murciano: «huerta de Europa»; depende del agua (trasvase, acuíferos, desaladoras).',
        'Industria: transforma materias primas; factores de localización (materias primas, energía, mano de obra, transporte, mercado).',
        'Energías no renovables (petróleo, gas, carbón, uranio) y renovables (solar, eólica, hidráulica).',
        'Impactos: contaminación de acuíferos y del Mar Menor por nitratos, emisiones de CO₂.',
    ],
    cero=[
        'Todo lo que comemos viene del campo o del mar.',
        'La industria convierte materias primas en productos: el tomate en tomate frito.',
        'Sin energía no funciona ni la fábrica ni tu móvil.',
    ],
    fondo=[
        ('Agricultura y ganadería', r'''<p>La agricultura <b>de mercado</b> de la Región produce lechugas, brócoli, limones, melones o pimientos que se exportan a toda Europa. Usa invernaderos, riego por goteo y mucha tecnología, pero depende del agua escasa: el <b>trasvase Tajo-Segura</b> (desde 1979), los acuíferos y las <b>desaladoras</b>. El exceso de fertilizantes llega al <b>Mar Menor</b> y provoca la proliferación de algas (eutrofización). La <b>ganadería porcina</b> intensiva se concentra en el Guadalentín.</p>'''),
        ('Industria', r'''<p>La industria se localiza donde le conviene por <b>materias primas</b>, <b>energía</b>, <b>transporte</b> y <b>mercado</b>. En la Región destacan la <b>agroalimentaria</b> (conservas, zumos), la del valle de <b>Escombreras</b> en Cartagena (refinería de petróleo, química, energía) y la construcción naval. La <b>deslocalización</b> lleva fábricas a países con salarios bajos; la <b>industria 4.0</b> usa robots y datos.</p>'''),
        ('Energía', r'''<p>Las fuentes <b>no renovables</b> se agotan y emiten CO₂ (salvo la nuclear, que genera residuos radiactivos). Las <b>renovables</b> crecen: la Región tiene muchas horas de sol y grandes plantas fotovoltaicas. Ahorrar energía y electrificar el transporte reduce emisiones. España produce ya más de la mitad de su electricidad con renovables.</p>
<div class="box trap"><b>Cuidado</b> La pesca y la minería también son sector primario, aunque no sean agricultura.</div>'''),
    ],
    reel='gh3-t5-primario', sim=('energia', 'Diseña el mix eléctrico', 'Reparte el 100 % de la electricidad entre las fuentes: verás el porcentaje renovable y las emisiones de CO₂.'),
    ejemplos=[
        dict(t='Localización', enun='¿Por qué se instaló una refinería en el valle de Escombreras, junto al puerto de Cartagena?',
             sol='<p>Piensa en la materia prima y el transporte.</p><p class="sol-ok">El petróleo llega por mar: un puerto de aguas profundas abarata el transporte; además había suelo industrial y mano de obra.</p>'),
        dict(t='Impacto', enun='Explica la relación entre la agricultura intensiva y la crisis del Mar Menor.',
             sol='<p>Fertilizantes → acuífero y ramblas → laguna.</p><p class="sol-ok">Los nitratos llegan a la laguna, provocan crecimiento masivo de algas, falta de oxígeno y muerte de peces (eutrofización).</p>'),
        dict(t='Energía', enun='Clasifica: placas solares de Totana, central de ciclo combinado de gas, aerogeneradores, central nuclear.',
             sol='<p>¿Se agota la fuente?</p><p class="sol-ok">Renovables: solar y eólica. No renovables: gas y nuclear.</p>'),
    ],
    test=[
        dict(q='El trasvase Tajo-Segura lleva agua…', o=[
            ('desde la cabecera del Tajo a la cuenca del Segura', True, 'Desde 1979.'),
            ('desde el Segura al Tajo', False, 'Es al revés.'),
            ('del mar a los campos', False, 'Eso son las desaladoras.'),
            ('del Ebro a Murcia', False, 'Ese trasvase no se hizo.')]),
        dict(q='Un factor de localización industrial es…', o=[
            ('la cercanía a un puerto', True, 'Abarata el transporte.'),
            ('el clima lluvioso', False, 'No suele ser decisivo.'),
            ('el número de museos', False, 'No.'),
            ('la altitud', False, 'No.')]),
        dict(q='Es una energía renovable…', o=[
            ('la solar', True, 'No se agota.'),
            ('el gas natural', False, 'Es fósil.'),
            ('el carbón', False, 'Es fósil.'),
            ('el uranio', False, 'Se agota.')]),
        dict(q='La deslocalización industrial es…', o=[
            ('trasladar fábricas a países con costes más bajos', True, 'Busca salarios bajos.'),
            ('cerrar todas las fábricas', False, 'No.'),
            ('fabricar en casa', False, 'No.'),
            ('el éxodo rural', False, 'No.')]),
    ],
    trucos=['Agua, tecnología y mercado: las claves del campo murciano.', 'Factores de localización: M-E-T-M (materias, energía, transporte, mercado).', 'Renovable = no se agota.'],
    errores=['Pensar que toda la agricultura es igual.', 'Olvidar los impactos ambientales.', 'Clasificar la nuclear como renovable.'],
    videos=[('jXCW3ljac_E', 'Los sectores económicos', 'Clases Particulares en Ávila')],
    mas=r'''<p>Busca en la web de Red Eléctrica (sección de datos) la generación de electricidad de hoy en España y anota el porcentaje de cada fuente. Compáralo con tu mix del simulador.</p>''',
)
