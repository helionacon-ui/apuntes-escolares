from svgs import *
from ._fig import tabla


def externalidad():
    P = Plot(400, 280, (0, 70), (0, 80), 40)
    P.axes([10, 20, 30, 40, 50, 60], [20, 40, 60, 80], 'cantidad', 'precio')
    P.curve(lambda q: 70 - q, 0, 70, AC, 3)
    P.curve(lambda q: 10 + q, 0, 65, C4, 3)
    P.curve(lambda q: 30 + q, 0, 48, C5, 3, dash='6 4')
    P.dot(30, 40, C4, 5, 'mercado (30, 40)', 8, 14)
    P.dot(20, 50, C6, 6, 'óptimo (20, 50)', -8, -10, 'end')
    P.label(68, 6, 'D', AC, 13, 'end', True).label(64, 70, 'CMg privado', C4, 12, 'end', True).label(47, 79, 'CMg social', C5, 12, 'end', True)
    return P.render('Externalidad negativa')


def figs():
    rows = [('Competencia perfecta', 'muchas empresas, producto igual, libre entrada: precio dado', C6), ('Competencia monopolística', 'muchas empresas, productos diferenciados: bares, peluquerías', C2),
            ('Oligopolio', 'pocas empresas grandes: telefonía, energía', C3), ('Monopolio', 'una sola empresa: fija el precio, menos cantidad', C4),
            ('Externalidades', 'efectos sobre terceros que no se pagan', C5), ('Bienes públicos', 'no excluibles y no rivales: alumbrado, defensa', AC)]
    return [('Estructuras y fallos de mercado', tabla(rows, x2=190, size=11.5, label='Estructuras y fallos de mercado'), 'Cuanto menos competencia, más poder tiene la empresa para fijar precios por encima del coste.'),
            ('Externalidad negativa', externalidad(), 'Si cada unidad causa 20 € de daño que nadie paga, el mercado produce 30 en vez de 20. Un impuesto de 20 por unidad corrige el exceso.')]


