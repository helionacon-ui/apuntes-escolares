from svgs import *
from ._fig import rejilla, tabla


def figs():
    filas = [('Grava', ['la renta, el patrimonio', 'el consumo']), ('Ejemplos', ['IRPF, sociedades', 'IVA, especiales']), ('Quién paga', ['según lo que ganas', 'igual al comprar']),
             ('Progresivo', ['sí (IRPF)', 'no'])]
    f1 = rejilla(['Directos', 'Indirectos'], filas, w0=100, cw=160, rh=28, size=11.5, label='Tipos de impuestos')
    rows = [('Sanidad', 'hospitales y centros de salud', C4), ('Educación', 'colegios, institutos, becas', AC), ('Pensiones', 'jubilación, viudedad', C2),
            ('Desempleo', 'prestación por paro', C5), ('Infraestructuras', 'carreteras, trenes, puertos', MU), ('Dependencia', 'ayuda a personas mayores', C6)]
    f2 = tabla(rows, x2=120, size=12.5, label='En qué se gasta')
    return [('Ingresos públicos', f1, 'Los impuestos financian los servicios públicos.'),
            ('Gasto público', f2, 'El Estado del bienestar garantiza servicios básicos para todos.')]


T = dict(
    n=7, id='sector-publico', titulo='El sector público y los impuestos', bloque='Conocimiento económico', saberes=['B4'],
    objetivo='Explicar las funciones del sector público, distinguir impuestos directos e indirectos y progresivos, describir los principales gastos del Estado del bienestar y valorar el cumplimiento fiscal.',
    flash=[
        'Sector público: Estado, comunidades autónomas y ayuntamientos.',
        'Ingresos: impuestos (directos e indirectos), tasas y cotizaciones sociales.',
        'Impuesto progresivo: paga un porcentaje mayor quien más gana (IRPF).',
        'Gasto: sanidad, educación, pensiones, desempleo, infraestructuras.',
        'Fraude fiscal: perjudica a todos porque reduce los servicios.',
    ],
    cero=[
        'Los hospitales y los institutos públicos se pagan con impuestos.',
        'Hay impuestos al ganar dinero y al comprar cosas.',
        'Pagar impuestos es una obligación y una forma de colaborar.',
    ],
    fondo=[
        ('Funciones del sector público', r'''<p>El <b>sector público</b> (Estado, Región de Murcia, ayuntamientos) presta servicios que el mercado no ofrecería a todos, redistribuye la renta, regula la economía y corrige fallos del mercado como la contaminación. Sus cuentas se recogen en los <b>presupuestos</b> anuales.</p>'''),
        ('Los impuestos', r'''<p>Los <b>directos</b> gravan la renta o el patrimonio (IRPF, impuesto de sociedades); los <b>indirectos</b>, el consumo (IVA, impuestos sobre carburantes). El IRPF es <b>progresivo</b>: se aplica un tipo mayor a los tramos de renta más altos. El IVA general es del 21 %, con tipos reducidos para algunos productos. También hay <b>tasas</b> (por un servicio concreto, como la recogida de basura) y <b>cotizaciones</b> a la Seguridad Social.</p>'''),
        ('Estado del bienestar', r'''<p>Con lo recaudado se financian la sanidad y la educación públicas, las pensiones, las prestaciones por desempleo, la atención a la dependencia y las infraestructuras. El <b>fraude fiscal</b> y la economía sumergida (trabajar o vender sin declarar) reducen los recursos de todos y dejan sin protección a quien trabaja sin contrato.</p>
<div class="box trap"><b>Cuidado</b> Un impuesto progresivo no hace que ganar más reduzca tu sueldo neto: el tipo alto solo se aplica a la parte de renta de ese tramo.</div>'''),
    ],
    reel='ee4-t7-impuestos', sim=('impuesto', 'Impuesto progresivo por tramos', 'Cambia la renta y los tipos de unos tramos inventados: calcula el impuesto, el tipo medio y el marginal, y compáralo con un impuesto proporcional.'),
    ejemplos=[
        dict(t='IVA', enun='Una sudadera cuesta 40 € sin IVA. ¿Cuánto pagas con el 21 %?',
             sol='<p>40 · 1,21 = 48,40 €.</p><p class="sol-ok">48,40 €.</p>'),
        dict(t='Clasificar', enun='Clasifica: IVA, IRPF, tasa por renovar el DNI.',
             sol='<p>IVA: indirecto. IRPF: directo y progresivo. DNI: tasa (pago por un servicio concreto).</p><p class="sol-ok">Indirecto, directo, tasa.</p>'),
        dict(t='Tramos', enun='Con tramos inventados (0 % hasta 10 000 €; 20 % de 10 000 a 30 000 €), ¿cuánto paga alguien que gana 25 000 €?',
             sol='<p>0 € por los primeros 10 000 + 20 % de 15 000 = 3 000 €. Tipo medio: 12 %.</p><p class="sol-ok">3 000 €.</p>'),
    ],
    test=[
        dict(q='El IVA es un impuesto…', o=[
            ('indirecto', True, 'Grava el consumo.'),
            ('directo', False, 'No grava la renta.'),
            ('progresivo', False, 'Todos pagan el mismo tipo.'),
            ('municipal', False, 'Es estatal.')]),
        dict(q='Un impuesto progresivo…', o=[
            ('aplica tipos mayores a rentas mayores', True, 'Como el IRPF.'),
            ('cobra lo mismo a todos', False, 'Eso sería una cuota fija.'),
            ('solo pagan las empresas', False, 'No.'),
            ('baja con la renta', False, 'No.')]),
        dict(q='Las pensiones se financian sobre todo con…', o=[
            ('cotizaciones sociales', True, 'A la Seguridad Social.'),
            ('el IVA de la ropa', False, 'No principalmente.'),
            ('las multas', False, 'No.'),
            ('donaciones', False, 'No.')]),
        dict(q='La economía sumergida…', o=[
            ('reduce los ingresos públicos', True, 'No paga impuestos ni cotiza.'),
            ('mejora la protección del trabajador', False, 'Al contrario.'),
            ('es legal', False, 'No.'),
            ('aumenta las pensiones', False, 'No.')]),
    ],
    trucos=['Directo = según quién eres; indirecto = según lo que compras.', 'IVA: multiplica por 1,21.', 'El tipo marginal solo afecta al último tramo.'],
    errores=['Creer que cobrar más puede hacerte ganar menos por el IRPF.', 'Confundir tasa con impuesto.', 'Pensar que los servicios públicos son gratis.'],
    videos=[('F_2liBXOWYA', 'Impuestos directos e indirectos explicados con ejemplos', 'Contabilidad para Todos')],
    mas=r'''<p>Busca los presupuestos de tu ayuntamiento: ¿cuáles son sus principales ingresos y en qué gasta más?</p>''',
)
