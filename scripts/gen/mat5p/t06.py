from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for k in range(100):
        f, c = divmod(k, 10)
        b += f'<rect x="{10 + c * 20}" y="{10 + f * 20}" width="18" height="18" rx="2" fill="{C4 if k < 25 else LN}" opacity="{.7 if k < 25 else .4}"/>'
    b += txt(225, 60, '25 de 100', C4, 18, 'start', True) + txt(225, 90, '= 25 %', C4, 18, 'start', True) + txt(225, 120, '= 1/4', MU, 16, 'start') + txt(225, 150, '= 0,25', MU, 16, 'start')
    f1 = svg(330, 215, b, 'El 25 por ciento')
    rows = [('50 %', 'la mitad: divide entre 2', AC), ('25 %', 'la cuarta parte: divide entre 4', C2), ('10 %', 'divide entre 10', C3), ('75 %', 'tres cuartas partes', C4), ('p %', 'cantidad × p : 100', C5)]
    f2 = tabla(rows, x2=80, size=14, label='Porcentajes rápidos')
    return [('Por cada cien', f1, '25 % quiere decir 25 de cada 100. Es lo mismo que 1/4 o que 0,25.'),
            ('Atajos para calcular', f2, 'El 10 % de 80 € es 8 €; el 20 % es el doble, 16 €.')]


T = dict(
    n=6, id='porcentajes', titulo='Porcentajes y proporcionalidad', bloque='Números', saberes=['A5', 'F2'],
    objetivo='Calcular porcentajes de una cantidad, aplicar descuentos y aumentos, resolver problemas de proporcionalidad directa con la regla de tres y usar escalas en planos y mapas.',
    flash=[
        'p % de una cantidad = cantidad × p : 100.',
        'Descuento: precio − descuento.',
        'Proporcionalidad directa: si una cantidad se duplica, la otra también.',
        'Regla de tres: busca primero cuánto vale una unidad.',
        'Escala 1:100: 1 cm del plano son 100 cm reales.',
    ],
    cero=[
        'En las rebajas ves carteles de «−30 %».',
        'Si 1 entrada cuesta 4 €, 5 entradas cuestan 20 €: es proporcional.',
        'Los planos de una casa están a escala.',
    ],
    fondo=[
        ('Qué es un porcentaje', r'''<p>Un <b>porcentaje</b> indica cuántas partes de cada 100. El 40 % de los alumnos significa 40 de cada 100.</p>
<p>Para calcularlo: el 15 % de 60 es 60 × 15 : 100 = <b>9</b>.</p>
<div class="box key"><b>Idea clave</b> 50 % = 1/2, 25 % = 1/4, 10 % = 1/10, 100 % = todo.</div>'''),
        ('Descuentos y aumentos', r'''<p>Unas zapatillas de 50 € tienen un 20 % de descuento. El descuento es 50 × 20 : 100 = 10 €. Pagas 50 − 10 = <b>40 €</b>.</p>
<p>Si un precio sube un 10 %, calcula el 10 % y súmalo: 30 € + 3 € = 33 €.</p>'''),
        ('Proporcionalidad y regla de tres', r'''<p>Dos cantidades son <b>directamente proporcionales</b> si al multiplicar una por un número, la otra se multiplica por el mismo número.</p>
<p>Si 3 kg de naranjas cuestan 4,50 €, ¿cuánto cuestan 5 kg? Primero, 1 kg: 4,50 : 3 = 1,50 €. Después, 5 kg: 5 × 1,50 = <b>7,50 €</b>. Este método se llama <b>reducción a la unidad</b>.</p>
<div class="box trap"><b>Cuidado</b> No todo es proporcional: si un pintor tarda 2 horas, dos pintores no tardan 4.</div>'''),
        ('Escalas', r'''<p>Una <b>escala</b> dice cuántas veces se ha reducido la realidad. En un plano 1:200, 3 cm son 3 × 200 = 600 cm = <b>6 m</b>.</p>
<p>Trabajar en equipo en un proyecto, como medir el patio y dibujarlo a escala, ayuda a repartir tareas y escuchar ideas.</p>'''),
    ],
    reel='m5p-t6-porcentajes', sim=('descuento', 'Calcula el descuento', 'Elige un precio y un porcentaje de descuento. La cuadrícula de 100 muestra qué parte del precio te ahorras.'),
    ejemplos=[
        dict(t='Porcentaje', enun='En el colegio hay 300 alumnos y el 30 % lleva gafas. ¿Cuántos son?',
             sol='<p>300 × 30 : 100.</p><p class="sol-ok">90 alumnos.</p>'),
        dict(t='Descuento', enun='Una mochila cuesta 40 € y tiene un 25 % de descuento. ¿Cuánto pagas?',
             sol='<p>25 % de 40 = 40 : 4 = 10 €. 40 − 10.</p><p class="sol-ok">30 €.</p>'),
        dict(t='Regla de tres', enun='Para hacer 4 tortillas se usan 12 huevos. ¿Cuántos huevos hacen falta para 7 tortillas?',
             sol='<p>1 tortilla: 12 : 4 = 3 huevos. 7 × 3.</p><p class="sol-ok">21 huevos.</p>'),
    ],
    test=[
        dict(q='El 10 % de 250 es…', o=[
            ('25', True, '250 : 10.'),
            ('2,5', False, 'Eso es el 1 %.'),
            ('10', False, 'No.'),
            ('240', False, 'Eso sería restar 10.')]),
        dict(q='Un juego de 60 € con un 50 % de descuento cuesta…', o=[
            ('30 €', True, 'La mitad.'),
            ('10 €', False, 'No.'),
            ('50 €', False, 'Has restado 10.'),
            ('55 €', False, 'No.')]),
        dict(q='Si 2 cuadernos cuestan 3 €, 6 cuadernos cuestan…', o=[
            ('9 €', True, 'El triple de cuadernos, el triple de dinero.'),
            ('6 €', False, 'No.'),
            ('18 €', False, 'Has multiplicado por 6.'),
            ('12 €', False, 'No.')]),
        dict(q='En un plano 1:100, 5 cm son…', o=[
            ('5 m', True, '500 cm = 5 m.'),
            ('50 cm', False, 'Multiplica por 100.'),
            ('500 m', False, 'Revisa las unidades.'),
            ('105 cm', False, 'No se suma.')]),
    ],
    trucos=['Para el 10 %, quita una cifra (o mueve la coma un lugar a la izquierda).', 'El 5 % es la mitad del 10 %.', 'Calcula primero cuánto vale una unidad.'],
    errores=['Restar el número del porcentaje al precio (60 − 50 en vez de la mitad).', 'Usar la regla de tres en problemas que no son proporcionales.', 'Olvidar pasar las unidades en las escalas.'],
    videos=[('qsZs4ZvUS-M', 'Problemas de proporcionalidad directa e inversa', 'Matemáticas para secu')],
    mas=r'''<p>Busca un folleto de ofertas y comprueba si «3 × 2» sale más barato que un 30 % de descuento. En ESO verás la proporcionalidad inversa y los porcentajes encadenados.</p>''',
)
