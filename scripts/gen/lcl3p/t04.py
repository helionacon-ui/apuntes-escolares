from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Pensar', ['qué y para', 'quién escribo'], AC), ('Borrador', ['escribir', 'sin miedo'], C3), ('Revisar', ['ortografía', 'y orden'], C4), ('Pasar a limpio', ['letra clara', 'y margen'], C6)], label='Pasos para escribir', bw=112, gap=20, h=78, size=13.5)
    rows = [('Narrar', 'contar lo que pasa', AC), ('Describir', 'decir cómo es algo o alguien', C2), ('Instruir', 'explicar cómo hacer algo', C3), ('Dialogar', 'personajes que hablan', C4)]
    f2 = tabla(rows, x2=120, size=15, label='Tipos de textos')
    return [('Escribir paso a paso', f1, 'Nadie escribe bien a la primera: revisar es parte de escribir.'),
            ('Para qué escribimos', f2, 'Una receta es un texto instructivo; un cuento, narrativo.')]


T = dict(
    n=4, id='escribir', titulo='Narrar, describir e instruir', bloque='Comunicación', saberes=['B4'],
    objetivo='Escribir narraciones, descripciones e instrucciones sencillas siguiendo los pasos de planificar, escribir un borrador, revisar y presentar con letra clara.',
    flash=[
        'Narrar: contar hechos en orden.',
        'Describir: decir cómo es algo usando adjetivos.',
        'Instruir: dar pasos ordenados, como en una receta.',
        'Planificar, borrador, revisar, pasar a limpio.',
        'Márgenes, letra clara y título.',
    ],
    cero=[
        'Contar lo que hiciste en las fiestas de tu pueblo es narrar.',
        'Decir que tu perro es pequeño, marrón y juguetón es describir.',
        'La receta del zarangollo es un texto instructivo.',
    ],
    fondo=[
        ('Narrar y describir', r'''<p>Una <b>narración</b> cuenta hechos ordenados: quién, dónde, cuándo y qué pasó. Una <b>descripción</b> dice cómo es una persona, un animal, un lugar o un objeto: primero lo general y después los detalles, con muchos <b>adjetivos</b> (grande, suave, alegre).</p>'''),
        ('Instruir', r'''<p>Un <b>texto instructivo</b> explica cómo hacer algo: tiene una lista de <b>materiales</b> o ingredientes y unos <b>pasos</b> numerados. Usa verbos que ordenan: «corta», «mezcla», «pega».</p>'''),
        ('Pasos para escribir', r'''<p>Antes de escribir, <b>piensa</b> qué quieres contar y para quién. Escribe un <b>borrador</b>, <b>revísalo</b> (¿se entiende?, ¿hay faltas?, ¿está en orden?) y <b>pásalo a limpio</b> con título, márgenes y letra clara.</p>
<div class="box tip"><b>Truco</b> Lee tu texto en voz alta: los fallos se oyen.</div>'''),
    ],
    reel='l3p-t4-escribir', sim=('tipotexto', '¿Qué tipo de texto es?', 'Lee cada fragmento y elige si narra, describe, dialoga, explica o argumenta.'),
    ejemplos=[
        dict(t='Describir', enun='Describe la playa de La Azohía en dos frases.',
             sol='<p>De lo general a los detalles, con adjetivos.</p><p class="sol-ok">«Es una playa pequeña y tranquila, rodeada de montañas. Su agua es clara y tiene piedras redondas en la orilla.»</p>'),
        dict(t='Instruir', enun='Escribe los pasos para lavarse las manos.',
             sol='<p>Pasos numerados y verbos de orden.</p><p class="sol-ok">1. Moja las manos. 2. Pon jabón. 3. Frota 20 segundos. 4. Aclara. 5. Sécate.</p>'),
        dict(t='Revisar', enun='Corrige: «ayer fuimos a la playa y despues comimos y despues jugamos y despues volvimos».',
             sol='<p>Repite mucho «y después» y falta una tilde.</p><p class="sol-ok">«Ayer fuimos a la playa. Primero comimos, luego jugamos y, al final, volvimos.»</p>'),
    ],
    test=[
        dict(q='Una receta de cocina es un texto…', o=[
            ('instructivo', True, 'Da pasos.'),
            ('narrativo', False, 'No cuenta una historia.'),
            ('poético', False, 'No.'),
            ('teatral', False, 'No.')]),
        dict(q='Para describir usamos muchos…', o=[
            ('adjetivos', True, 'Dicen cómo es.'),
            ('números', False, 'No.'),
            ('signos de interrogación', False, 'No.'),
            ('verbos en futuro', False, 'No.')]),
        dict(q='El primer paso para escribir es…', o=[
            ('pensar qué quiero contar', True, 'Planificar.'),
            ('pasar a limpio', False, 'Es el último.'),
            ('poner la fecha', False, 'No es lo más importante.'),
            ('dibujar', False, 'No.')]),
        dict(q='Un texto que cuenta hechos en orden es…', o=[
            ('una narración', True, 'Quién, dónde, cuándo, qué.'),
            ('una descripción', False, 'Dice cómo es algo.'),
            ('una lista', False, 'No.'),
            ('una adivinanza', False, 'No.')]),
    ],
    trucos=['Narrar = qué pasó. Describir = cómo es. Instruir = cómo se hace.', 'Lee en voz alta para revisar.'],
    errores=['Repetir siempre «y entonces».', 'Escribir sin márgenes ni título.', 'No revisar la ortografía.'],
    videos=[('Ympm1kZAmJU', 'La descripción para niños: personas, objetos y lugares', 'Pequetopolis')],
    mas=r'''<p>Escribe con tu familia la receta de un plato de vuestra casa y haced un recetario de la clase.</p>''',
)
