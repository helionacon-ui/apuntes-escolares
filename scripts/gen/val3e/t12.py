from svgs import *
from ._fig import tabla


def figs():
    rows = [('Reducir', 'comprar solo lo necesario', AC), ('Reutilizar', 'dar una segunda vida: ropa, libros', C2), ('Reparar', 'arreglar antes que tirar', C3),
            ('Reciclar', 'amarillo envases, azul papel, verde vidrio', C6), ('Cercanía', 'productos locales y de temporada de la huerta', C5), ('Comercio justo', 'salarios dignos para quien produce', C4)]
    f1 = tabla(rows, x2=120, size=12.5, label='Consumo responsable')
    rows2 = [('ODS 1-2', 'fin de la pobreza y hambre cero', AC), ('ODS 3-4', 'salud y educación de calidad', C2), ('ODS 5', 'igualdad de género', C3),
             ('ODS 12', 'producción y consumo responsables', C4), ('ODS 13', 'acción por el clima', C5), ('ODS 14-15', 'vida submarina y ecosistemas terrestres', C6)]
    f2 = tabla(rows2, x2=95, size=12.5, label='Algunos Objetivos de Desarrollo Sostenible')
    return [('Las R del consumo', f1, 'El residuo que menos contamina es el que no se produce.'),
            ('Agenda 2030', f2, 'La ONU aprobó en 2015 17 objetivos para personas, planeta y prosperidad.')]


T = dict(
    n=12, id='consumo-ods', titulo='Consumo responsable, ODS y animales', bloque='Sostenibilidad y ética ambiental', saberes=['C2'],
    objetivo='Analizar el impacto ético y ambiental del consumo, aplicar hábitos de consumo responsable, conocer la Agenda 2030 y reflexionar sobre el trato y el bienestar de los animales.',
    flash=[
        'Consumismo: comprar más de lo necesario, impulsado por la publicidad.',
        'Reducir, reutilizar, reparar, reciclar.',
        'Moda rápida: ropa barata con alto coste social y ambiental.',
        'Agenda 2030: 17 ODS aprobados por la ONU en 2015.',
        'Bienestar animal: los animales sienten; la ley los reconoce como seres sintientes.',
    ],
    cero=[
        'Cada compra es también una decisión ética.',
        'Lo barato puede salir caro al planeta o a otras personas.',
        'Tu mascota siente dolor y placer.',
    ],
    fondo=[
        ('Consumir con cabeza', r'''<p>La publicidad y las redes nos animan a comprar continuamente. El <b>consumismo</b> genera residuos y agota recursos. La <b>moda rápida</b> (<i>fast fashion</i>) produce ropa muy barata, a veces fabricada con salarios ínfimos, y mucha acaba en vertederos. La <b>obsolescencia programada</b> acorta la vida de algunos aparatos. Alternativas: comprar menos y mejor, segunda mano, reparar, productos locales y de temporada (la huerta murciana ofrece mucha variedad) y <b>comercio justo</b>.</p>'''),
        ('La Agenda 2030', r'''<p>En 2015, la ONU aprobó 17 <b>Objetivos de Desarrollo Sostenible</b> para acabar con la pobreza, proteger el planeta y garantizar la paz. Incluyen hambre cero, educación de calidad, igualdad de género, agua limpia, energía asequible y no contaminante, consumo responsable o acción por el clima. Muchos ayuntamientos y centros educativos de la Región tienen proyectos ligados a los ODS.</p>'''),
        ('Los animales', r'''<p>Los animales vertebrados sienten dolor y placer: son <b>seres sintientes</b>, como reconoce el Código Civil español desde 2021. Filósofos como Peter Singer critican el sufrimiento innecesario. La <b>Ley de bienestar animal</b> (2023) prohíbe el abandono y el maltrato. Una <b>tenencia responsable</b> implica alimentar, vacunar, identificar con microchip, no abandonar y adoptar en lugar de comprar cuando sea posible.</p>
<div class="box trap"><b>Cuidado</b> Reciclar está bien, pero reducir y reutilizar son todavía mejores.</div>'''),
    ],
    reel='val3-t12-consumo', sim=('consumo', '¿Compra responsable?', 'Lee cada decisión de compra y valora si es responsable; descubre qué ODS se relaciona con ella.'),
    ejemplos=[
        dict(t='Ordenar', enun='Ordena de mejor a peor para el planeta: reciclar una camiseta, comprar otra nueva, reparar la que tienes.',
             sol='<p>Jerarquía de las R.</p><p class="sol-ok">Reparar, reciclar, comprar nueva.</p>'),
        dict(t='ODS', enun='¿Con qué ODS relacionas usar una botella reutilizable en lugar de comprar agua embotellada?',
             sol='<p>Consumo y océanos.</p><p class="sol-ok">Con el 12 (consumo responsable) y el 14 (vida submarina, menos plásticos en el mar).</p>'),
        dict(t='Animales', enun='¿Qué responsabilidades asume una familia que adopta un perro?',
             sol='<p>Cuidado durante toda su vida.</p><p class="sol-ok">Alimentarlo, llevarlo al veterinario, ponerle microchip, darle ejercicio y no abandonarlo nunca.</p>'),
    ],
    test=[
        dict(q='Los ODS los aprobó la ONU en…', o=[
            ('2015', True, 'Agenda 2030.'),
            ('1948', False, 'Derechos humanos.'),
            ('2000', False, 'Objetivos del Milenio.'),
            ('2030', False, 'Es la fecha meta.')]),
        dict(q='La mejor de las R es…', o=[
            ('reducir', True, 'Lo que no se consume no contamina.'),
            ('reciclar', False, 'Es la última opción.'),
            ('tirar', False, 'No.'),
            ('comprar', False, 'No.')]),
        dict(q='El contenedor amarillo es para…', o=[
            ('envases de plástico, latas y briks', True, 'Envases ligeros.'),
            ('papel', False, 'Azul.'),
            ('vidrio', False, 'Verde.'),
            ('restos de comida', False, 'Orgánico o resto.')]),
        dict(q='Ser sintiente significa…', o=[
            ('poder sentir dolor y placer', True, 'Lo reconoce el Código Civil.'),
            ('poder hablar', False, 'No.'),
            ('ser doméstico', False, 'No.'),
            ('tener dueño', False, 'No.')]),
    ],
    trucos=['Reducir > reutilizar > reparar > reciclar.', 'Antes de comprar: ¿lo necesito?', 'Adopta, no abandones.'],
    errores=['Pensar que reciclar compensa cualquier consumo.', 'Creer que lo barato no tiene costes.', 'Tratar a los animales como objetos.'],
    videos=[('FLVCLv3LdUs', 'Objetivos de Desarrollo Sostenible: ¿qué son los ODS?', 'Smile and Learn - Español')],
    mas=r'''<p>Durante una semana, pesa la basura de envases de tu casa. Propón tres cambios para reducirla y mide si lo consigues la semana siguiente.</p>''',
)
