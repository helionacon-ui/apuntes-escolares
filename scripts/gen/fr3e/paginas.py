"""Páginas fijas de la guía de Francés (3.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Présent', '01', ['-er: -e, -es, -e, -ons, -ez, -ent', 'être, avoir, aller, faire · ne… pas']),
    ('Passé composé', '02', ['avoir/être + participio · -er → -é', 'Con être concuerda: elle est allée']),
    ('Imparfait', '03', ['raíz de nous + -ais, -ais, -ait, -ions, -iez, -aient', 'Descripción y hábito · PC: acción puntual']),
    ('Futur', '04', ['aller + infinitivo · infinitivo + -ai, -as, -a…', 'Irregulares: ser-, aur-, ir-, fer-, pourr-']),
    ('Articles', '05', ['le, la, l’, les · un, une, des', 'du, de la, de l’ · negación: pas de']),
    ('Adjectifs', '06', ['+e femenino, +s plural · beau, nouveau, vieux', 'plus/moins/aussi… que · meilleur']),
    ('Pronoms', '07', ['COD: le, la, les · COI: lui, leur', 'y = lugar · en = cantidad · delante del verbo']),
    ('Questions', '08', ['est-ce que · inversión · quel/quelle', 'qui, que, où, dont']),
    ('Impératif', '09', ['Mange ! Mangeons ! Mangez !', 'Je voudrais · tu devrais · si + présent, futur']),
    ('Sons', '10', ['é, è, ê · ç · liaisons', 'Letras finales mudas · on, an, in nasales']),
    ('Francophonie', '11', ['Unos 320 millones de hablantes', 'Francia, Bélgica, Suiza, Quebec, África']),
    ('Écrire', '12', ['Salut… Bisous · Madame, Monsieur… Cordialement', 'd’abord, ensuite, enfin · parce que, mais']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Francés de 3.º de ESO (niveles A1 y A2): presente, pasado, futuro, artículos, adjetivos, pronombres, preguntas, imperativo, pronunciación, francofonía y escritura de mensajes y relatos.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
