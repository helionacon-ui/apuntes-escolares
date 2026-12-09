from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 470, 240
    b = arrow_defs()
    b += f'<rect x="10" y="20" width="200" height="200" rx="6" fill="{AC}" opacity=".08" stroke="{AC}"/>' + txt(110, 14, 'Mapa de valor', AC, 12, 'middle', True)
    b += caja(20, 30, 180, 58, 'Productos y servicios', ['lo que ofrecemos'], AC, 10.5, .06)
    b += caja(20, 94, 180, 58, 'Aliviadores', ['quitan frustraciones'], AC, 10.5, .06)
    b += caja(20, 158, 180, 56, 'Creadores de alegrías', ['dan beneficios'], AC, 10.5, .06)
    b += f'<circle cx="360" cy="120" r="100" fill="{C6}" opacity=".08" stroke="{C6}"/>' + txt(360, 14, 'Perfil del cliente', C6, 12, 'middle', True)
    b += txt(360, 62, 'Trabajos', C6, 12, 'middle', True) + txt(360, 78, 'qué intenta hacer', FG, 10, 'middle')
    b += txt(360, 120, 'Frustraciones', C5, 12, 'middle', True) + txt(360, 136, 'qué le molesta', FG, 10, 'middle')
    b += txt(360, 172, 'Alegrías', C4, 12, 'middle', True) + txt(360, 188, 'qué desea', FG, 10, 'middle')
    b += line(212, 120, 256, 120, MU, 2, None, True) + txt(234, 110, 'encaje', MU, 10, 'middle')
    f1 = svg(W, H, b, 'Lienzo de propuesta de valor')
    rows = [('Geográfico', 'barrio, ciudad, región, país', AC), ('Demográfico', 'edad, sexo, renta, estudios', C3), ('Psicográfico', 'estilo de vida, valores', C4),
            ('Conductual', 'frecuencia, fidelidad, beneficio buscado', C5)]
    f2 = tabla(rows, x2=135, size=12, label='Criterios de segmentación')
    return [('El lienzo de propuesta de valor', f1, 'Hay encaje cuando los aliviadores y creadores responden a las frustraciones y alegrías más importantes del cliente.'),
            ('Criterios de segmentación', f2, 'Un segmento útil es medible, accesible, suficientemente grande y distinto de los demás.')]


