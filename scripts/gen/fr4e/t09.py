from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['regarder', 'finir', 'aller', 'être'],
                 [('(tu)', ['regarde !', 'finis !', 'va !', 'sois !']), ('(nous)', ['regardons !', 'finissons !', 'allons !', 'soyons !']), ('(vous)', ['regardez !', 'finissez !', 'allez !', 'soyez !'])],
                 w0=70, cw=96, rh=26, size=12.5, label='El imperativo')
    rows = [('Pedir', 'Je voudrais un billet, s’il vous plaît.', AC), ('Preguntar con cortesía', 'Pourriez-vous m’aider ?', C2), ('Aconsejar', 'Tu devrais dormir plus.', C3),
            ('Obligación', 'Il faut / tu dois porter un casque.', C4), ('Prohibición', 'Il est interdit de fumer. Ne touche pas !', C5), ('Deseo', 'J’aimerais visiter Paris.', MU)]
    f2 = tabla(rows, x2=175, size=12.5, label='Pedir, aconsejar y obligar')
    return [('Formas del imperativo', f1, 'Los verbos en -er pierden la s en tú: regarde, va. Excepto delante de y / en: vas-y !'),
            ('Cortesía y consejo', f2, 'El condicional (voudrais, pourriez, devrais) suaviza la petición.')]


T = dict(
    n=9, id='imperatif', titulo='Donner des consignes : impératif, conseil et politesse', bloque='Grammaire', saberes=['A4', 'A3', 'C1'],
    objetivo='Dar instrucciones con el imperativo, aconsejar y expresar obligación (il faut, devoir), y pedir con cortesía usando el condicional y el registro tu / vous.',
    flash=[
        'Imperativo: tu, nous, vous sin sujeto. -er pierde la s: Mange ! Va !',
        'Irregulares: sois / soyons / soyez, aie / ayons / ayez, sache…',
        'Negativo: Ne mange pas ! Pronombres: Mange-le ! / Ne le mange pas !',
        'Obligación: il faut + infinitivo, devoir + infinitivo.',
        'Cortesía: je voudrais, pourriez-vous, j’aimerais; consejo: tu devrais.',
    ],
    cero=[
        'El imperativo da órdenes o instrucciones: recetas, normas, indicaciones.',
        'vous sirve para una persona a la que tratas de usted y para varias personas.',
        'En Francia se usa vous con desconocidos y adultos mucho más que «usted» en España.',
    ],
    fondo=[
        ('El imperativo', r'''<p>Se forma con el presente sin sujeto: <i>tu prends → <b>Prends</b> le bus ! nous partons → <b>Partons</b> ! vous écoutez → <b>Écoutez</b> !</i> Los verbos en -er (y aller) quitan la -s en tú: <i>tu manges → <b>Mange</b> !</i> En negativo, ne… pas alrededor: <i><b>Ne</b> cours <b>pas</b> !</i> Útil para recetas: <i>Coupez les tomates, ajoutez l’huile d’olive, mélangez.</i></p>'''),
        ('Indicar el camino', r'''<p><i>Pour aller au Théâtre romain, <b>prenez</b> la rue Mayor, <b>tournez</b> à gauche après la place, puis <b>continuez</b> tout droit. C’est à cinq minutes.</i> Expresiones: <i>à droite, à gauche, tout droit, au coin de, en face de, à côté de, traverser</i>.</p>'''),
        ('Obligación, consejo y cortesía', r'''<p><b>Il faut</b> + infinitivo (impersonal): <i>Il faut boire de l’eau quand il fait chaud.</i> <b>Devoir</b>: <i>Je dois rentrer à 21 h.</i> Para aconsejar, devoir en condicional: <i>Tu <b>devrais</b> mettre de la crème solaire.</i> Para pedir con cortesía: <i>Je <b>voudrais</b> deux croissants. <b>Pourriez</b>-vous répéter, s’il vous plaît ?</i></p>
<div class="box trap"><b>Cuidado</b> Con y / en, la s vuelve por la pronunciación: Vas-y ! Manges-en !</div>'''),
    ],
    reel='f4-t9-imperatif', sim=('imperatif', 'Donne un ordre', 'Elige un verbo, la persona y si es afirmativo o negativo: verás la orden, con un pronombre si quieres.'),
    ejemplos=[
        dict(t='Receta', enun='Mets à l’impératif (vous) : «couper les poivrons», «mettre le sel», «attendre dix minutes».',
             sol='<p>vous + presente sin sujeto.</p><p class="sol-ok">Coupez les poivrons. Mettez le sel. Attendez dix minutes.</p>'),
        dict(t='Consejo', enun='Un ami est très fatigué. Donne deux conseils avec «tu devrais».',
             sol='<p>devoir en condicional + infinitivo.</p><p class="sol-ok">Tu devrais te coucher plus tôt. Tu devrais moins regarder ton portable.</p>'),
        dict(t='Cortesía', enun='Transforme en demande polie : «Je veux une bouteille d’eau.»',
             sol='<p>vouloir en condicional + s’il vous plaît.</p><p class="sol-ok">Je voudrais une bouteille d’eau, s’il vous plaît.</p>'),
    ],
    test=[
        dict(q='Imperativo de «aller» (tu):', o=[
            ('Va !', True, 'aller pierde la s en tú.'),
            ('Vas !', False, 'Sin s, salvo delante de y.'),
            ('Allez !', False, 'Es la forma de vous.'),
            ('Aller !', False, 'Es el infinitivo.')]),
        dict(q='Ne ___ pas ! (toucher, vous)', o=[
            ('touchez', True, 'Negativo: ne + verbo + pas.'),
            ('touche', False, 'Es la forma de tú.'),
            ('toucher', False, 'Infinitivo.'),
            ('touchons', False, 'Es la forma de nous.')]),
        dict(q='Pedir con cortesía en una tienda:', o=[
            ('Je voudrais un pain, s’il vous plaît.', True, 'Condicional + s’il vous plaît.'),
            ('Je veux un pain.', False, 'Resulta brusco.'),
            ('Donne-moi un pain.', False, 'Tutea al dependiente y es una orden.'),
            ('Un pain !', False, 'Poco cortés.')]),
        dict(q='___ porter un casque à vélo.', o=[
            ('Il faut', True, 'Obligación general + infinitivo.'),
            ('Il doit', False, 'il doit necesita un sujeto concreto.'),
            ('Faut', False, 'Falta il.'),
            ('Il fait', False, 'Es el verbo faire.')]),
    ],
    trucos=['Recetas y normas: imperativo con vous.', 'Con desconocidos, vous y s’il vous plaît.', 'devrais = deberías; voudrais = querría.'],
    errores=['*Manges ! → Mange !', '*Ne le mange-pas ! → Ne le mange pas !', 'Tutear a un adulto desconocido.'],
    videos=[('d5yZVDAOjJI', 'El modo imperativo en francés', 'Clases de Francés Fácil con Nelson')],
    mas=r'''<p>Escribe en francés las instrucciones para ir desde tu instituto hasta un lugar emblemático de tu localidad, y la receta de un plato típico de Murcia (por ejemplo, el zarangollo) en imperativo.</p>''',
)
