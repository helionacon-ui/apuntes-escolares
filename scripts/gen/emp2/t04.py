from svgs import *
from ._fig import tabla, caja
import math


def figs():
    W, H = 440, 270
    b = arrow_defs()
    cx, cy, r = 220, 140, 92
    pas = [('CREAR', 'prototipo / PMV', AC), ('MEDIR', 'datos de clientes', C4), ('APRENDER', '¿pivotar o seguir?', C6)]
    for k, (t, s, c) in enumerate(pas):
        a = -math.pi / 2 + k * 2 * math.pi / 3
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="42" fill="{c}" opacity=".12" stroke="{c}"/>' + txt(x, y - 2, t, c, 13, 'middle', True) + txt(x, y + 14, s, FG, 10, 'middle')
        a2 = a + 2 * math.pi / 3
        m1, m2 = a + .55, a2 - .55
        b += line(cx + r * math.cos(m1), cy + r * math.sin(m1), cx + r * math.cos(m2), cy + r * math.sin(m2), MU, 1.5, None, True)
    b += txt(cx, cy + 4, 'Lean Startup', MU, 12, 'middle', True)
    f1 = svg(W, H, b, 'Ciclo crear, medir y aprender')
    rows = [('Incremental', 'mejora pequeña de algo que existe', AC), ('Radical', 'producto o proceso totalmente nuevo', C4),
            ('Disruptiva', 'cambia el mercado y desplaza a los líderes', C5), ('De producto', 'qué se ofrece', C3), ('De proceso', 'cómo se produce o se entrega', C6),
            ('Abierta', 'con universidades, startups, clientes', C2)]
    f2 = tabla(rows, x2=130, size=12, label='Tipos de innovación')
    return [('Crear, medir, aprender', f1, 'Lean Startup propone lanzar pronto un producto mínimo, medir cómo responde el cliente y aprender rápido.'),
            ('Tipos de innovación', f2, 'Por grado (incremental, radical, disruptiva) y por objeto (producto, proceso, organización, marketing).')]


