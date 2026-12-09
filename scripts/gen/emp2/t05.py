from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 540, 300
    b = ''
    cw = 106
    cols = [(4, 'Socios clave', ['proveedores,', 'aliados'], C3, 200), (110, 'Actividades', ['qué hacemos'], C3, 98), (110, 'Recursos', ['qué necesitamos'], C3, 98),
            (216, 'Propuesta', ['de valor:', 'qué problema', 'resolvemos y', 'por qué nos eligen'], AC, 200),
            (322, 'Relaciones', ['cómo tratamos', 'al cliente'], C6, 98), (322, 'Canales', ['cómo llegamos'], C6, 98), (428, 'Segmentos', ['a quién', 'servimos'], C6, 200)]
    ys = {}
    for x, t, l, c, h in cols:
        y = ys.get(x, 4)
        b += caja(x, y, cw - 4, h - 4, t, l, c, 10.5)
        ys[x] = y + h
    b += caja(4, 206, 264, 90, 'Estructura de costes', ['fijos y variables', 'del modelo'], C4, 11)
    b += caja(272, 206, 264, 90, 'Fuentes de ingresos', ['ventas, suscripción,', 'publicidad, comisiones'], C6, 11)
    f1 = svg(W, H, b, 'Lienzo del modelo de negocio con nueve bloques')
    rows = [('Segmentos', 'familias con niños de Cartagena', C6), ('Propuesta', 'helado artesano sin azúcar añadido', AC), ('Canales', 'tienda, reparto a domicilio', C6),
            ('Relaciones', 'tarjeta de fidelidad, redes', C6), ('Ingresos', 'venta por bola y tarrina', C6), ('Recursos', 'obrador, receta, local', C3),
            ('Actividades', 'elaborar, vender, comunicar', C3), ('Socios', 'granja de leche, fruta local', C3), ('Costes', 'alquiler, sueldos, materias', C4)]
    f2 = tabla(rows, x2=110, size=11.5, label='Lienzo de una heladería')
    return [('El lienzo de modelo de negocio', f1, 'A la derecha, el cliente (lo que genera ingresos); a la izquierda, la eficiencia (lo que genera costes). En el centro, la propuesta de valor.'),
            ('Ejemplo: una heladería en Cartagena', f2, 'Un lienzo bien hecho es coherente: los canales llegan al segmento, y los recursos permiten cumplir la propuesta.')]


