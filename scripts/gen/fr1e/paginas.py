"""Páginas fijas de la guía de Francés (1.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Se présenter', '01', ['je suis, tu es, il est · j’ai, tu as, il a', 'J’ai 13 ans · je m’appelle · tu / vous']),
    ('Présent', '02', ['-er: -e, -es, -e, -ons, -ez, -ent', 'être, avoir, aller, faire · ne… pas']),
    ('Articles', '03', ['le, la, l’, les · un, une, des', 'du, de la, de l’ · negación: pas de']),
    ('Adjectifs', '04', ['+e femenino, +s plural · beau, nouveau, vieux', 'plus/moins/aussi… que · meilleur']),
    ('Questions', '05', ['est-ce que · inversión · quel/quelle', 'qui, que, où, quand, comment, pourquoi']),
    ('Famille, ville', '06', ['mon/ma/mes · ma + vocal → mon', 'sur, sous, dans, devant, derrière · de + le = du']),
    ('Impératif', '07', ['Mange ! Mangeons ! Mangez !', 'Je voudrais · tu devrais']),
    ('Futur', '08', ['aller + infinitivo · infinitivo + -ai, -as, -a…', 'Irregulares: ser-, aur-, ir-, fer-']),
    ('Passé composé', '09', ['avoir/être + participio · -er → -é', 'Con être concuerda: elle est allée']),
    ('Sons', '10', ['é, è, ê · ç · liaisons', 'Letras finales mudas · on, an, in nasales']),
    ('Francophonie', '11', ['Unos 320 millones de hablantes', 'Francia, Bélgica, Suiza, Quebec, África']),
    ('Écrire', '12', ['Salut… Bisous · Madame, Monsieur… Cordialement', 'd’abord, ensuite, enfin · parce que, mais']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Francés de 1.º y 2.º de ESO (nivel A1): presentarse, presente, artículos, adjetivos, preguntas, familia y ciudad, imperativo, futuro, passé composé, pronunciación, francofonía y escritura de mensajes.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
