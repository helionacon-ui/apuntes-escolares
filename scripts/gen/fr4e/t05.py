from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['masc.', 'fem.', 'vocal', 'plural'],
                 [('definido', ['le', 'la', 'l’', 'les']), ('indefinido', ['un', 'une', 'un / une', 'des']), ('partitivo', ['du', 'de la', 'de l’', 'des']),
                  ('tras negación', ['de', 'de', 'd’', 'de'])],
                 w0=110, cw=80, rh=26, size=12.5, label='Artículos en francés')
    rows = [('à + le', 'au: Je vais au marché.', AC), ('à + les', 'aux: aux Baléares', C2), ('de + le', 'du: le port du village', C3),
            ('de + les', 'des: la fête des Moros y Cristianos', C4), ('Cantidad + de', 'un kilo de tomates, beaucoup de sel', C5), ('Gustos', 'J’aime le chocolat (en general)', MU)]
    f2 = tabla(rows, x2=135, size=12.5, label='Contracciones y cantidades')
    return [('Tres tipos de artículo', f1, 'El partitivo indica una cantidad que no se cuenta: du pain, de l’eau.'),
            ('Contracciones', f2, 'à y de se funden con le y les; nunca con la ni con l’.')]


T = dict(
    n=5, id='articles', titulo='Articles, partitifs et quantités', bloque='Grammaire', saberes=['A4', 'A5'],
    objetivo='Elegir entre artículo definido, indefinido y partitivo, hacer las contracciones con à y de, y expresar cantidades al hablar de comida y compras.',
    flash=[
        'Definido: le, la, l’, les. Indefinido: un, une, des.',
        'Partitivo (cantidad no contable): du, de la, de l’, des.',
        'Tras negación y tras cantidad: de / d’ (pas de sucre, un verre d’eau).',
        'Contracciones: à + le = au, à + les = aux, de + le = du, de + les = des.',
        'Con aimer, adorer, détester: artículo definido (J’aime le fromage).',
    ],
    cero=[
        'En francés casi nunca se queda un nombre sin artículo: «bebo agua» = je bois de l’eau.',
        'El partitivo responde a «¿cuánto?» sin decir el número: un poco de, algo de.',
        'Para gustos generales se usa el definido, como en español: me gusta el queso.',
    ],
    fondo=[
        ('Definido, indefinido, partitivo', r'''<p>El <b>definido</b> señala algo conocido o general: <i>le marché de Verónicas, j’aime la mer</i>. El <b>indefinido</b>, algo contable sin precisar: <i>un melon, des oranges</i>. El <b>partitivo</b>, una parte de algo que no se cuenta: <i>Je mange <b>du</b> pain, <b>de la</b> soupe, <b>de l’</b>huile d’olive.</i></p>'''),
        ('De en lugar del artículo', r'''<p>Después de una <b>negación</b>: <i>Il n’y a pas <b>de</b> lait</i>. Después de una <b>cantidad</b>: <i>un kilo <b>de</b> pimientos, une bouteille <b>d’</b>eau, beaucoup <b>de</b> touristes, peu <b>de</b> temps, assez <b>de</b> place</i>. Excepción: con être no cambia (<i>Ce n’est pas du sucre, c’est du sel</i>).</p>'''),
        ('Al hacer la compra', r'''<p>Diálogo típico en una frutería: <i>— Bonjour, je voudrais un kilo de tomates, s’il vous plaît. — Voilà. Et avec ça ? — Une laitue et des citrons. C’est combien ? — Ça fait quatre euros cinquante.</i> Los números con decimales se dicen con «euros»: <i>4,50 € = quatre euros cinquante</i>.</p>
<div class="box trap"><b>Cuidado</b> beaucoup de + nombre, sin artículo: beaucoup de gens, no *beaucoup des gens.</div>'''),
    ],
    reel='f4-t5-articles', sim=('article', 'Au marché', 'Elige el artículo correcto en cada frase de la lista de la compra y lee la regla que se aplica.'),
    ejemplos=[
        dict(t='Partitivo', enun='Complète : «Au petit-déjeuner, je prends ___ pain, ___ confiture et ___ jus d’orange.»',
             sol='<p>Cantidades no contadas: pain (m) → du, confiture (f) → de la, jus (m) → du.</p><p class="sol-ok">du / de la / du.</p>'),
        dict(t='Negación', enun='Mets à la forme négative : «Nous avons des devoirs.»',
             sol='<p>Tras pas, des → de.</p><p class="sol-ok">Nous n’avons pas de devoirs.</p>'),
        dict(t='Contracción', enun='Complète : «Je vais ___ (à + le) cinéma et ensuite ___ (à + la) piscine.»',
             sol='<p>à + le se contrae; à + la no.</p><p class="sol-ok">au / à la.</p>'),
    ],
    test=[
        dict(q='Je bois ___ eau.', o=[
            ('de l’', True, 'Partitivo ante vocal.'),
            ('du', False, 'eau es femenino y empieza por vocal.'),
            ('la', False, 'No se habla del agua en general.'),
            ('des', False, 'eau va en singular.')]),
        dict(q='Il y a beaucoup ___ voitures.', o=[
            ('de', True, 'beaucoup de + nombre.'),
            ('des', False, 'Tras cantidad, solo de.'),
            ('les', False, 'No lleva artículo.'),
            ('du', False, 'No lleva artículo.')]),
        dict(q='J’adore ___ musique.', o=[
            ('la', True, 'Gustos → artículo definido.'),
            ('de la', False, 'Con adorer va el definido.'),
            ('une', False, 'Se habla de la música en general.'),
            ('du', False, 'musique es femenino.')]),
        dict(q='On va ___ États-Unis.', o=[
            ('aux', True, 'à + les = aux.'),
            ('à les', False, 'Debe contraerse.'),
            ('au', False, 'États-Unis es plural.'),
            ('en', False, 'Con países plurales se usa aux.')]),
    ],
    trucos=['¿Se puede contar? un/des. ¿No? du/de la.', 'Negación o cantidad → de.', 'Aprende el género de cada nombre con su artículo: la mer, le lait.'],
    errores=['*Je mange pain → Je mange du pain.', '*pas des devoirs → pas de devoirs.', '*à le → au.'],
    videos=[('vVZvaES3MAg', "Artículos partitivos: du, de la, de l', des", 'Francés con Felipe')],
    mas=r'''<p>Prepara la lista de la compra para una paella para seis personas en francés, con cantidades (un kilo de, 500 grammes de, une bouteille de…), y representa el diálogo en la tienda con un compañero.</p>''',
)
