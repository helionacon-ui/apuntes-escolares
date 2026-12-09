from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 490, 220
    b = ''
    b += caja(175, 8, 120, 42, 'Dirección', ['general'], AC, 11.5)
    ds = [(10, 'Producción', C4), (130, 'Marketing', C5), (250, 'Finanzas', C6), (370, 'Personas', C3)]
    b += line(235, 50, 235, 70, MU, 1.5) + line(65, 70, 425, 70, MU, 1.5)
    for x, t, c in ds:
        b += line(x + 55, 70, x + 55, 90, MU, 1.5) + caja(x, 90, 110, 40, t, [], c, 11)
        b += line(x + 55, 130, x + 55, 150, MU, 1, '3 3') + caja(x + 10, 150, 90, 30, 'equipo', [], c, 10, .05)
    b += caja(330, 8, 120, 42, 'Asesoría', ['staff'], MU, 10.5, .06) + line(295, 29, 330, 29, MU, 1, '3 3')
    b += txt(235, 210, 'Estructura funcional con un órgano staff (asesoría)', MU, 10.5, 'middle')
    f1 = svg(W, H, b, 'Organigrama funcional con staff')
    rows = [('Salario bruto', 'lo que figura en el contrato', AC), ('− Retenciones', 'IRPF y cotización del trabajador', C5), ('= Salario neto', 'lo que cobra el trabajador', C6),
            ('+ Cotizaciones', 'Seguridad Social a cargo de la empresa', C4), ('= Coste laboral', 'bruto + cotizaciones de la empresa', C3)]
    f2 = tabla(rows, x2=150, size=12, label='Del salario bruto al coste laboral')
    return [('Un organigrama funcional', f1, 'Cada departamento agrupa una función; el staff asesora pero no da órdenes a la línea.'),
            ('Salario y coste laboral', f2, 'A la empresa un trabajador le cuesta más que su salario bruto, y el trabajador cobra menos que ese bruto.')]


