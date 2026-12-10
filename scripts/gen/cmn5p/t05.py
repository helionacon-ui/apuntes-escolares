from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Productor', ['posidonia,', 'algas'], C6), ('Consumidor 1.º', ['salpa,', 'erizo de mar'], C2), ('Consumidor 2.º', ['dorada'], AC), ('Consumidor 3.º', ['delfín'], C4)],
               label='Cadena alimentaria del mar', bw=110, gap=24, h=78, size=14)
    rows = [('Mar Menor', 'laguna salada, caballito de mar, fartet', AC), ('Sierra Espuña', 'pinos, arruís, águilas', C6), ('Calblanque', 'dunas, sabinas, aves', C4), ('Huerta', 'regadío, acequias, limoneros', C2), ('Ramblas', 'adelfas, tarays, cauces secos', C5)]
    f2 = tabla(rows, x2=130, size=14, label='Ecosistemas de la Región')
    return [('Quién se come a quién', f1, 'Los descomponedores (hongos y bacterias) devuelven los restos al suelo y al agua.'),
            ('Una región muy variada', f2, 'El fartet es un pez pequeño que solo vive en el sureste de España y está protegido.')]


T = dict(
    n=5, id='ecosistemas', titulo='Ecosistemas y biodiversidad de la Región', bloque='Cultura científica', saberes=['A2', 'C4'],
    objetivo='Explicar qué es un ecosistema, construir cadenas alimentarias con productores, consumidores y descomponedores, y conocer ecosistemas y especies protegidas de la Región de Murcia.',
    flash=[
        'Ecosistema = seres vivos + medio + relaciones.',
        'Productores (plantas), consumidores (animales), descomponedores.',
        'Cadena alimentaria: flechas «es comido por».',
        'Biodiversidad: variedad de seres vivos.',
        'Espacios protegidos: Sierra Espuña, Calblanque, Salinas de San Pedro.',
    ],
    cero=[
        'Un charco, un bosque o el Mar Menor son ecosistemas.',
        'Si desaparece un ser vivo, otros lo notan.',
        'Los humanos también formamos parte de los ecosistemas.',
    ],
    fondo=[
        ('Qué es un ecosistema', r'''<p>Un <b>ecosistema</b> está formado por los <b>seres vivos</b> (biocenosis), el <b>medio físico</b> donde viven (biotopo: agua, suelo, clima) y las <b>relaciones</b> entre ellos.</p>
<p>Ejemplos de la Región: el Mar Menor, Sierra Espuña, el litoral de Calblanque, la huerta, las ramblas y los saladares.</p>'''),
        ('Cadenas y redes alimentarias', r'''<p>Los <b>productores</b> (plantas, algas) fabrican su alimento. Los <b>consumidores</b> se alimentan de otros: herbívoros (1.º), carnívoros (2.º y 3.º). Los <b>descomponedores</b> transforman los restos.</p>
<p>Varias cadenas unidas forman una <b>red alimentaria</b>.</p>
<div class="box trap"><b>Cuidado</b> La flecha va del que es comido al que come: hierba → conejo → zorro.</div>'''),
        ('Cuidar la biodiversidad', r'''<p>El Mar Menor ha sufrido episodios graves por el exceso de nutrientes que llegan al agua, que provocan crecimiento de algas y falta de oxígeno. Para proteger los ecosistemas: no dejar basura, no arrancar plantas, respetar las zonas protegidas y ahorrar agua.</p>
<p>Especies que hay que proteger: el fartet, el caballito de mar, la tortuga mora o el águila perdicera.</p>'''),
    ],
    reel='c5p-t5-ecosistemas', sim=('cadena', 'Rompe la cadena', 'Elige un ecosistema y quita un ser vivo de la cadena para ver qué les pasa a los demás.'),
    ejemplos=[
        dict(t='Cadena', enun='Ordena una cadena: zorro, hierba, conejo.',
             sol='<p>Del productor al último consumidor.</p><p class="sol-ok">Hierba → conejo → zorro.</p>'),
        dict(t='Efecto', enun='Si desaparecen los zorros, ¿qué pasa con los conejos y la hierba?',
             sol='<p>Sin depredador, los conejos aumentan.</p><p class="sol-ok">Habrá más conejos y menos hierba.</p>'),
        dict(t='Papel', enun='¿Qué papel tiene la posidonia en el mar?',
             sol='<p>Hace la fotosíntesis.</p><p class="sol-ok">Es un productor; además da refugio a muchos animales.</p>'),
    ],
    test=[
        dict(q='Los productores son…', o=[
            ('las plantas y algas', True, 'Fabrican su alimento con luz.'),
            ('los carnívoros', False, 'Son consumidores.'),
            ('los hongos', False, 'Son descomponedores.'),
            ('las rocas', False, 'No son seres vivos.')]),
        dict(q='El biotopo es…', o=[
            ('el medio físico: agua, suelo, clima', True, 'La parte no viva.'),
            ('el conjunto de animales', False, 'Eso es parte de la biocenosis.'),
            ('un tipo de planta', False, 'No.'),
            ('una cadena alimentaria', False, 'No.')]),
        dict(q='¿Qué espacio protegido está en la Región de Murcia?', o=[
            ('Calblanque', True, 'Parque regional junto a Cartagena.'),
            ('Doñana', False, 'Está en Andalucía.'),
            ('Ordesa', False, 'Está en Aragón.'),
            ('Teide', False, 'Está en Canarias.')]),
        dict(q='Los hongos y bacterias que transforman restos son…', o=[
            ('descomponedores', True, 'Cierran el ciclo.'),
            ('productores', False, 'No hacen fotosíntesis.'),
            ('herbívoros', False, 'No.'),
            ('depredadores', False, 'No.')]),
    ],
    trucos=['La flecha significa «es comido por».', 'Empieza siempre la cadena por una planta.'],
    errores=['Dibujar las flechas al revés.', 'Olvidar a los descomponedores.', 'Pensar que los humanos no influimos.'],
    videos=[('usDVb2JWhHo', '¿Qué son los ecosistemas? Tipos de ecosistemas', 'Smile and Learn - Español')],
    mas=r'''<p>Visita con tu familia un espacio natural de la Región y haz una lista de seres vivos que observes (sin tocarlos). En ESO estudiarás los ecosistemas y sus problemas ambientales.</p>''',
)