T = dict(
    n=6, id='fallos', titulo='Competencia, monopolio y fallos del mercado', bloque='La realidad económica', saberes=['B3'],
    objetivo='Comparar las estructuras de mercado según el número de empresas y el tipo de producto, explicar por qué el poder de mercado perjudica al consumidor y analizar los fallos de mercado (externalidades, bienes públicos, información asimétrica) y cómo puede corregirlos el sector público.',
    flash=[
        'Competencia perfecta: muchas empresas, producto homogéneo, información y libre entrada: precio = coste marginal.',
        'Monopolio: una empresa; produce menos y más caro que en competencia.',
        'Oligopolio: pocas empresas que se vigilan; riesgo de acuerdos de precios (cártel, prohibido).',
        'Externalidad: efecto sobre terceros sin precio. Negativa → se produce de más; positiva → de menos.',
        'Bien público: no excluible y no rival; el mercado no lo ofrece por el «polizón».',
    ],
    cero=[
        'No todos los mercados son iguales: no es lo mismo comprar tomates en un mercado que contratar internet.',
        'Cuando hay pocas empresas, pueden subir los precios.',
        'A veces el mercado funciona mal por sí solo, por ejemplo cuando una fábrica contamina un río.',
    ],
    fondo=[
        ('Estructuras de mercado', r'''<p>En <b>competencia perfecta</b> hay muchas empresas pequeñas que venden un producto idéntico, con información completa y libertad para entrar y salir: ninguna puede influir en el precio, que tiende al coste. Es un modelo ideal, al que se parecen algunos mercados agrarios al por mayor. En la <b>competencia monopolística</b> hay muchas empresas con productos <b>diferenciados</b> (marca, ubicación, calidad): bares, peluquerías, ropa. El <b>oligopolio</b> tiene pocas empresas grandes, con barreras de entrada (telefonía, carburantes, electricidad); se vigilan entre sí y pueden caer en la tentación de pactar precios. En el <b>monopolio</b> hay una sola empresa sin sustitutos cercanos: fija el precio y produce menos de lo que sería eficiente.</p>'''),
        ('Defensa de la competencia', r'''<p>Los acuerdos para fijar precios o repartirse clientes (<b>cárteles</b>) y el abuso de posición dominante están prohibidos. En España vigila la Comisión Nacional de los Mercados y la Competencia (CNMC), y en la Unión Europea, la Comisión Europea, que pueden imponer multas y revisar fusiones. Algunos monopolios son <b>naturales</b>: cuando una sola red es más eficiente que varias (agua, vías de tren, redes eléctricas), y entonces se regulan sus precios o el acceso a la red.</p>'''),
        ('Fallos del mercado', r'''<p>Una <b>externalidad</b> es un efecto de una actividad sobre terceros que no se refleja en el precio. Las <b>negativas</b> (contaminación, ruido, el exceso de nitratos que llega al Mar Menor desde distintas fuentes) hacen que se produzca más de lo socialmente deseable, porque quien la causa no paga todo el coste. Las <b>positivas</b> (vacunas, investigación, educación) hacen que se produzca menos de lo deseable. Los <b>bienes públicos</b> (alumbrado de una calle, defensa, un faro) son no excluibles (no se puede impedir que alguien los use) y no rivales (que uno los use no impide a otro): como cada cual espera que pague otro (problema del <b>polizón</b>), el mercado no los ofrece. Otros fallos: la <b>información asimétrica</b> (quien vende un coche usado sabe más que quien lo compra), el poder de mercado y la inestabilidad (crisis).</p>
<div class="box trap"><b>Cuidado</b> Un bien público no es «cualquier cosa que paga el Estado»: la sanidad o la educación públicas son excluibles; las provee el Estado por equidad, no porque el mercado no pueda.</div>'''),
        ('Cómo se corrigen', r'''<p>El sector público puede <b>regular</b> (límites de emisiones, normas de seguridad, prohibiciones), poner <b>impuestos</b> sobre las externalidades negativas para que quien contamina pague el daño (impuesto pigouviano, derechos de emisión de CO₂), dar <b>subvenciones</b> a las positivas (becas, ayudas a la investigación), <b>producir directamente</b> los bienes públicos y obligar a dar <b>información</b> (etiquetado, garantías). Pero el sector público también puede fallar: falta de información, presiones de grupos de interés o decisiones a corto plazo.</p>'''),
    ],
    reel='eco1-t6-fallos', sim=('externalidad', 'Externalidad e impuesto corrector', 'Ajusta el daño que causa cada unidad producida y el impuesto: compara la cantidad del mercado con la socialmente óptima y la recaudación.'),
    ejemplos=[
        dict(t='Clasificar mercados', enun=r'''<p>Clasifica: a) lonja de pescado con muchos barcos y compradores; b) la única red de agua de una ciudad; c) tres grandes operadoras de telefonía; d) las pizzerías de un barrio.</p>''',
             sol=r'''<p>a) Cercano a <b>competencia perfecta</b>. b) <b>Monopolio natural</b> (regulado). c) <b>Oligopolio</b>. d) <b>Competencia monopolística</b>: muchas, pero cada una con su producto y su sitio.</p>'''),
        dict(t='Externalidad', enun=r'''<p>Demanda p = 70 − q; coste marginal privado p = 10 + q; cada unidad causa un daño de 20 €. Halla el equilibrio de mercado, el óptimo social y el impuesto corrector.</p>''',
             sol=r'''<p>Mercado: 70 − q = 10 + q → <b>q = 30, p = 40</b>. Coste social: 30 + q. Óptimo: 70 − q = 30 + q → <b>q = 20, p = 50</b>. Un impuesto de <b>20 € por unidad</b> hace que la empresa tenga en cuenta el daño; recauda 20 · 20 = 400 €.</p>'''),
        dict(t='¿Bien público?', enun=r'''<p>¿Son bienes públicos: a) una autopista de peaje; b) los fuegos artificiales de las fiestas de Cartagena vistos desde el puerto; c) un comedor escolar?</p>''',
             sol=r'''<p>a) No: es <b>excluible</b> (peaje) y, en atascos, rival. b) Sí, prácticamente: no se puede impedir que se vean y verlos no impide que otros los vean → <b>bien público</b>, por eso los paga el ayuntamiento. c) No: excluible y rival; es un servicio público, no un bien público.</p>'''),
    ],
    test=[
        dict(q='Un monopolio, comparado con la competencia perfecta,…', o=[
            ('Produce menos y a mayor precio', True, 'Aprovecha su poder de mercado.'),
            ('Produce más y más barato', False, 'Al revés.'),
            ('Produce lo mismo', False, 'No.'),
            ('No puede fijar el precio', False, 'Sí puede.')]),
        dict(q='La contaminación de una fábrica es un ejemplo de…', o=[
            ('Externalidad negativa', True, 'Afecta a terceros sin compensarlos.'),
            ('Bien público', False, 'No.'),
            ('Externalidad positiva', False, 'Es un daño.'),
            ('Monopolio', False, 'No.')]),
        dict(q='Un bien público es…', o=[
            ('No excluible y no rival', True, 'Como el alumbrado de una calle.'),
            ('Cualquier bien que paga el Estado', False, 'No basta.'),
            ('Excluible y rival', False, 'Eso es un bien privado.'),
            ('Un bien gratis', False, 'Alguien lo paga.')]),
        dict(q='Que varias empresas pacten precios se llama…', o=[
            ('Cártel, y está prohibido', True, 'La CNMC lo sanciona.'),
            ('Competencia perfecta', False, 'No.'),
            ('Externalidad', False, 'No.'),
            ('Monopolio natural', False, 'No.')]),
    ],
    trucos=['Pregunta clave para clasificar un mercado: ¿cuántas empresas y producto igual o distinto?', 'Externalidad negativa → el mercado produce de más; positiva → de menos.', 'Para bienes públicos, comprueba las dos condiciones: excluible y rival.'],
    errores=['Llamar bien público a todo servicio público.', 'Pensar que el oligopolio es ilegal: lo ilegal es pactar.', 'Olvidar que el impuesto corrector debe igualar el daño marginal.'],
    videos=[('T2VQmGHOz3M', 'Fallos del mercado: bienes públicos y externalidades', 'Profe de Economía')],
    mas=r'''<p>Busca en la web de la <a href="https://www.cnmc.es/" rel="noopener" target="_blank">CNMC</a> una sanción reciente a un cártel y resume qué empresas pactaron, qué y cuánto pagaron de multa.</p>''',
)
