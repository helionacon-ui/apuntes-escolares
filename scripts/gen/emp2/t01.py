from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 460, 250
    b = arrow_defs()
    b += caja(160, 92, 140, 66, 'EMPRESA', ['combina factores', 'para crear valor'], AC)
    els = [(10, 10, 'Personas', ['propietarios, directivos,', 'trabajadores'], C3), (310, 10, 'Capital', ['dinero, máquinas,', 'locales'], C4),
           (10, 180, 'Organización', ['reglas, funciones,', 'jerarquía'], C6), (310, 180, 'Entorno', ['clientes, proveedores,', 'leyes, competencia'], C5)]
    for x, y, t, l, c in els:
        b += caja(x, y, 140, 62, t, l, c)
    b += line(150, 60, 178, 90, MU, 1.5, None, True) + line(310, 60, 282, 90, MU, 1.5, None, True)
    b += line(150, 190, 178, 160, MU, 1.5, None, True) + line(310, 190, 282, 160, MU, 1.5, None, True)
    f1 = svg(W, H, b, 'Elementos de la empresa alrededor de la empresa')
    rows = [('Autónomo', '1 persona · resp. ilimitada · sin capital mínimo', AC),
            ('Comunidad de bienes', '2 o más comuneros · resp. ilimitada', C3),
            ('S. L.', 'capital desde 1 € · resp. limitada al capital', C4),
            ('S. A.', 'capital mínimo 60 000 € · acciones', C5),
            ('Cooperativa', 'socios con igual voto · resp. limitada', C6),
            ('S. laboral', 'trabajadores con la mayoría del capital', C2)]
    f2 = tabla(rows, x2=170, size=12, label='Comparación de formas jurídicas')
    return [('Los elementos de la empresa', f1, 'La empresa organiza personas y capital dentro de un entorno que la condiciona y al que también influye.'),
            ('Formas jurídicas más habituales', f2, 'La responsabilidad limitada protege el patrimonio personal; por eso casi todas las empresas nuevas con socios son sociedades limitadas.')]


