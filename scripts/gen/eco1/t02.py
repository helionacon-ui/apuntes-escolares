from svgs import *
from ._fig import tabla


def marginal():
    um = [10, 8, 6, 4, 2, 0]
    P = Plot(380, 260, (0, 6.5), (0, 11), 40)
    P.axes([1, 2, 3, 4, 5, 6], [2, 4, 6, 8, 10], 'porciones de pizza', 'utilidad marginal')
    for k, u in enumerate(um):
        P.rect(k + .6, 0, .8, u, C2 if u >= 5 else MU, .35)
    P.seg(0.3, 5, 6.4, 5, C4, 2, '6 4')
    P.label(6.3, 5.5, 'precio = 5', C4, 12, 'end', True)
    return P.render('Utilidad marginal decreciente')


def figs():
    rows = [('Aversión a la pérdida', 'perder 10 € duele más que alegra ganarlos', C4), ('Anclaje', 'el primer precio que ves condiciona el resto', AC),
            ('Sesgo del presente', 'preferir el placer hoy aunque cueste mañana', C3), ('Efecto rebaño', 'hacer lo que hace la mayoría', C2),
            ('Coste hundido', 'seguir porque «ya he pagado»', C5), ('Exceso de confianza', 'creer que acertaremos más que la media', C6)]
    return [('Pensar en el margen', marginal(), 'Cada porción extra satisface menos. Si cada una cuesta 5 (en euros o en lo que valores), compensa comer mientras la utilidad marginal sea al menos 5: tres porciones.'),
            ('Sesgos de decisión', tabla(rows, x2=172, size=12, label='Sesgos de decisión'), 'La economía del comportamiento estudia estos atajos mentales que nos apartan de la decisión «racional».')]