T = dict(
    n=4, id='innovacion', titulo='Innovación y emprendimiento', bloque='Innovación y modelos de negocio', saberes=['B1'],
    objetivo='Explicar qué es la innovación y sus tipos, la relación entre I+D+i y competitividad, y aplicar métodos como el design thinking y el Lean Startup para convertir una idea en un proyecto validado y presentarla en un elevator pitch.',
    flash=[
        'Innovar es aplicar con éxito en el mercado algo nuevo o mejorado: producto, proceso, organización o marketing. I+D+i = investigación + desarrollo + innovación.',
        'Por grado: incremental (mejora), radical (algo nuevo) y disruptiva (cambia las reglas del mercado y desplaza a los líderes).',
        'Design thinking: empatizar, definir, idear, prototipar y testear, con el usuario en el centro.',
        'Lean Startup (Eric Ries): crear un producto mínimo viable (PMV o MVP), medir y aprender; pivotar si los datos lo piden.',
        'Elevator pitch: presentación de la idea en unos 30-60 segundos: problema, solución, cliente, ventaja y petición.',
    ],
    cero=[
        'Una idea no es una innovación hasta que alguien la usa y la paga.',
        'Las startups no empiezan haciendo el producto perfecto: prueban una versión sencilla con clientes reales.',
        'Si los clientes no la quieren, cambian de rumbo pronto, antes de gastar todo el dinero.',
    ],
    fondo=[
        ('Innovación e I+D+i', r'''<p>La <b>innovación</b> es la introducción en el mercado de un producto, proceso o método nuevo o significativamente mejorado. El <b>Manual de Oslo</b> de la OCDE distinguía innovación de <b>producto</b>, de <b>proceso</b>, de <b>organización</b> y de <b>marketing</b> (la edición de 2018 las agrupa en producto y proceso de negocio). La <b>I+D+i</b> encadena la <b>investigación</b> (básica o aplicada), el <b>desarrollo</b> tecnológico (convertir conocimiento en prototipos) y la <b>innovación</b> (llevarlo al mercado). Se protege con <b>patentes</b>, modelos de utilidad, marcas, diseños o secreto industrial. La innovación es la base de la <b>competitividad</b>: permite diferenciarse o reducir costes. La <b>innovación abierta</b> colabora con universidades, centros tecnológicos y startups.</p>'''),
        ('Grados de innovación', r'''<p>La <b>incremental</b> mejora poco a poco lo que ya existe (una nueva versión de un móvil con mejor batería); es frecuente y poco arriesgada. La <b>radical</b> crea algo nuevo que no existía (el primer coche eléctrico de serie, la vacuna de ARN). La <b>disruptiva</b>, concepto de Clayton <b>Christensen</b>, empieza a menudo con un producto más sencillo o barato para clientes desatendidos y acaba desplazando a las empresas líderes (la fotografía digital frente al carrete; el streaming frente al videoclub). También se habla de innovación <b>social</b> (resuelve problemas sociales) y <b>sostenible</b> (reduce el impacto ambiental).</p>'''),
        ('Del problema a la solución: design thinking', r'''<p>El <b>design thinking</b> es un método centrado en las personas con cinco fases: <b>empatizar</b> (observar y entrevistar a los usuarios), <b>definir</b> el problema real («¿cómo podríamos…?»), <b>idear</b> muchas soluciones (lluvia de ideas, SCAMPER), <b>prototipar</b> de forma rápida y barata (papel, maquetas, simulaciones) y <b>testear</b> con usuarios para mejorar. Es iterativo: se vuelve atrás tantas veces como haga falta. Otras herramientas para generar ideas son el mapa de empatía, los seis sombreros de De Bono o el análisis de tendencias.</p>'''),
        ('Validar: Lean Startup y el pitch', r'''<p>El método <b>Lean Startup</b> (Eric Ries, 2011) trata cada idea como una <b>hipótesis</b> que hay que validar. Se construye un <b>producto mínimo viable</b> (PMV): la versión más sencilla que permite aprender de los clientes (una página web con un botón de reserva, un servicio hecho a mano). Se <b>mide</b> con métricas útiles (cuántos se registran, cuántos repiten, cuántos pagan) y se <b>aprende</b>: si se confirma la hipótesis, se sigue; si no, se <b>pivota</b> (se cambia un elemento clave: cliente, producto, canal, precio). Steve <b>Blank</b> añadió el <b>desarrollo de clientes</b>: «sal del edificio» y habla con ellos. Para conseguir apoyo o inversión se presenta la idea en un <b>elevator pitch</b>: una presentación breve (unos 30-60 segundos) con el problema, la solución, el cliente, la ventaja frente a la competencia y lo que se pide.</p>
<div class="box trap"><b>Cuidado</b> El PMV no es un producto malo: es el mínimo que permite <b>aprender</b> si los clientes lo quieren.</div>'''),
    ],
    reel='e-t4-innovacion', sim=('pitch', 'Prepara tu elevator pitch', 'Escribe las cinco partes de tu pitch: el simulador cuenta las palabras, calcula cuánto tardarías en decirlo y te avisa si falta alguna parte.'),
    ejemplos=[
        dict(t='Clasifica', enun=r'''<p>Clasifica por su grado estas innovaciones: un champú con un envase que gasta un 20 % menos de plástico; las plataformas de música en streaming; el primer teléfono móvil.</p>''',
             sol=r'''<p>Envase con menos plástico: <b>incremental</b> (y sostenible), mejora algo existente. Streaming: <b>disruptiva</b>, cambió la forma de consumir música y desplazó a la venta de discos. Primer teléfono móvil: <b>radical</b>, un producto que no existía. La disrupción se mide por su efecto en el mercado, no solo por la novedad técnica.</p>'''),
        dict(t='PMV', enun=r'''<p>Una estudiante de Cartagena quiere lanzar una app de intercambio de libros de texto entre familias. Diseña un PMV y dos métricas.</p>''',
             sol=r'''<p><b>PMV</b>: un formulario web y un grupo de mensajería del instituto en el que las familias publican los libros que ofrecen y buscan; ella hace los emparejamientos a mano. <b>Métricas</b>: número de familias que se apuntan en dos semanas y porcentaje de intercambios realizados. Si casi nadie intercambia, <b>pivota</b> (por ejemplo, venta de segunda mano a precio fijo en lugar de trueque).</p>'''),
        dict(t='Pitch', enun=r'''<p>Escribe un elevator pitch de cinco frases para esa app.</p>''',
             sol=r'''<p><b>Problema</b>: cada septiembre las familias gastan mucho en libros que solo se usan un curso. <b>Solución</b>: una app para intercambiar libros con otras familias del mismo centro. <b>Cliente</b>: familias de ESO y Bachillerato de Cartagena. <b>Ventaja</b>: es local, gratuita para intercambiar y ya tenemos 120 familias en la prueba piloto. <b>Petición</b>: buscamos que el AMPA nos ayude a darla a conocer en su centro.</p>'''),
    ],
    test=[
        dict(q='Una innovación disruptiva…', o=[
            ('Cambia el mercado y desplaza a los líderes', True, 'Christensen.'),
            ('Es una pequeña mejora', False, 'Eso es incremental.'),
            ('Siempre es la más cara', False, 'Suele empezar más barata o sencilla.'),
            ('Solo afecta al proceso', False, 'No.')]),
        dict(q='El producto mínimo viable sirve para…', o=[
            ('Aprender de los clientes con el mínimo esfuerzo', True, 'Validar hipótesis.'),
            ('Vender el producto definitivo', False, 'No.'),
            ('Patentar la idea', False, 'No.'),
            ('Ahorrar impuestos', False, 'No.')]),
        dict(q='Pivotar significa…', o=[
            ('Cambiar un elemento clave del modelo tras medir', True, 'Cambio de rumbo.'),
            ('Cerrar la empresa', False, 'No.'),
            ('Pedir un préstamo', False, 'No.'),
            ('Repetir lo mismo', False, 'Eso es perseverar.')]),
        dict(q='¿Cuál es la primera fase del design thinking?', o=[
            ('Empatizar', True, 'Entender al usuario.'),
            ('Prototipar', False, 'Es la cuarta.'),
            ('Testear', False, 'Es la última.'),
            ('Vender', False, 'No es una fase.')]),
    ],
    trucos=['Grado de innovación: ¿mejora (incremental), algo nuevo (radical) o cambia quién gana en el mercado (disruptiva)?', 'Lean Startup en tres verbos: crear, medir, aprender.', 'Un buen pitch acaba con una petición concreta.'],
    errores=['Confundir invención con innovación: la innovación llega al mercado.', 'Decir que el PMV es un prototipo que no se enseña a nadie.', 'Pensar que el design thinking empieza por la solución.'],
    videos=[('aC9WiC6rNo4', 'Innovación radical, disruptiva e incremental', 'Mariana G Carbajal'), ('Mh4KzrzRcw4', 'Método Lean Startup explicado con ejemplos', 'Economía con Inma')],
    mas=r'''<p>La <a href="https://www.oepm.es/" rel="noopener" target="_blank">Oficina Española de Patentes y Marcas</a> explica cómo se protege una invención o una marca. Busca la diferencia entre patente y modelo de utilidad.</p>''',
)
