from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Planificar', ['¿para quién?', '¿qué quiero decir?'], AC), ('Borrador', ['escribir', 'sin miedo'], C2), ('Revisar', ['ortografía', 'orden, repeticiones'], C4), ('Pasar a limpio', ['letra clara', 'título'], C6)],
               label='Cómo se escribe un texto', bw=112, gap=22, h=80, size=14)
    rows = [('Narrativo', 'cuenta hechos: planteamiento, nudo, desenlace', AC), ('Descriptivo', 'dice cómo es algo o alguien', C2), ('Instructivo', 'da pasos ordenados: recetas, normas', C3),
            ('Expositivo', 'explica un tema con datos', C4), ('Argumentativo', 'defiende una opinión con razones', C5)]
    f2 = tabla(rows, x2=125, size=13.5, label='Tipos de texto')
    return [('Escribir es reescribir', f1, 'Los escritores también hacen borradores y los corrigen muchas veces.'),
            ('Cinco tipos de texto', f2, 'Un mismo escrito puede mezclar tipos: un cuento tiene narración, descripción y diálogo.')]


T = dict(
    n=4, id='escribir', titulo='Escribir textos', bloque='Comunicación', saberes=['B4'],
    objetivo='Planificar, escribir, revisar y presentar textos narrativos, descriptivos, instructivos y expositivos, ordenando las ideas en párrafos y usando conectores.',
    flash=[
        'Planificar → borrador → revisar → pasar a limpio.',
        'Narrar: planteamiento, nudo y desenlace.',
        'Describir: de lo general a lo particular, con adjetivos.',
        'Instruir: pasos numerados y verbos en imperativo o infinitivo.',
        'Conectores: primero, después, además, sin embargo, por último.',
    ],
    cero=[
        'Una receta de paparajotes es un texto instructivo.',
        'Contar lo que hiciste el fin de semana es narrar.',
        'Un párrafo es un grupo de oraciones sobre la misma idea.',
    ],
    fondo=[
        ('El proceso de escritura', r'''<ol><li><b>Planificar</b>: piensa para quién escribes, qué quieres contar y apunta las ideas en un esquema.</li><li><b>Escribir un borrador</b>: escribe sin preocuparte demasiado por los errores.</li><li><b>Revisar</b>: lee en voz alta, comprueba el orden, quita repeticiones y corrige la ortografía.</li><li><b>Pasar a limpio</b> con buena letra o a ordenador, con título.</li></ol>'''),
        ('Narrar y describir', r'''<p>Una <b>narración</b> cuenta hechos ocurridos a unos personajes en un lugar y un tiempo. Tiene <b>planteamiento</b> (cómo empieza), <b>nudo</b> (el problema) y <b>desenlace</b> (cómo se resuelve).</p>
<p>Una <b>descripción</b> dice cómo es algo: un lugar, una persona, un objeto. Ordena de lo general a lo particular y usa <b>adjetivos</b> precisos y <b>comparaciones</b>: «el agua del Mar Menor estaba quieta como un espejo».</p>'''),
        ('Instruir y explicar', r'''<p>Un texto <b>instructivo</b> enseña a hacer algo: recetas, normas de un juego, instrucciones de un aparato. Usa pasos numerados y verbos como «mezcla», «añade», «corta».</p>
<p>Un texto <b>expositivo</b> explica un tema con datos objetivos: «El faro de Cabo de Palos guía a los barcos desde el siglo XIX».</p>'''),
        ('Los conectores', r'''<p>Los <b>conectores</b> unen ideas y ordenan el texto:</p>
<ul><li>Orden: <b>primero, después, a continuación, por último</b>.</li><li>Añadir: <b>además, también</b>.</li><li>Oponer: <b>pero, sin embargo</b>.</li><li>Causa y consecuencia: <b>porque, por eso, así que</b>.</li></ul>
<div class="box trap"><b>Cuidado</b> Repetir «y entonces» en cada frase empobrece el texto.</div>'''),
    ],
    reel='l5p-t4-escribir', sim=('tipotexto', '¿Qué tipo de texto es?', 'Lee cada fragmento y elige si narra, describe, dialoga, explica o argumenta.'),
    ejemplos=[
        dict(t='Narrar', enun='Escribe el planteamiento, nudo y desenlace de una historia en la playa de Calblanque en tres oraciones.',
             sol='<p>Una oración para cada parte.</p><p class="sol-ok">Lucía y su hermano pasaban el día en Calblanque. De pronto, encontraron una gaviota con la pata enredada en un plástico. La liberaron con cuidado y avisaron a los agentes medioambientales.</p>'),
        dict(t='Instruir', enun='Ordena y numera: «Sirve», «Lava las hojas de lechuga», «Añade aceite y sal», «Córtalas».',
             sol='<p>Sigue el orden lógico.</p><p class="sol-ok">1. Lava las hojas. 2. Córtalas. 3. Añade aceite y sal. 4. Sirve.</p>'),
        dict(t='Conectores', enun='Une con un conector adecuado: «Quería ir al cine. No tenía dinero».',
             sol='<p>Las ideas se oponen.</p><p class="sol-ok">«Quería ir al cine, pero no tenía dinero».</p>'),
    ],
    test=[
        dict(q='El nudo de una narración es…', o=[
            ('el problema o conflicto', True, 'Es la parte central.'),
            ('el principio', False, 'Ese es el planteamiento.'),
            ('el final', False, 'Ese es el desenlace.'),
            ('el título', False, 'No.')]),
        dict(q='¿Qué texto es instructivo?', o=[
            ('las normas de un juego', True, 'Dicen cómo hacer algo.'),
            ('un cuento', False, 'Es narrativo.'),
            ('el retrato de tu abuelo', False, 'Es descriptivo.'),
            ('una noticia', False, 'Es informativo.')]),
        dict(q='«Sin embargo» es un conector que…', o=[
            ('opone ideas', True, 'Como «pero».'),
            ('añade ideas', False, 'Eso hace «además».'),
            ('ordena en el tiempo', False, 'Eso hace «después».'),
            ('indica causa', False, 'Eso hace «porque».')]),
        dict(q='Al revisar un texto debes…', o=[
            ('leerlo y corregir orden, repeticiones y ortografía', True, 'Revisar es mejorar.'),
            ('entregarlo sin leer', False, 'No.'),
            ('cambiar el tema', False, 'No.'),
            ('hacerlo más corto siempre', False, 'No siempre.')]),
    ],
    trucos=['Lee tu texto en voz alta: los errores se oyen.', 'Un párrafo, una idea.'],
    errores=['Empezar a escribir sin pensar qué decir.', 'No separar en párrafos.', 'Abusar de «y» y «entonces».'],
    videos=[('5sIrHN_EwC0', 'Escritura para niños: tipos de texto', 'Smile and Learn - Español')],
    mas=r'''<p>Escribe un diario durante una semana: una página al día. En ESO escribirás textos argumentativos con tesis y argumentos.</p>''',
)