T = dict(
    n=6, id='valor', titulo='Propuesta de valor, cliente y mercado', bloque='Innovación y modelos de negocio', saberes=['B3'],
    objetivo='Diseñar una propuesta de valor con el lienzo de propuesta de valor, segmentar un mercado, estimar su tamaño y elegir técnicas de investigación de mercados para validar la idea.',
    flash=[
        'Lienzo de propuesta de valor: perfil del cliente (trabajos, frustraciones, alegrías) frente a mapa de valor (productos, aliviadores, creadores de alegrías).',
        'Mercado: conjunto de compradores actuales y potenciales. Cuota de mercado = ventas de la empresa / ventas totales del mercado × 100.',
        'Segmentar: dividir el mercado en grupos homogéneos por criterios geográficos, demográficos, psicográficos y conductuales.',
        'Estrategias: indiferenciada (igual para todos), diferenciada (oferta para cada segmento) y concentrada (un segmento).',
        'Investigación de mercados: fuentes secundarias (datos ya publicados) y primarias (encuestas, entrevistas, observación, experimentos).',
    ],
    cero=[
        'Los clientes no compran productos: compran soluciones a sus problemas.',
        'No hay un producto para todo el mundo; por eso se divide el mercado en grupos.',
        'Antes de invertir, hay que preguntar y observar a los clientes de verdad.',
    ],
    fondo=[
        ('La propuesta de valor', r'''<p>La <b>propuesta de valor</b> es la razón por la que un cliente elige una empresa y no otra. El <b>lienzo de propuesta de valor</b> (Osterwalder y otros, 2014) amplía ese bloque del Canvas. A la derecha, el <b>perfil del cliente</b>: los <b>trabajos</b> que intenta hacer (funcionales, sociales, emocionales), sus <b>frustraciones</b> (lo que le molesta, riesgos, obstáculos) y sus <b>alegrías</b> (resultados y beneficios que desea). A la izquierda, el <b>mapa de valor</b>: los <b>productos y servicios</b>, los <b>aliviadores de frustraciones</b> y los <b>creadores de alegrías</b>. Hay <b>encaje</b> cuando la oferta responde a lo más importante para el cliente. Se valida observando y entrevistando a clientes reales.</p>'''),
        ('Mercado y cuota', r'''<p>El <b>mercado</b> es el conjunto de compradores reales y potenciales de un producto. Se distingue el mercado <b>actual</b> (los que ya compran) y el <b>potencial</b> (los que podrían comprar). El <b>tamaño</b> se estima multiplicando el número de clientes potenciales por la frecuencia de compra y por el precio. La <b>cuota de mercado</b> es el porcentaje de las ventas totales que corresponde a la empresa. Los mercados se clasifican también por la competencia (competencia perfecta, monopolio, oligopolio, competencia monopolística) y por el tipo de comprador (de consumo o industrial).</p>'''),
        ('Segmentación', r'''<p><b>Segmentar</b> es dividir el mercado en grupos de clientes con necesidades y comportamientos parecidos. Criterios: <b>geográficos</b>, <b>demográficos</b> y socioeconómicos, <b>psicográficos</b> (personalidad, estilo de vida, valores) y <b>conductuales</b> (frecuencia de uso, fidelidad, beneficio buscado). Un segmento útil debe ser <b>medible</b>, <b>accesible</b>, <b>rentable</b> (suficientemente grande) y <b>diferenciado</b>. Estrategias: <b>indiferenciada</b> (un solo marketing para todo el mercado), <b>diferenciada</b> (un marketing para cada segmento) y <b>concentrada</b> (centrarse en uno o pocos segmentos, típica de las pymes). Después se decide el <b>posicionamiento</b>: el lugar que queremos ocupar en la mente del cliente frente a la competencia.</p>'''),
        ('Investigación de mercados', r'''<p>Sigue unas fases: definir el problema, diseñar la investigación, obtener la información, analizarla y presentar conclusiones. Las <b>fuentes secundarias</b> son datos que ya existen (INE, CREM, informes sectoriales, datos internos de ventas); son baratas y rápidas. Las <b>primarias</b> se obtienen para la ocasión: <b>encuesta</b> (cuantitativa, sobre una muestra), <b>entrevista</b> en profundidad y <b>grupo de discusión</b> (cualitativas), <b>observación</b> y <b>experimentación</b> (pruebas A/B en una web). En el emprendimiento se combinan con la validación del Lean Startup.</p>
<div class="box trap"><b>Cuidado</b> Una encuesta a tus amigos no es una muestra representativa del mercado.</div>'''),
    ],
    reel='e-t6-valor', sim=('mercado', 'Calcula el tamaño de tu mercado', 'Elige población, porcentaje de clientes potenciales, frecuencia de compra y precio: el simulador estima el mercado en euros y tu cuota si vendes una cantidad dada.'),
    ejemplos=[
        dict(t='Cuota', enun=r'''<p>En Murcia, las academias de idiomas facturan en total 4 000 000 € al año. Una academia factura 320 000 €. ¿Cuál es su cuota? Si el mercado crece un 10 % y ella mantiene la cuota, ¿cuánto factura?</p>''',
             sol=r'''<p>Cuota = 320 000 / 4 000 000 × 100 = <b>8 %</b>. Mercado nuevo = 4 400 000 €; facturación = 0,08 × 4 400 000 = <b>352 000 €</b>.</p>'''),
        dict(t='Tamaño', enun=r'''<p>Una empresa quiere vender fiambreras reutilizables a estudiantes universitarios de Murcia. Supón 40 000 estudiantes, de los que un 15 % estaría interesado, que compran una fiambrera al año a 12 €. Estima el mercado potencial.</p>''',
             sol=r'''<p>Clientes potenciales = 40 000 × 0,15 = 6 000. Mercado = 6 000 × 1 × 12 = <b>72 000 € al año</b>. Es una estimación: los porcentajes deben validarse con una encuesta o una prueba de venta.</p>'''),
        dict(t='Propuesta de valor', enun=r'''<p>Completa el perfil del cliente y el mapa de valor de un servicio de comida casera a domicilio para personas mayores que viven solas.</p>''',
             sol=r'''<p><b>Trabajos</b>: comer bien cada día, mantener su autonomía. <b>Frustraciones</b>: cocinar cansa, dietas especiales, soledad. <b>Alegrías</b>: comida como la de casa, alguien que pregunta cómo están. <b>Productos</b>: menú diario a domicilio. <b>Aliviadores</b>: menús adaptados (sin sal, triturados), entrega a la misma hora. <b>Creadores de alegrías</b>: recetas tradicionales murcianas, repartidor que conversa unos minutos y avisa a la familia si algo va mal.</p>'''),
    ],
    test=[
        dict(q='Las «frustraciones» del lienzo de propuesta de valor pertenecen al…', o=[
            ('Perfil del cliente', True, 'Lo que le molesta.'),
            ('Mapa de valor', False, 'Ahí están los aliviadores.'),
            ('Canvas de costes', False, 'No existe.'),
            ('DAFO', False, 'No.')]),
        dict(q='Segmentar por estilo de vida es un criterio…', o=[
            ('Psicográfico', True, 'Valores, personalidad.'),
            ('Demográfico', False, 'Edad, sexo, renta.'),
            ('Geográfico', False, 'Lugar.'),
            ('Conductual', False, 'Uso, fidelidad.')]),
        dict(q='Una pyme que se dirige solo a deportistas veganos sigue una estrategia…', o=[
            ('Concentrada', True, 'Un segmento.'),
            ('Indiferenciada', False, 'Todo el mercado igual.'),
            ('Diferenciada', False, 'Varios segmentos.'),
            ('De costes', False, 'No.')]),
        dict(q='Los datos del INE son una fuente…', o=[
            ('Secundaria', True, 'Ya existen.'),
            ('Primaria', False, 'Las primarias se crean para la investigación.'),
            ('Cualitativa', False, 'No.'),
            ('Experimental', False, 'No.')]),
    ],
    trucos=['Cuota = mis ventas / ventas del mercado × 100.', 'Tamaño de mercado = clientes × frecuencia × precio.', 'Frustraciones ↔ aliviadores; alegrías ↔ creadores de alegrías: van por parejas.'],
    errores=['Confundir segmentar con posicionar: segmentar es elegir a quién; posicionar, cómo quiero que me vean.', 'Hacer la cuota con unidades en un dato y euros en otro.', 'Decir que la encuesta es cualitativa.'],
    videos=[('42f-Y8pylAQ', 'Value Proposition Canvas: qué es y cómo usarlo', 'Mejorar La Productividad')],
    mas=r'''<p>El <a href="https://econet.carm.es/" rel="noopener" target="_blank">Centro Regional de Estadística de Murcia (CREM)</a> publica datos de población por municipios y edades: úsalos para estimar el mercado de una idea de negocio en tu municipio.</p>''',
)
