from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Productor', ['hierba,', 'bellotas'], C6), ('Herbívoro', ['conejo'], C2), ('Carnívoro', ['zorro'], AC), ('Gran cazador', ['águila real'], C4)], label='Una cadena alimentaria de Sierra Espuña', bw=112, gap=20, h=78, size=13.5)
    rows = [('Mar Menor', 'laguna salada · fartet, caballito de mar', AC), ('Sierra Espuña', 'bosque de pinos · arruí, ardilla', C6), ('Huerta', 'cultivos y acequias · golondrina', C3), ('Calblanque', 'dunas y playas · lagartijas, aves', C4)]
    f2 = tabla(rows, x2=130, size=14, label='Ecosistemas de la Región')
    return [('Quién se come a quién', f1, 'La flecha significa «es comido por».'),
            ('Nuestros ecosistemas', f2, 'Cada ecosistema tiene su clima, su suelo y sus seres vivos.')]


T = dict(
    n=4, id='ecosistemas', titulo='Los ecosistemas', bloque='Cultura científica', saberes=['A2', 'C4'],
    objetivo='Explicar qué es un ecosistema, construir cadenas alimentarias sencillas con productores y consumidores, conocer ecosistemas de la Región de Murcia y proponer acciones para cuidarlos.',
    flash=[
        'Ecosistema: seres vivos + lugar donde viven.',
        'Productores (plantas) y consumidores (animales).',
        'Cadena alimentaria: quién se come a quién.',
        'Descomponedores: hongos y bacterias.',
        'Si falta un eslabón, la cadena se altera.',
    ],
    cero=[
        'El Mar Menor es un ecosistema muy especial y frágil.',
        'Las setas son descomponedores: convierten restos en abono.',
        'Si desaparecen los zorros, habrá demasiados conejos.',
    ],
    fondo=[
        ('El ecosistema', r'''<p>Un <b>ecosistema</b> está formado por los <b>seres vivos</b> (plantas, animales, hongos…) y el <b>medio</b> en el que viven (agua, suelo, aire, luz, temperatura). Pueden ser <b>acuáticos</b> (mar, laguna, río) o <b>terrestres</b> (bosque, desierto, huerta).</p>'''),
        ('Cadenas alimentarias', r'''<p>Las plantas son <b>productoras</b>: fabrican su alimento. Los animales son <b>consumidores</b>: herbívoros (1.º), carnívoros (2.º y 3.º). Los <b>descomponedores</b> (hongos, bacterias) transforman los restos en sustancias para el suelo.</p>'''),
        ('Cuidar los ecosistemas', r'''<p>En la Región tenemos el Mar Menor, Sierra Espuña, Calblanque, la huerta o los saladares. Los cuidamos no dejando basura, respetando los caminos, ahorrando agua y no arrancando plantas ni molestando a los animales.</p>
<div class="box tip"><b>Idea</b> En un paseo por el monte, haz una lista de seres vivos que veas y ordénalos en una cadena.</div>'''),
    ],
    reel='c4p-t4-ecosistemas', sim=('cadena', 'Rompe la cadena', 'Elige un ecosistema y quita un ser vivo de la cadena: mira qué pasa con los demás.'),
    ejemplos=[
        dict(t='Cadena', enun='Ordena: águila, hierba, saltamontes, lagartija.',
             sol='<p>Empieza por el productor.</p><p class="sol-ok">hierba → saltamontes → lagartija → águila</p>'),
        dict(t='Papel', enun='¿Qué papel tienen las setas en el bosque?',
             sol='<p>Restos.</p><p class="sol-ok">Son descomponedores: transforman hojas y restos en abono.</p>'),
        dict(t='Efecto', enun='Si en un campo se eliminan los insectos, ¿qué les pasa a las aves que los comen?',
             sol='<p>Falta alimento.</p><p class="sol-ok">Disminuyen, porque se quedan sin comida.</p>'),
    ],
    test=[
        dict(q='Los productores de un ecosistema son…', o=[
            ('las plantas', True, 'Fabrican su alimento.'),
            ('los zorros', False, 'Son consumidores.'),
            ('las águilas', False, 'Son consumidores.'),
            ('las piedras', False, 'No son seres vivos.')]),
        dict(q='Un herbívoro es un consumidor…', o=[
            ('primario (1.º)', True, 'Come plantas.'),
            ('final', False, 'No.'),
            ('descomponedor', False, 'No.'),
            ('productor', False, 'No.')]),
        dict(q='Los hongos y las bacterias que deshacen restos son…', o=[
            ('descomponedores', True, 'Cierran el ciclo.'),
            ('productores', False, 'No.'),
            ('carnívoros', False, 'No.'),
            ('herbívoros', False, 'No.')]),
        dict(q='El Mar Menor es un ecosistema…', o=[
            ('acuático', True, 'Una laguna salada.'),
            ('terrestre', False, 'No.'),
            ('de montaña', False, 'No.'),
            ('de desierto', False, 'No.')]),
    ],
    trucos=['La cadena empieza siempre por una planta.', 'Flecha = «es comido por».'],
    errores=['Dibujar la flecha al revés.', 'Olvidar a los descomponedores.', 'Pensar que un ser vivo no influye en los demás.'],
    videos=[('usDVb2JWhHo', '¿Qué son los ecosistemas? Tipos de ecosistemas', 'Smile and Learn - Español')],
    mas=r'''<p>Visita con tu familia un espacio natural de la Región (Calblanque, Sierra Espuña…) y fotografía sus seres vivos sin molestarlos.</p>''',
)
