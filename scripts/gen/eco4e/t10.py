from svgs import *


def figs():
    B = [('Socios clave', 10, 10, 80, 150, C3), ('Actividades clave', 92, 10, 80, 74, C4), ('Recursos clave', 92, 86, 80, 74, C4), ('Propuesta de valor', 174, 10, 80, 150, AC),
         ('Relación', 256, 10, 80, 74, C2), ('Canales', 256, 86, 80, 74, C2), ('Clientes', 338, 10, 80, 150, C2), ('Costes', 10, 162, 203, 44, C5), ('Ingresos', 215, 162, 203, 44, C6)]
    b = ''
    for t, x, y, w, h, c in B:
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}" opacity=".15" stroke="{c}"/>' + ''.join(txt(x + w / 2, y + 16 + 13 * k, p, c, 10, 'middle', True) for k, p in enumerate(t.split(' ', 1)))
    f1 = svg(428, 212, b, 'Lienzo de modelo de negocio con sus nueve bloques')
    b2 = ''
    for i, (t, d, c) in enumerate([('Cliente', 'perfil, tareas, frustraciones', C2), ('Problema', 'qué le duele o qué desea', C4), ('Solución', 'producto o servicio', AC), ('Valor', 'por qué nos elegirá', C6)]):
        y = 15 + i * 42
        b2 += f'<rect x="20" y="{y}" width="110" height="34" rx="6" fill="{c}" opacity=".2" stroke="{c}"/>' + txt(75, y + 22, t, c, 12.5, 'middle', True) + txt(145, y + 22, d, FG, 12, 'start')
    f2 = svg(420, 185, b2, 'De la persona cliente a la propuesta de valor')
    return [('Lienzo', f1, 'Nueve bloques en una sola página para describir cómo funciona un negocio.'),
            ('Propuesta de valor', f2, 'Empieza por la persona a la que quieres ayudar.')]


T = dict(
    n=10, id='modelo-negocio', titulo='El modelo de negocio', bloque='El proyecto emprendedor', saberes=['D1'],
    objetivo='Identificar clientes y sus necesidades, formular una propuesta de valor y describir un proyecto con el lienzo de modelo de negocio, analizando el entorno con un DAFO.',
    flash=[
        'Modelo de negocio: cómo una organización crea, entrega y capta valor.',
        'Empieza por el cliente: quién es, qué necesita, qué le frustra.',
        'Propuesta de valor: por qué te elegirán a ti.',
        'Lienzo de modelo de negocio: nueve bloques en una página.',
        'DAFO del proyecto: debilidades, amenazas, fortalezas y oportunidades.',
    ],
    cero=[
        'Una buena idea necesita clientes que la quieran.',
        'El modelo de negocio explica cómo funcionará el proyecto.',
        'El lienzo lo resume todo en una hoja.',
    ],
    fondo=[
        ('Clientes y propuesta de valor', r'''<p>Todo empieza por un <b>segmento de clientes</b> concreto. Se puede describir con un perfil ficticio (una «persona»): edad, hábitos, problemas. La <b>propuesta de valor</b> explica qué problema resuelves o qué deseo cumples y por qué eres distinto de la competencia.</p>'''),
        ('El lienzo de modelo de negocio', r'''<p>El lienzo reúne nueve bloques: <b>clientes</b>, <b>propuesta de valor</b>, <b>canales</b> (cómo llegas), <b>relación</b> con los clientes, <b>fuentes de ingresos</b>, <b>recursos</b>, <b>actividades</b> y <b>socios clave</b>, y <b>estructura de costes</b>. Se rellena con notas que se cambian a medida que aprendes. Es útil tanto para empresas como para proyectos sociales del instituto.</p>'''),
        ('Analizar el entorno', r'''<p>El <b>DAFO</b> examina lo interno (fortalezas y debilidades del equipo y del proyecto) y lo externo (oportunidades y amenazas: competencia, normas, tendencias). Para un proyecto de rutas en kayak por el Mar Menor, una oportunidad sería el turismo de naturaleza; una amenaza, los episodios de mala calidad del agua.</p>
<div class="box trap"><b>Cuidado</b> «Todo el mundo» no es un segmento de clientes: cuanto más concreto, mejor.</div>'''),
    ],
    reel='ee4-t10-lienzo', sim=('lienzo', 'Rellena el lienzo', 'Recorre los nueve bloques del lienzo con un ejemplo de alquiler de kayaks en el Mar Menor y piensa cómo serían los de tu proyecto.'),
    ejemplos=[
        dict(t='Propuesta de valor', enun='Escribe una propuesta de valor para un servicio de clases particulares entre estudiantes de un instituto de Lorca.',
             sol='<p>«Clases de repaso con alumnos de cursos superiores, a precio asequible, en el propio barrio y con horario flexible.»</p><p class="sol-ok">Cliente, beneficio y diferencia.</p>'),
        dict(t='Bloques', enun='¿En qué bloque del lienzo va «pago por hora de clase»?',
             sol='<p>Fuentes de ingresos.</p><p class="sol-ok">Ingresos.</p>'),
        dict(t='DAFO', enun='Clasifica: «somos tres y sabemos de redes sociales» y «ya hay una academia grande en el barrio».',
             sol='<p>La primera es una fortaleza (interna); la segunda, una amenaza (externa).</p><p class="sol-ok">Fortaleza y amenaza.</p>'),
    ],
    test=[
        dict(q='La propuesta de valor explica…', o=[
            ('por qué el cliente nos elegirá', True, 'Qué problema resolvemos y cómo.'),
            ('cuánto cuesta el local', False, 'Costes.'),
            ('quiénes son los socios', False, 'Socios clave.'),
            ('el nombre de la empresa', False, 'No.')]),
        dict(q='El lienzo de modelo de negocio tiene…', o=[
            ('nueve bloques', True, 'En una página.'),
            ('tres bloques', False, 'No.'),
            ('cien páginas', False, 'Es un resumen.'),
            ('un solo bloque', False, 'No.')]),
        dict(q='En un DAFO, la competencia es…', o=[
            ('una amenaza', True, 'Externa y negativa.'),
            ('una fortaleza', False, 'Interna y positiva.'),
            ('una debilidad', False, 'Interna.'),
            ('una oportunidad', False, 'Positiva.')]),
        dict(q='«Canales» se refiere a…', o=[
            ('cómo llegamos al cliente', True, 'Venta, distribución y comunicación.'),
            ('el dinero que entra', False, 'Ingresos.'),
            ('el equipo', False, 'Recursos.'),
            ('los proveedores', False, 'Socios.')]),
    ],
    trucos=['Rellena primero clientes y propuesta de valor.', 'Usa notas adhesivas: el lienzo cambia.', 'DAFO: arriba lo interno, abajo lo externo.'],
    errores=['Definir clientes demasiado amplios.', 'Confundir canales con ingresos.', 'Pensar que el lienzo es definitivo.'],
    videos=[('ZQgXyiozmYY', 'Modelo de negocio Canvas explicado paso a paso', 'Aprendiz Financiero')],
    mas=r'''<p>Elige un negocio de tu barrio y rellena su lienzo de modelo de negocio a partir de lo que observas. Después compáralo con el de un compañero.</p>''',
)