T = dict(
    n=2, id='decisiones', titulo='Cómo decidimos: racionalidad, incentivos y sesgos', bloque='Las decisiones económicas', saberes=['A2', 'A1'],
    objetivo='Aplicar el análisis marginal a decisiones cotidianas, entender el papel de los incentivos y reconocer los sesgos que estudia la economía del comportamiento para tomar mejores decisiones de consumo y ahorro.',
    flash=[
        'Decisión racional: comparar beneficios y costes; seguir mientras beneficio marginal ≥ coste marginal.',
        'Utilidad marginal decreciente: cada unidad extra satisface menos que la anterior.',
        'Incentivos: premios y castigos que cambian la conducta (precios, impuestos, multas, subvenciones).',
        'Los costes hundidos (ya pagados e irrecuperables) no deben influir en la decisión.',
        'Sesgos: aversión a la pérdida, anclaje, sesgo del presente, efecto rebaño, exceso de confianza.',
    ],
    cero=[
        'Todos decidimos a diario: qué comprar, cuánto estudiar, si ahorrar.',
        'La economía clásica supone que decidimos con lógica; la realidad es más complicada.',
        'Conocer nuestros atajos mentales ayuda a no caer en trampas, también en las de la publicidad.',
    ],
    fondo=[
        ('Pensar en el margen', r'''<p>Las decisiones económicas rara vez son «todo o nada»: se decide <b>una unidad más o una menos</b>. El <b>beneficio marginal</b> es lo que aporta esa unidad extra y el <b>coste marginal</b>, lo que cuesta. La regla racional es seguir mientras el beneficio marginal sea mayor o igual que el coste marginal. Como la <b>utilidad marginal</b> suele ser <b>decreciente</b> (el primer vaso de agua con sed vale mucho, el quinto casi nada), llega un punto en que no compensa seguir. Lo mismo vale para estudiar una hora más, trabajar un turno extra o producir una unidad más en una empresa.</p>'''),
        ('Incentivos', r'''<p>Un <b>incentivo</b> es cualquier cosa que cambia los beneficios o los costes de una decisión y, por tanto, la conducta. Los precios son el incentivo más poderoso: si sube la gasolina, se usa más el transporte público. El sector público usa incentivos a propósito: impuestos sobre el tabaco, deducciones por instalar placas solares, multas, becas. A veces tienen <b>efectos no deseados</b>: si se paga por cada rata cazada, alguien puede ponerse a criar ratas. Por eso al diseñar una medida hay que preguntarse cómo reaccionará la gente.</p>'''),
        ('Economía del comportamiento', r'''<p>Investigadores como Daniel Kahneman, Amos Tversky y Richard Thaler mostraron que las personas usan <b>atajos mentales</b> que llevan a errores sistemáticos. La <b>aversión a la pérdida</b> hace que una pérdida pese más que una ganancia igual. El <b>anclaje</b> nos hace juzgar un precio según el primero que vimos («antes 80 €, ahora 49 €»). El <b>sesgo del presente</b> nos lleva a preferir la recompensa inmediata y dejar el ahorro o el estudio para mañana. El <b>efecto rebaño</b> hace que sigamos a la mayoría (modas, burbujas). La falacia del <b>coste hundido</b> nos hace seguir con algo malo solo porque ya lo pagamos.</p>
<div class="box trap"><b>Cuidado</b> Si ya pagaste una entrada no reembolsable y el día del concierto estás enfermo, ese dinero está perdido vayas o no. Decide solo con lo que pasa a partir de ahora.</div>'''),
        ('Pequeños empujones', r'''<p>Thaler y Sunstein propusieron los <b>nudges</b> («empujones»): cambios en cómo se presentan las opciones que orientan la decisión sin prohibir nada, como poner la fruta a la altura de los ojos en el comedor o hacer que el plan de ahorro sea la opción por defecto. Las empresas también los usan, y no siempre a favor del consumidor: suscripciones que se renuevan solas, cuentas atrás falsas, «solo quedan 2». Reconocerlos es parte de la educación económica: antes de comprar, pregúntate si lo necesitas, cuánto cuesta de verdad y qué otra cosa podrías hacer con ese dinero.</p>'''),
    ],
    reel='eco1-t2-decisiones', sim=('sesgos', 'Detecta el sesgo', 'Lee situaciones cotidianas y decide qué sesgo o qué principio económico está en juego.'),
    ejemplos=[
        dict(t='Análisis marginal', enun=r'''<p>Una academia de Murcia ofrece clases a 12 € la hora. Para Pablo, la mejora en la nota vale (en euros) 30 la primera hora, 20 la segunda, 14 la tercera, 9 la cuarta. ¿Cuántas horas le compensan?</p>''',
             sol=r'''<p>Compara cada hora con su coste de 12 €: 30 ≥ 12, 20 ≥ 12, 14 ≥ 12, pero 9 &lt; 12. Le compensan <b>3 horas</b>. Beneficio neto = (30 + 20 + 14) − 36 = <b>28 €</b>.</p>'''),
        dict(t='Coste hundido', enun=r'''<p>Un club cobra 300 € al año, ya pagados. Te das cuenta de que no te gusta. Te ofrecen otra actividad que te gusta más por 20 € al mes. ¿Qué haces?</p>''',
             sol=r'''<p>Los 300 € son un <b>coste hundido</b>: no los recuperas hagas lo que hagas. La decisión depende solo del futuro: si la nueva actividad te aporta más de 20 € al mes en satisfacción frente a seguir en el club (que ahora te sale «gratis»), cámbiate. Seguir «porque ya he pagado» es el error.</p>'''),
        dict(t='Incentivo inesperado', enun=r'''<p>Un ayuntamiento quiere reducir la basura y cobra por cada bolsa de basura entregada. ¿Qué efectos puede tener?</p>''',
             sol=r'''<p>Efecto buscado: la gente <b>reduce y recicla más</b> para pagar menos. Efectos no deseados posibles: bolsas más llenas, <b>vertidos ilegales</b> en el campo o en contenedores de otros pueblos. Habría que acompañarlo de vigilancia y facilidades para reciclar.</p>'''),
    ],
    test=[
        dict(q='La regla racional es seguir consumiendo mientras…', o=[
            ('El beneficio marginal sea mayor o igual que el coste marginal', True, 'Análisis marginal.'),
            ('Quede dinero', False, 'No.'),
            ('La utilidad total crezca', False, 'Hay que compararla con el coste.'),
            ('Lo hagan los demás', False, 'Eso es efecto rebaño.')]),
        dict(q='«Antes 120 €, ahora 59 €» aprovecha sobre todo el sesgo de…', o=[
            ('Anclaje', True, 'El 120 sirve de referencia.'),
            ('Coste hundido', False, 'No.'),
            ('Aversión al riesgo', False, 'No.'),
            ('Sesgo del presente', False, 'No.')]),
        dict(q='Un coste hundido…', o=[
            ('No debe influir en la decisión', True, 'Ya no se puede recuperar.'),
            ('Es el más importante', False, 'Al revés.'),
            ('Es un coste de oportunidad', False, 'No: ya no hay alternativa que lo evite.'),
            ('Se recupera si se continúa', False, 'No.')]),
        dict(q='Una deducción fiscal por instalar placas solares es…', o=[
            ('Un incentivo', True, 'Reduce el coste de la decisión.'),
            ('Un sesgo', False, 'No.'),
            ('Un coste hundido', False, 'No.'),
            ('Un fallo de mercado', False, 'Intenta corregir uno.')]),
    ],
    trucos=['Hazte la pregunta marginal: ¿y una más?', 'Ante una oferta, ignora el precio «antes» y pregúntate si pagarías el de ahora.', 'Dormir la decisión una noche reduce el sesgo del presente.'],
    errores=['Decidir por lo que ya se ha gastado.', 'Confundir utilidad total con utilidad marginal.', 'Pensar que los sesgos solo afectan a «los demás».'],
    videos=[('NZ3GAD_QTVk', 'El coste de oportunidad', 'ECONOSUBLIME')],
    mas=r'''<p>Durante una semana, apunta cada compra impulsiva que hagas o que estés a punto de hacer y la técnica que la provocó (oferta, cuenta atrás, «lo tiene todo el mundo»). Al final, suma lo que habrías ahorrado.</p>''',
)
