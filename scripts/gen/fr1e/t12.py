from svgs import *
from ._fig import tabla


def figs():
    rows = [('Amigos (tu)', 'Salut Léo ! / Coucou ! … Bisous, À bientôt !', AC), ('Formal (vous)', 'Madame, Monsieur, … Cordialement,', C2), ('Abrir', 'Merci pour ton message. Je t’écris pour…', C3),
            ('Cerrar', 'J’attends ta réponse. Écris-moi vite !', C4), ('Proponer', 'Ça te dit de… ? On pourrait…', C5), ('Aceptar / rechazar', 'Avec plaisir ! / Désolé(e), je ne peux pas.', MU)]
    f1 = tabla(rows, x2=135, size=12.5, label='Fórmulas para mensajes y correos')
    rows2 = [('Orden', 'd’abord, ensuite, puis, enfin', AC), ('Añadir', 'et, aussi, en plus', C2), ('Oponer', 'mais, pourtant, par contre', C3),
             ('Causa', 'parce que, car, comme', C4), ('Consecuencia', 'donc, alors, c’est pourquoi', C5), ('Opinión', 'à mon avis, je pense que, pour moi', MU)]
    f2 = tabla(rows2, x2=135, size=12.5, label='Conectores')
    return [('Registro', f1, 'Elige tu o vous al principio y mantenlo en todo el texto.'),
            ('Conectores', f2, 'Unos pocos conectores bien usados hacen que un texto corto se lea mucho mejor.')]


T = dict(
    n=12, id='ecrire', titulo='Comprendre et écrire : messages, récits et opinion', bloque='Écrit', saberes=['A1', 'A2', 'A7', 'B2', 'A6'],
    objetivo='Comprender textos breves buscando la idea general y los detalles, y escribir mensajes, correos, relatos y opiniones de 60-100 palabras bien organizados y en el registro adecuado.',
    flash=[
        'Comprensión: lee las preguntas primero, busca palabras clave y cognados.',
        'Planifica: idea → esquema → borrador → revisión.',
        'Correo informal: Salut… Bisous. Formal: Madame, Monsieur… Cordialement.',
        'Relato: passé composé para las acciones; c’était… para describir.',
        'Revisa: concordancias, acentos, verbos, conectores, número de palabras.',
    ],
    cero=[
        'No hace falta entender todas las palabras para entender un texto.',
        'Escribe frases cortas y correctas antes que largas con errores.',
        'Usa estructuras que domines y un diccionario solo para dudas concretas.',
    ],
    fondo=[
        ('Leer con estrategia', r'''<p>Primero mira el título, las imágenes y el tipo de texto (anuncio, correo, artículo). Lee las preguntas. Busca <b>cognados</b> (<i>la musique, le théâtre, important</i>) y palabras clave. Ojo a las negaciones y a los números. Para las preguntas de verdadero/falso, localiza la frase exacta que lo justifica.</p>'''),
        ('Un correo a un amigo', r'''<p><i>Salut Camille !<br>Merci pour ton message. Moi, ça va bien. Le week-end dernier, je suis allé à La Unión pour voir le festival du Cante de las Minas avec ma famille. C’était super ! Le mois prochain, je vais participer à une course solidaire à Murcie. Ça te dit de venir en juillet ? On pourrait aller à la plage de Bolnuevo.<br>Écris-moi vite !<br>Bisous,<br>Pablo</i></p>'''),
        ('Dar tu opinión', r'''<p>Estructura de tres partes: introducción con tu opinión (<i>À mon avis, les réseaux sociaux sont utiles, mais…</i>), dos razones con ejemplos (<i>d’abord…, ensuite…, par exemple…</i>) y conclusión (<i>Pour conclure, je pense que…</i>). Usa <i>je pense que, je crois que, je trouve que</i> + indicativo, y añade una opinión contraria con <i>par contre</i> o <i>pourtant</i>.</p>
<div class="box trap"><b>Cuidado</b> No mezcles tu y vous en el mismo correo.</div>'''),
    ],
    reel='f1-t12-ecrire', sim=('redaction', 'Vérifie ta rédaction', 'Escribe o pega tu texto en francés: el simulador cuenta palabras, detecta conectores, saludo y despedida, mezcla de tu y vous y avisa de errores frecuentes.'),
    ejemplos=[
        dict(t='Registro', enun='Tu escribes al ayuntamiento de una ciudad francesa para pedir información turística. ¿Cómo empiezas y terminas?',
             sol='<p>Registro formal con vous.</p><p class="sol-ok">Madame, Monsieur, … Je vous remercie par avance. Cordialement, [nombre].</p>'),
        dict(t='Conectores', enun='Une avec un connecteur : «J’aime le français. C’est une langue difficile.»',
             sol='<p>Hay oposición.</p><p class="sol-ok">J’aime le français, mais c’est une langue difficile. / J’aime le français, pourtant c’est une langue difficile.</p>'),
        dict(t='Opinión', enun='Escribe una introducción de dos frases sobre «Faut-il interdire les portables au collège ?».',
             sol='<p>Presenta el tema y tu postura.</p><p class="sol-ok">Aujourd’hui, presque tous les élèves ont un portable. À mon avis, il faut l’interdire en classe, mais pas à la récré.</p>'),
    ],
    test=[
        dict(q='Despedida adecuada en un correo formal:', o=[
            ('Cordialement,', True, 'Registro formal.'),
            ('Bisous,', False, 'Es para amigos y familia.'),
            ('À plus !', False, 'Muy informal.'),
            ('Salut !', False, 'Es un saludo informal.')]),
        dict(q='Conector de causa:', o=[
            ('parce que', True, 'Introduce la causa.'),
            ('donc', False, 'Es de consecuencia.'),
            ('mais', False, 'Es de oposición.'),
            ('ensuite', False, 'Es de orden.')]),
        dict(q='Para proponer un plan a un amigo:', o=[
            ('Ça te dit d’aller au cinéma ?', True, 'Fórmula informal para proponer.'),
            ('Je vous prie d’aller au cinéma.', False, 'Demasiado formal y suena a orden.'),
            ('Il faut aller au cinéma.', False, 'Es una obligación.'),
            ('Cordialement, cinéma ?', False, 'No tiene sentido.')]),
        dict(q='En un relato, «Il faisait nuit» es…', o=[
            ('una descripción (imparfait)', True, 'Da el contexto.'),
            ('una acción (passé composé)', False, 'Está en imparfait.'),
            ('un futuro', False, 'No.'),
            ('una orden', False, 'No.')]),
    ],
    trucos=['Cuenta las palabras: ni muy corto ni muy largo.', 'Relee una vez solo para los acentos y otra para los verbos.', 'Ten preparada una lista de diez conectores.'],
    errores=['Mezclar tu y vous.', 'Traducir frases largas del español.', 'Olvidar la despedida.'],
    videos=[],
    mas=r'''<p>Escribe un correo de 80 palabras a un estudiante francés que va a pasar una semana en tu casa: preséntate, cuéntale qué hicisteis el verano pasado en familia y propón tres planes en la Región de Murcia.</p>''',
)