T = dict(
    n=8, id='personas', titulo='Organización y gestión de personas', bloque='Las áreas funcionales', saberes=['C2'],
    objetivo='Explicar las funciones de la dirección, los principios de organización y los tipos de estructura, los estilos de liderazgo y las teorías de la motivación, y gestionar el ciclo de las personas: selección, contratos, salario y coste laboral.',
    flash=[
        'Funciones de la dirección: planificar, organizar, gestionar personas (dirigir y motivar) y controlar.',
        'Estructuras: lineal, funcional, en línea y staff, divisional, matricial y en red. Se representan con organigramas.',
        'Organización formal (la diseñada) e informal (relaciones espontáneas). Principios: jerarquía, unidad de mando, especialización, tramo de control.',
        'Motivación: Maslow (pirámide de necesidades), Herzberg (factores higiénicos y motivadores), McGregor (teorías X e Y).',
        'Coste laboral = salario bruto + cotizaciones a la Seguridad Social a cargo de la empresa. Salario neto = bruto − retenciones del trabajador.',
    ],
    cero=[
        'Una empresa es un equipo: alguien debe decidir quién hace qué y quién manda a quién.',
        'El organigrama es el dibujo de esa organización.',
        'Contratar a alguien cuesta más que su sueldo, porque la empresa también paga a la Seguridad Social.',
    ],
    fondo=[
        ('La dirección', r'''<p>La <b>dirección</b> coordina los recursos para alcanzar los objetivos. Sus funciones (a partir de Fayol) son: <b>planificar</b> (fijar objetivos y cómo alcanzarlos, a corto, medio y largo plazo), <b>organizar</b> (diseñar la estructura y repartir tareas), <b>gestionar los recursos humanos</b> (dirigir, motivar, liderar, comunicar) y <b>controlar</b> (comparar resultados con objetivos y corregir). Los niveles directivos son <b>alta dirección</b> (decisiones estratégicas), <b>dirección intermedia</b> (tácticas) y <b>dirección operativa</b> (decisiones del día a día). Estilos de <b>liderazgo</b>: autoritario o autocrático, democrático o participativo, y liberal (laissez-faire). Hoy se valora el liderazgo transformacional y la inteligencia emocional.</p>'''),
        ('La organización', r'''<p>La organización <b>formal</b> es la estructura diseñada (puestos, jerarquía, normas); la <b>informal</b> son las relaciones que surgen entre personas (amistades, líderes naturales). Principios: <b>jerarquía</b>, <b>unidad de mando</b> (cada persona recibe órdenes de un solo jefe), <b>especialización</b>, <b>tramo de control</b> (número de subordinados por jefe), coordinación y <b>delegación</b>. La departamentalización puede ser por funciones, productos, zonas o clientes. Estructuras: <b>lineal</b> (jerarquía pura, pymes), <b>funcional</b> (por especialistas), <b>en línea y staff</b> (añade órganos asesores sin autoridad de mando), <b>divisional</b> (cada división por producto o zona tiene sus departamentos), <b>matricial</b> (doble dependencia: función y proyecto) y <b>en red</b> (empresa núcleo que coordina colaboradores externos).</p>'''),
        ('Motivación', r'''<p><b>Maslow</b> ordena las necesidades en una pirámide: fisiológicas, seguridad, afiliación, reconocimiento y autorrealización; satisfecha una, motiva la siguiente. <b>Herzberg</b> distingue <b>factores higiénicos</b> (salario, condiciones, seguridad: su falta desmotiva, pero su presencia no motiva) y <b>motivadores</b> (logro, reconocimiento, responsabilidad, el propio trabajo). <b>McGregor</b> contrapone la <b>teoría X</b> (las personas evitan trabajar y hay que controlarlas) y la <b>teoría Y</b> (les gusta asumir responsabilidades si se les da confianza). <b>Mayo</b>, con los experimentos de Hawthorne, mostró la importancia de las relaciones humanas.</p>'''),
        ('Gestión de personas', r'''<p>El departamento de personas planifica plantillas, <b>recluta</b> (interno o externo) y <b>selecciona</b> (currículo, pruebas, entrevista), forma, evalúa el desempeño y retribuye. El <b>contrato de trabajo</b> puede ser <b>indefinido</b> (también fijo discontinuo para actividades de temporada), <b>temporal</b> (por circunstancias de la producción o por sustitución, desde la reforma laboral de 2021) o <b>formativo</b> (formación en alternancia u obtención de práctica profesional). La <b>nómina</b> recoge el salario bruto (salario base, complementos, pagas extra) y las deducciones del trabajador (cotización a la Seguridad Social y retención del IRPF), cuyo resultado es el <b>salario neto</b>. Además, la empresa paga sus propias <b>cotizaciones</b> (contingencias comunes, desempleo, formación, accidentes…), que en conjunto suelen rondar un 30 % del salario bruto, según el contrato y la actividad. Así, <b>coste laboral = bruto + cotizaciones de la empresa</b>.</p>
<div class="box trap"><b>Cuidado</b> Las cotizaciones del trabajador se <b>restan</b> del bruto (salario neto); las de la empresa se <b>suman</b> al bruto (coste laboral).</div>'''),
    ],
    reel='e-t8-personas', sim=('coste', 'Calcula el coste laboral', 'Mueve el salario bruto, el porcentaje de cotización de la empresa y el del trabajador: el simulador muestra el salario neto aproximado y lo que le cuesta a la empresa.'),
    ejemplos=[
        dict(t='Coste laboral', enun=r'''<p>Un técnico de una empresa de Molina de Segura tiene un salario bruto anual de 24 000 €. La empresa cotiza un 31 % y al trabajador se le retiene un 6,5 % de Seguridad Social y un 12 % de IRPF. Calcula el coste laboral y el salario neto.</p>''',
             sol=r'''<p>Cotización de la empresa = 0,31 × 24 000 = 7 440 €. <b>Coste laboral</b> = 24 000 + 7 440 = <b>31 440 €</b>. Deducciones del trabajador = (0,065 + 0,12) × 24 000 = 4 440 €. <b>Salario neto</b> = 24 000 − 4 440 = <b>19 560 €</b>. Los porcentajes son de ejemplo: en el examen usa los que te den.</p>'''),
        dict(t='Estructura', enun=r'''<p>Una empresa de Murcia fabrica muebles, colchones e iluminación, cada línea con su propio equipo de producción y ventas. ¿Qué estructura tiene? ¿Ventajas e inconvenientes?</p>''',
             sol=r'''<p>Estructura <b>divisional</b> por productos. Ventajas: cada división se adapta a su mercado, responsabilidad clara por resultados, facilita crecer. Inconvenientes: duplica departamentos y costes; puede haber competencia interna entre divisiones.</p>'''),
        dict(t='Motivación', enun=r'''<p>Una plantilla tiene buen salario pero está desmotivada porque nunca se le reconoce nada. Explícalo con Herzberg.</p>''',
             sol=r'''<p>El <b>salario</b> es un <b>factor higiénico</b>: evita la insatisfacción, pero no motiva. Faltan <b>factores motivadores</b>: reconocimiento, responsabilidad, posibilidades de progreso. La empresa debería dar más autonomía, reconocer los logros y ofrecer formación y promoción.</p>'''),
    ],
    test=[
        dict(q='El coste laboral para la empresa es…', o=[
            ('Salario bruto + cotizaciones a cargo de la empresa', True, 'Lo que paga en total.'),
            ('Salario neto', False, 'Eso cobra el trabajador.'),
            ('Salario bruto − IRPF', False, 'No.'),
            ('Solo las cotizaciones', False, 'No.')]),
        dict(q='En la estructura en línea y staff, el staff…', o=[
            ('Asesora pero no manda sobre la línea', True, 'Órgano consultivo.'),
            ('Es la alta dirección', False, 'No.'),
            ('Tiene doble dependencia', False, 'Eso es la matricial.'),
            ('Agrupa por productos', False, 'Divisional.')]),
        dict(q='Para Herzberg, el salario es un factor…', o=[
            ('Higiénico', True, 'Su falta desmotiva.'),
            ('Motivador', False, 'No.'),
            ('De autorrealización', False, 'Maslow.'),
            ('Teoría X', False, 'McGregor.')]),
        dict(q='La función de comparar resultados con objetivos es…', o=[
            ('Controlar', True, 'Y corregir.'),
            ('Planificar', False, 'Fijar objetivos.'),
            ('Organizar', False, 'Estructura.'),
            ('Motivar', False, 'No.')]),
    ],
    trucos=['Neto = bruto − lo del trabajador. Coste = bruto + lo de la empresa.', 'Matricial = dos jefes; divisional = mini-empresas dentro de la empresa.', 'Herzberg: higiénicos evitan quejas; motivadores generan ganas.'],
    errores=['Sumar el IRPF al coste laboral: lo paga el trabajador (la empresa solo lo retiene).', 'Confundir organización informal con desorganización.', 'Decir que la unidad de mando se cumple en la estructura matricial.'],
    videos=[('24uRadAvS94', 'Organigrama de una empresa y sus tipos', 'Economía Desde Casa')],
    mas=r'''<p>El <a href="https://www.sepe.es/" rel="noopener" target="_blank">Servicio Público de Empleo Estatal (SEPE)</a> explica los modelos de contrato vigentes. Compara las condiciones de un contrato indefinido y uno fijo discontinuo.</p>''',
)
