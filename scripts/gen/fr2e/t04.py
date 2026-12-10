from svgs import *
from ._fig import tabla


def figs():
    rows = [('Regla general', 'petit → petite, petits, petites', AC), ('-e', 'no cambia: rouge, jeune, facile', C2), ('-eux → -euse', 'heureux → heureuse', C3),
            ('-if → -ive', 'sportif → sportive', C4), ('-en → -enne', 'italien → italienne', C5), ('Irregulares', 'beau → belle, blanc → blanche, vieux → vieille', MU)]
    f1 = tabla(rows, x2=135, size=12.5, label='El femenino de los adjetivos')
    items = [('plus … que', 'Murcie est plus grande que Lorca.', AC), ('moins … que', 'Le train est moins cher que l’avion.', C2), ('aussi … que', 'Il est aussi grand que moi.', C3),
             ('le plus … de', 'le sommet le plus haut de la Région', C4), ('bon → meilleur', 'C’est le meilleur gâteau !', C5), ('bien → mieux', 'Elle chante mieux que moi.', MU)]
    f2 = tabla(items, x2=140, size=12.5, label='Comparativo y superlativo')
    return [('Masculino y femenino', f1, 'Muchas veces el femenino se oye: la consonante final muda pasa a sonar (petit / petite).'),
            ('Comparar', f2, 'plus, moins y aussi delante del adjetivo; que delante del segundo término.')]


T = dict(
    n=4, id='adjectifs', titulo='Décrire : adjectifs, comparatif et superlatif', bloque='Grammaire', saberes=['A4', 'A3', 'A5'],
    objetivo='Concordar los adjetivos en género y número, colocarlos bien, y comparar personas, lugares y cosas con el comparativo y el superlativo.',
    flash=[
        'Femenino: + e (grand → grande). Plural: + s (grands, grandes).',
        'Casos especiales: -eux/-euse, -if/-ive, -en/-enne, beau/belle, vieux/vieille, blanc/blanche.',
        'La mayoría van detrás del nombre; unos cortos van delante: beau, joli, petit, grand, bon, nouveau, vieux, jeune.',
        'Comparativo: plus / moins / aussi + adj + que.',
        'Superlativo: le / la / les plus + adj (+ de). bon → meilleur, le meilleur.',
    ],
    cero=[
        'El adjetivo cambia según el nombre, igual que en español: un chat noir, une voiture noire.',
        'Si el adjetivo ya acaba en -e, no añade otra: un garçon calme, une fille calme.',
        'Antes de vocal, beau, nouveau y vieux se convierten en bel, nouvel, vieil: un bel endroit.',
    ],
    fondo=[
        ('Concordancia y posición', r'''<p>El adjetivo concuerda con el nombre: <i>une plage <b>tranquille</b>, des rues <b>étroites</b></i>. Va normalmente <b>detrás</b>: <i>une ville <b>ancienne</b>, un repas <b>délicieux</b></i>. Unos pocos adjetivos cortos y frecuentes van <b>delante</b> (belleza, edad, bondad, tamaño): <i>une <b>belle</b> vue, un <b>petit</b> port, une <b>nouvelle</b> amie</i>.</p>'''),
        ('Describir personas', r'''<p>Aspecto: <i>Il est grand, mince, il a les cheveux bruns et les yeux verts.</i> Carácter: <i>Elle est sympathique, travailleuse et un peu timide.</i> Ojo a los rasgos con avoir: <i>avoir les cheveux longs, avoir une barbe</i>.</p>'''),
        ('Comparar', r'''<p><b>Comparativo</b>: <i>La Manga est <b>plus</b> touristique <b>que</b> Mazarrón. Le bus est <b>moins</b> rapide <b>que</b> le train. Lorca est <b>aussi</b> belle <b>que</b> Caravaca.</i> <b>Superlativo</b>: <i>Le Mar Menor est <b>la plus grande</b> lagune salée d’Espagne.</i> Irregular: <i>bon → <b>meilleur</b> (que), le meilleur</i>; para los adverbios, <i>bien → mieux</i>.</p>
<div class="box trap"><b>Cuidado</b> No se dice *plus bon: se dice meilleur. «Es el mejor del mundo» = c’est le meilleur du monde.</div>'''),
    ],
    reel='f2-t4-adjectifs', sim=('accord', 'Accorde l’adjectif', 'Elige un nombre y un adjetivo: el simulador hace la concordancia, decide si va delante o detrás y forma el comparativo.'),
    ejemplos=[
        dict(t='Concordar', enun='Accorde : «des filles (sportif)», «une rue (vieux)», «des garçons (heureux)».',
             sol='<p>-if → -ive(s); vieux → vieille; -eux en masculino plural no cambia.</p><p class="sol-ok">sportives · vieille rue · heureux.</p>'),
        dict(t='Posición', enun='Ordena : «une / maison / blanche / petite».',
             sol='<p>petite va delante; los colores, detrás.</p><p class="sol-ok">une petite maison blanche.</p>'),
        dict(t='Comparar', enun='Traduce : «El tren es más rápido que el autobús, pero el avión es el más rápido».',
             sol='<p>Comparativo y superlativo con plus.</p><p class="sol-ok">Le train est plus rapide que le bus, mais l’avion est le plus rapide.</p>'),
    ],
    test=[
        dict(q='Une fille ___.', o=[
            ('sérieuse', True, '-eux → -euse.'),
            ('sérieux', False, 'Falta el femenino.'),
            ('sérieuxe', False, 'No existe.'),
            ('sérieuses', False, 'Es plural.')]),
        dict(q='C’est un ___ appartement.', o=[
            ('bel', True, 'beau → bel ante vocal.'),
            ('beau', False, 'Ante vocal se usa bel.'),
            ('belle', False, 'appartement es masculino.'),
            ('beaux', False, 'Es singular.')]),
        dict(q='Ce gâteau est ___ que l’autre.', o=[
            ('meilleur', True, 'bon → meilleur.'),
            ('plus bon', False, 'No se dice plus bon.'),
            ('mieux', False, 'mieux es el comparativo de bien.'),
            ('plus meilleur', False, 'Redundante.')]),
        dict(q='Ella es tan alta como yo:', o=[
            ('Elle est aussi grande que moi.', True, 'aussi … que.'),
            ('Elle est si grande que moi.', False, 'En la comparación afirmativa se usa aussi.'),
            ('Elle est tant grande que moi.', False, 'tant va con verbos.'),
            ('Elle est plus grande que moi.', False, 'Eso sería «más alta».')]),
    ],
    trucos=['BAGS: Beauty, Age, Goodness, Size → delante.', 'Ojo a los femeninos que cambian el sonido: grand / grande.', 'bon → meilleur, bien → mieux.'],
    errores=['*une voiture rouges → une voiture rouge.', '*plus bon → meilleur.', '*un nouveau ami → un nouvel ami.'],
    videos=[('CIO1F1PNgpU', "Comment décrire le physique d'une personne (A1)", 'La prof Elisabeth')],
    mas=r'''<p>Escribe la ficha de tu personaje favorito de un libro o una serie: aspecto, carácter y una comparación con otro personaje.</p>''',
)