T = dict(
    n=5, id='canvas', titulo='El modelo de negocio y el lienzo Canvas', bloque='Innovación y modelos de negocio', saberes=['B2'],
    objetivo='Definir modelo de negocio, explicar los nueve bloques del Business Model Canvas, rellenarlo para un proyecto concreto y comprobar su coherencia, y conocer patrones de modelos de negocio.',
    flash=[
        'Modelo de negocio: cómo una organización crea, entrega y captura valor (Osterwalder y Pigneur).',
        'Lienzo Canvas: 9 bloques. Derecha (cliente): segmentos, propuesta de valor, canales, relaciones, ingresos. Izquierda (eficiencia): recursos, actividades, socios, costes.',
        'Se rellena empezando por segmentos y propuesta de valor, y se revisa su coherencia: cada bloque debe apoyar a los demás.',
        'Patrones: freemium, suscripción, plataforma o mercado de dos lados, cebo y anzuelo, larga cola, desagregación, código abierto.',
        'El lienzo es una hipótesis: se valida con clientes y se modifica.',
    ],
    cero=[
        'Dos empresas pueden vender lo mismo y ganar dinero de forma distinta: una vende cada canción, otra cobra una cuota mensual.',
        'El lienzo Canvas es una hoja con nueve casillas para ver todo el negocio de un vistazo.',
        'Se rellena con notas adhesivas, porque se cambia mucho.',
    ],
    fondo=[
        ('Qué es un modelo de negocio', r'''<p>Un <b>modelo de negocio</b> describe la lógica con la que una organización <b>crea</b> valor (qué ofrece), lo <b>entrega</b> (cómo llega al cliente) y lo <b>captura</b> (cómo obtiene ingresos). No es lo mismo que el <b>plan de empresa</b>, que es un documento detallado con estudios de mercado, plan de marketing, de producción, de personas y económico-financiero. Alexander <b>Osterwalder</b> e Yves <b>Pigneur</b> propusieron en 2010 el <b>lienzo de modelo de negocio</b> (Business Model Canvas), una herramienta visual que hoy usan empresas, incubadoras y aceleradoras.</p>'''),
        ('Los nueve bloques', r'''<p><b>1. Segmentos de clientes</b>: grupos de personas u organizaciones a los que se dirige (mercado de masas, nicho, segmentado, plataforma multilateral). <b>2. Propuesta de valor</b>: el conjunto de beneficios que resuelve un problema o satisface una necesidad (novedad, precio, diseño, comodidad, personalización…). <b>3. Canales</b>: cómo se comunica, vende, entrega y atiende (propios o de socios; físicos o digitales). <b>4. Relaciones con clientes</b>: asistencia personal, autoservicio, comunidades, cocreación. <b>5. Fuentes de ingresos</b>: venta, cuota de uso, suscripción, alquiler, licencias, comisiones, publicidad; con precios fijos o dinámicos. <b>6. Recursos clave</b>: físicos, intelectuales, humanos y financieros. <b>7. Actividades clave</b>: producción, resolución de problemas, plataforma. <b>8. Socios clave</b>: alianzas para optimizar, reducir riesgos o conseguir recursos. <b>9. Estructura de costes</b>: costes fijos y variables; modelos centrados en el coste o en el valor.</p>'''),
        ('Patrones de modelos de negocio', r'''<p><b>Freemium</b>: lo básico gratis, lo avanzado de pago (aplicaciones de música o almacenamiento). <b>Suscripción</b>: cuota periódica por el acceso. <b>Plataforma multilateral</b>: une a dos grupos que se necesitan (compradores y vendedores, conductores y pasajeros) y cobra a uno o a los dos. <b>Cebo y anzuelo</b>: producto barato y consumibles caros (impresoras y cartuchos). <b>Larga cola</b>: vender pocas unidades de muchísimos productos de nicho (posible gracias a internet). <b>Desagregación</b>: separar negocios de relación con clientes, de producto y de infraestructura. Los modelos <b>sostenibles</b> y circulares (reparación, alquiler, segunda mano) también son patrones en auge.</p>'''),
        ('Cómo se usa', r'''<p>Se empieza por el <b>cliente</b> y la <b>propuesta de valor</b>, se sigue con canales, relaciones e ingresos, y después con la parte de eficiencia. Luego se comprueba la <b>coherencia</b>: ¿llegan los canales al segmento? ¿Los ingresos cubren la estructura de costes? ¿Tenemos los recursos y socios para cumplir la promesa? Cada bloque es una <b>hipótesis</b> que hay que validar con clientes (tema 4). Al pivotar, cambia uno o varios bloques.</p>
<div class="box trap"><b>Cuidado</b> En el examen, rellena cada bloque con ideas concretas del caso, no con la definición del bloque.</div>'''),
    ],
    reel='e-t5-canvas', sim=('canvas', '¿En qué bloque del lienzo va?', 'Lee cada elemento de un negocio y colócalo en uno de los nueve bloques del lienzo Canvas.'),
    ejemplos=[
        dict(t='Rellena el lienzo', enun=r'''<p>Rellena el lienzo de un servicio de alquiler de bicicletas eléctricas para turistas en Cartagena.</p>''',
             sol=r'''<p><b>Segmentos</b>: turistas de crucero y de fin de semana. <b>Propuesta</b>: recorrer el patrimonio sin cansarse, con ruta guiada en el móvil. <b>Canales</b>: punto en el puerto, web de reservas, hoteles. <b>Relaciones</b>: atención en el punto y por mensajería, reseñas. <b>Ingresos</b>: alquiler por horas y paquetes con entradas a museos. <b>Recursos</b>: bicicletas, local, app de rutas. <b>Actividades</b>: mantenimiento, reservas, promoción. <b>Socios</b>: hoteles, consignatarias de cruceros, oficinas de turismo. <b>Costes</b>: compra y amortización de bicis, alquiler del local, sueldos, seguros.</p>'''),
        dict(t='Coherencia', enun=r'''<p>Una tienda online de productos ecológicos dice que su segmento son personas mayores de 75 años sin internet. ¿Qué falla?</p>''',
             sol=r'''<p>Falla la coherencia entre <b>segmento</b> y <b>canal</b>: el canal (tienda online) no llega a ese segmento. Habría que cambiar el canal (venta telefónica, reparto con pedido en mercados) o el segmento (hijos que compran para sus padres). Es un ejemplo de por qué el lienzo se lee completo y no bloque a bloque.</p>'''),
        dict(t='Patrón', enun=r'''<p>Identifica el patrón: una aplicación para aprender idiomas gratis con anuncios, y sin anuncios con cuota mensual.</p>''',
             sol=r'''<p>Es <b>freemium</b>: versión gratuita con publicidad (ingresos de anunciantes, que son un segundo segmento) y versión premium de pago por <b>suscripción</b>. La clave es que una parte de los usuarios gratuitos pase a pagar.</p>'''),
    ],
    test=[
        dict(q='¿Cuántos bloques tiene el lienzo Canvas?', o=[
            ('Nueve', True, 'Osterwalder y Pigneur.'),
            ('Cinco', False, 'Eso son las fuerzas de Porter.'),
            ('Cuatro', False, 'Eso son las 4 P.'),
            ('Seis', False, 'No.')]),
        dict(q='«Una granja que nos suministra la leche» va en…', o=[
            ('Socios clave', True, 'Proveedor estratégico.'),
            ('Recursos clave', False, 'No es nuestro.'),
            ('Segmentos', False, 'No es cliente.'),
            ('Canales', False, 'No.')]),
        dict(q='En una plataforma multilateral…', o=[
            ('Hay dos o más segmentos que se necesitan', True, 'Ej.: compradores y vendedores.'),
            ('Solo hay un cliente', False, 'No.'),
            ('No hay ingresos', False, 'Cobra a uno o a ambos.'),
            ('Se vende un producto físico caro', False, 'No.')]),
        dict(q='El lado izquierdo del lienzo trata de…', o=[
            ('La eficiencia: recursos, actividades, socios y costes', True, 'Lado interno.'),
            ('Los clientes', False, 'Lado derecho.'),
            ('La competencia', False, 'No aparece como bloque.'),
            ('El marketing', False, 'No.')]),
    ],
    trucos=['Derecha = cliente e ingresos; izquierda = cómo lo hacemos y cuánto cuesta.', 'Empieza siempre por segmentos y propuesta de valor.', 'Escribe ejemplos concretos del caso en cada bloque.'],
    errores=['Poner a la competencia o al dueño como «socio clave».', 'Confundir canal (cómo llega) con relación (cómo se trata).', 'Pensar que el lienzo sustituye al plan de empresa.'],
    videos=[('ZQgXyiozmYY', 'Modelo de negocio Canvas explicado paso a paso', 'Aprendiz Financiero'), ('KfvXcEBUFjs', 'Modelo Canvas explicado paso a paso con ejemplos', 'Modelo Canvas')],
    mas=r'''<p>Imprime un lienzo en blanco y rellénalo con notas adhesivas para un negocio que conozcas de tu barrio. Después cambia un bloque (por ejemplo, pasa de venta a suscripción) y observa qué otros bloques cambian.</p>''',
)