T = dict(
    n=1, id='empresa', titulo='La empresa, el empresario y las formas jurídicas', bloque='La empresa y su entorno', saberes=['A1'],
    objetivo='Definir la empresa, distinguir sus elementos, funciones y objetivos, explicar las teorías sobre el empresario y elegir la forma jurídica adecuada para un proyecto.',
    flash=[
        'Empresa: unidad económica que combina factores productivos (trabajo, capital, recursos) bajo una dirección para producir bienes o servicios y venderlos en el mercado.',
        'Funciones: producir, crear valor (valor añadido = ventas − compras externas), generar renta y empleo, innovar y asumir riesgos.',
        'Objetivos: beneficio, crecimiento, supervivencia, cuota de mercado, responsabilidad social. Hoy se habla de crear valor para todos los grupos de interés.',
        'Teorías del empresario: riesgo (Knight), innovador (Schumpeter), tecnoestructura (Galbraith); el empresario moderno es directivo y emprendedor.',
        'Formas jurídicas: autónomo y comunidad de bienes (responsabilidad ilimitada); S. L., S. A., cooperativa y sociedad laboral (responsabilidad limitada).',
    ],
    cero=[
        'Una empresa no es solo un local: es una forma de organizar personas y dinero para ofrecer algo que otros quieren pagar.',
        'Si abres una heladería en Cartagena tú solo, eres autónomo: si la tienda debe dinero, responden también tus bienes personales.',
        'Si la abres con dos amigos y creáis una sociedad limitada, cada uno arriesga solo lo que aportó al capital.',
    ],
    fondo=[
        ('Concepto, elementos y funciones', r'''<p>La <b>empresa</b> es una unidad económica de producción que, bajo una <b>dirección</b>, combina factores productivos para ofrecer bienes o servicios en el mercado y obtener un beneficio. Sus <b>elementos</b> son las personas (propietarios, directivos, trabajadores), el capital (financiero y físico: maquinaria, edificios), la organización (estructura y normas) y el entorno con el que se relaciona. Sus <b>funciones</b> económicas son coordinar la producción, <b>crear valor</b> (el <b>valor añadido</b> es la diferencia entre el valor de lo que vende y el de lo que compra a otras empresas), generar <b>rentas</b> (salarios, intereses, beneficios, impuestos), crear empleo, <b>innovar</b> y asumir <b>riesgos</b>. La empresa se ve como un <b>sistema</b> abierto formado por subsistemas (producción, marketing, finanzas, personas) que intercambia información y recursos con el entorno.</p>'''),
        ('Clasificación y objetivos', r'''<p>Las empresas se clasifican por <b>sector</b> (primario, secundario, terciario; hoy se habla también de cuaternario para las del conocimiento), por <b>tamaño</b> (micro, pequeña, mediana y grande; en la UE la mediana tiene menos de 250 trabajadores), por <b>titularidad</b> (privada, pública o mixta), por <b>ámbito</b> (local, regional, nacional, multinacional) y por <b>forma jurídica</b>. El objetivo clásico es <b>maximizar el beneficio</b>, pero las empresas persiguen también supervivencia, crecimiento, cuota de mercado, prestigio y objetivos sociales y medioambientales. La teoría de los <b>grupos de interés</b> (stakeholders) dice que la empresa debe tener en cuenta a propietarios, trabajadores, clientes, proveedores, sociedad y Administración.</p>'''),
        ('El empresario', r'''<p>Las teorías clásicas explican por qué el empresario obtiene un beneficio: <b>Knight</b>, porque asume el <b>riesgo</b> de lo que no se puede asegurar; <b>Schumpeter</b>, porque <b>innova</b> (nuevos productos, procesos, mercados) y provoca la «destrucción creadora»; <b>Galbraith</b> señaló que en las grandes empresas el poder pasa de los propietarios a la <b>tecnoestructura</b>, el grupo de directivos y técnicos. Hoy distinguimos entre <b>empresario-propietario</b> (aporta capital), <b>directivo</b> (gestiona) y <b>emprendedor</b> (detecta oportunidades y pone en marcha proyectos).</p>'''),
        ('Formas jurídicas', r'''<p><b>Empresario individual (autónomo)</b>: una persona física, sin capital mínimo, con <b>responsabilidad ilimitada</b> (responde con todos sus bienes presentes y futuros); tributa por IRPF. <b>Comunidad de bienes</b>: dos o más personas que comparten un bien o negocio, también con responsabilidad ilimitada. <b>Sociedad limitada</b> (S. L.): capital dividido en participaciones; desde la Ley 18/2022 («Crea y Crece») puede constituirse con <b>1 €</b>, aunque mientras el capital no llegue a 3 000 € hay reglas de protección para los acreedores; responsabilidad <b>limitada</b> al capital aportado; tributa por Impuesto sobre Sociedades. <b>Sociedad anónima</b> (S. A.): capital mínimo de <b>60 000 €</b>, desembolsado al menos en un 25 %, dividido en acciones que pueden negociarse; pensada para grandes empresas. <b>Cooperativa</b>: sociedad democrática (cada socio, un voto) que busca satisfacer necesidades de sus socios; muy presente en el campo murciano. <b>Sociedad laboral</b>: S. A. o S. L. en la que los trabajadores con contrato indefinido tienen la mayoría del capital.</p>
<div class="box trap"><b>Cuidado</b> Responsabilidad limitada no significa que la empresa no pague sus deudas: significa que los socios responden solo hasta lo que aportaron.</div>'''),
    ],
    reel='e-t1-empresa', sim=('formas', 'Elige tu forma jurídica', 'Indica cuántos promotores sois, cuánto capital tenéis y si queréis limitar el riesgo: el simulador propone la forma jurídica más adecuada y explica por qué.'),
    ejemplos=[
        dict(t='Valor añadido', enun=r'''<p>Una heladería de Cartagena vende 90 000 € al año. Compra leche, fruta, envases y energía por 35 000 €. ¿Qué valor añade?</p>''',
             sol=r'''<p>Valor añadido = ventas − compras a otras empresas = 90 000 − 35 000 = <b>55 000 €</b>. Con esa cantidad paga salarios, alquiler (si es a un particular), intereses, impuestos y, si sobra, obtiene beneficio. Es la aportación de la empresa a la riqueza (al PIB).</p>'''),
        dict(t='Elige forma jurídica', enun=r'''<p>Tres amigas de Murcia quieren crear una tienda online de ropa de segunda mano. Tienen 3 000 € y no quieren arriesgar sus bienes personales. ¿Qué forma jurídica les recomiendas?</p>''',
             sol=r'''<p>Una <b>sociedad limitada</b>: admite varios socios, no exige mucho capital y la responsabilidad se limita a lo aportado. La S. A. exige 60 000 €; el autónomo y la comunidad de bienes tienen responsabilidad ilimitada. Si las tres fueran a trabajar en la empresa y quisieran decidir con igual voto, también podrían plantearse una <b>cooperativa</b> de trabajo.</p>'''),
        dict(t='Teorías', enun=r'''<p>Explica con un ejemplo la idea de empresario innovador de Schumpeter.</p>''',
             sol=r'''<p>Para Schumpeter el beneficio es el premio a la <b>innovación</b>: quien introduce un producto, un proceso, un mercado o una organización nuevos obtiene ventaja hasta que otros lo imitan. Ejemplo: una empresa que empieza a repartir compra del súper en bicicleta eléctrica por el casco antiguo de Murcia gana clientes hasta que la competencia copia la idea. La innovación desplaza a lo viejo: es la «destrucción creadora».</p>'''),
    ],
    test=[
        dict(q='El valor añadido de una empresa es…', o=[
            ('Ventas menos compras a otras empresas', True, 'Lo que la empresa aporta por sí misma.'),
            ('Ventas menos salarios', False, 'Los salarios se pagan con el valor añadido.'),
            ('El beneficio neto', False, 'El beneficio es solo una parte del valor añadido.'),
            ('El precio con IVA', False, 'No.')]),
        dict(q='¿Qué forma jurídica tiene responsabilidad ilimitada?', o=[
            ('Empresario individual', True, 'Responde con todo su patrimonio.'),
            ('Sociedad limitada', False, 'Limitada al capital.'),
            ('Sociedad anónima', False, 'Limitada al capital.'),
            ('Sociedad laboral', False, 'Es una S. A. o S. L.')]),
        dict(q='El capital mínimo de una sociedad anónima es…', o=[
            ('60 000 €', True, 'Desembolsado al menos en un 25 %.'),
            ('3 000 €', False, 'Era el mínimo antiguo de la S. L.'),
            ('1 €', False, 'Es el mínimo actual de la S. L.'),
            ('No hay mínimo', False, 'Sí lo hay.')]),
        dict(q='Para Knight, el beneficio del empresario es la recompensa por…', o=[
            ('Asumir riesgos no asegurables', True, 'Incertidumbre.'),
            ('Innovar', False, 'Eso es Schumpeter.'),
            ('Dirigir la tecnoestructura', False, 'Galbraith.'),
            ('Trabajar más horas', False, 'No.')]),
    ],
    trucos=['Para elegir forma jurídica piensa en tres preguntas: ¿cuántos sois?, ¿cuánto capital?, ¿queréis limitar el riesgo?', 'Knight = riesgo, Schumpeter = innovación, Galbraith = tecnoestructura.', 'En un ejercicio de valor añadido no restes los salarios: se pagan con él.'],
    errores=['Decir que la S. L. necesita 3 000 €: desde 2022 basta 1 €.', 'Confundir empresa con empresario: la empresa es la organización; el empresario, quien la dirige o asume el riesgo.', 'Pensar que la cooperativa no busca beneficios: busca el beneficio de sus socios.'],
    videos=[('7Ihh-Hn8MwU', 'Clasificación de las empresas según su forma jurídica', 'Economía Desde Casa'), ('UIoeUQR8wtA', 'Elementos de la empresa', 'Guilleconomics')],
    mas=r'''<p>El <a href="https://www.ine.es/" rel="noopener" target="_blank">INE</a> publica cada año el Directorio Central de Empresas: busca cuántas empresas hay en la Región de Murcia según su tamaño. Verás que la inmensa mayoría tienen menos de diez trabajadores.</p>''',
)
