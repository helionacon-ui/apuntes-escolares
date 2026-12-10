from svgs import *
from ._fig import tabla


def figs():
    rows = [('é (aigu)', '[e] cerrada: été, café', AC), ('è / ê', '[ɛ] abierta: mère, fête', C2), ('ç (cédille)', '[s] ante a, o, u: ça, garçon', C3),
            ('ou / u', '[u] como u española / [y] u francesa: vous / vu', C4), ('on, an, in', 'nasales: bon, grand, vin', C5), ('Final muda', 'petit, ils parlent, beaucoup', MU)]
    f1 = tabla(rows, x2=140, size=12.5, label='Sonidos y letras')
    rows2 = [('70', 'soixante-dix (60 + 10)', AC), ('71', 'soixante et onze', C2), ('80', 'quatre-vingts (4 × 20)', C3), ('90', 'quatre-vingt-dix (4 × 20 + 10)', C4),
             ('99', 'quatre-vingt-dix-neuf', C5), ('Bélgica / Suiza', 'septante, nonante (y huitante en partes de Suiza)', MU)]
    f2 = tabla(rows2, x2=150, size=12.5, label='Los números del 70 al 99')
    return [('Pronunciación', f1, 'Los acentos franceses no marcan la sílaba tónica (siempre es la última): cambian el sonido de la vocal.'),
            ('Números con sumas', f2, 'Del 70 al 99 se cuenta por veintenas.')]


T = dict(
    n=10, id='sons', titulo='Sons, orthographe, nombres et faux amis', bloque='Phonétique', saberes=['A6', 'B1', 'A5'],
    objetivo='Pronunciar los sonidos propios del francés, hacer las liaisons, escribir bien los acentos, decir números y horas, y evitar los falsos amigos con el español.',
    flash=[
        'La sílaba tónica es siempre la última pronunciada: Carthagène, Murcie.',
        'Consonantes finales casi siempre mudas (salvo c, r, f, l: avec, bonjour, neuf, sel).',
        'Liaison: les‿amis [lezami], vous‿avez [vuzave]. Nunca tras et.',
        'Números: 70 = soixante-dix, 80 = quatre-vingts, 90 = quatre-vingt-dix.',
        'Falsos amigos: une carte ≠ una carta (lettre), constipé ≠ constipado (enrhumé).',
    ],
    cero=[
        'El francés se escribe con más letras de las que se pronuncian.',
        'Los acentos no indican dónde se carga la voz: indican cómo suena la vocal.',
        'Lee en voz alta cada día, aunque sean dos minutos.',
    ],
    fondo=[
        ('Vocales y nasales', r'''<p>Diferencia <b>u</b> [y] (labios como para silbar y lengua como para «i»: <i>tu, rue, salut</i>) de <b>ou</b> [u] (<i>tout, rouge</i>). Las <b>nasales</b> se pronuncian dejando salir el aire por la nariz, sin cerrar la n: <i>bon [bɔ̃], blanc [blɑ̃], pain [pɛ̃]</i>. eu suena entre e y o: <i>deux, fleur</i>. Grupos: <b>ai</b> [ɛ], <b>au/eau</b> [o], <b>oi</b> [wa].</p>'''),
        ('Liaisons y ortografía', r'''<p>Una consonante final muda suena si la palabra siguiente empieza por vocal y van muy unidas: <i>les‿enfants, un‿ami, ils‿ont, c’est‿important</i>. La s y la x suenan como [z]. Acentos: agudo (é), grave (à, è, ù), circunflejo (â, ê, î, ô, û), diéresis (ï, ë) y cedilla (ç). <i>à</i> (preposición) ≠ <i>a</i> (verbo avoir); <i>où</i> (dónde) ≠ <i>ou</i> (o).</p>'''),
        ('Números, horas y falsos amigos', r'''<p>Del 70 al 99 se suma: <i>75 = soixante-quinze, 82 = quatre-vingt-deux, 96 = quatre-vingt-seize</i>. La hora: <i>Il est huit heures et quart, il est midi et demi, il est 14 h 45 (quatorze heures quarante-cinq)</i>. Falsos amigos frecuentes: <i>une carte</i> (tarjeta, mapa), <i>la salle</i> (sala), <i>sale</i> (sucio), <i>rester</i> (quedarse), <i>la tasse</i> (taza), <i>embrasser</i> (besar, abrazar), <i>attendre</i> (esperar), <i>la fac</i> (universidad).</p>
<div class="box trap"><b>Cuidado</b> quatre-vingts lleva s, pero la pierde si sigue otro número: quatre-vingt-trois.</div>'''),
    ],
    reel='f1-t10-sons', sim=('nombres', 'Les nombres', 'Mueve el deslizador o escribe un número: verás cómo se escribe en francés, cómo se descompone y podrás escucharlo con la voz del navegador.'),
    ejemplos=[
        dict(t='Números', enun='Écris en lettres : 77, 84, 91.',
             sol='<p>60 + 17; 4 × 20 + 4; 4 × 20 + 11.</p><p class="sol-ok">soixante-dix-sept · quatre-vingt-quatre · quatre-vingt-onze.</p>'),
        dict(t='Liaison', enun='¿Dónde hay liaison? «Mes amis arrivent à six heures.»',
             sol='<p>mes + amis (vocal): [mezami]. six + heures: [sizœʁ] (h muda).</p><p class="sol-ok">mes‿amis y six‿heures.</p>'),
        dict(t='Falsos amigos', enun='Traduce : «Ayer me quedé en casa porque estaba resfriado».',
             sol='<p>rester = quedarse; resfriado = enrhumé (constipé significa estreñido).</p><p class="sol-ok">Hier, je suis resté à la maison parce que j’étais enrhumé.</p>'),
    ],
    test=[
        dict(q='80 en francés:', o=[
            ('quatre-vingts', True, '4 × 20, con s.'),
            ('huitante', False, 'Se usa solo en algunas zonas de Suiza.'),
            ('quatre-vingt', False, 'Sola, lleva s.'),
            ('octante', False, 'Forma antigua, no estándar.')]),
        dict(q='¿Qué palabra lleva una c que suena [s] ante a?', o=[
            ('ça', True, 'La cedilla da el sonido [s].'),
            ('ca', False, 'Sin cedilla suena [k].'),
            ('cça', False, 'No existe.'),
            ('sa', False, 'Es otra palabra (su).')]),
        dict(q='«Une carte» significa:', o=[
            ('una tarjeta o un mapa', True, 'Falso amigo: «carta» es lettre.'),
            ('una carta', False, 'Carta = lettre.'),
            ('una cara', False, 'Cara = visage.'),
            ('un carro', False, 'No.')]),
        dict(q='En «ils parlent», la terminación -ent:', o=[
            ('no se pronuncia', True, 'Es muda en los verbos.'),
            ('suena [ɑ̃]', False, 'Solo en otras palabras (le vent).'),
            ('suena [ent]', False, 'No.'),
            ('suena [e]', False, 'No.')]),
    ],
    trucos=['Escucha canciones y sigue la letra escrita.', 'Haz tu lista de falsos amigos.', 'Para los números, piensa en la suma: 4 × 20 + 15.'],
    errores=['Pronunciar todas las letras finales.', 'Confundir ou y où, a y à.', '*quatre-vingts-deux → quatre-vingt-deux.'],
    videos=[('hXDwhuLh33o', 'Falsos amigos español-francés', 'Kevin Mercier')],
    mas=r'''<p>Lee en voz alta un texto corto en francés y grábate. Después escúchalo comparándolo con la voz del simulador de números y marca los sonidos que te cuestan.</p>''',
)
