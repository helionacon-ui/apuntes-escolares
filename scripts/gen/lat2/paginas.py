"""Páginas fijas de la guía de Latín II (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Traducción', '01', ['Enunciado: nominativo + genitivo (sustantivo); 4 formas (verbo) · tema = genitivo sin desinencia',
                          'Método: leer, separar oraciones, verbo, sujeto, complementos, traducir y revisar']),
    ('Declinaciones', '02', ['Gen. sg: 1.ª -ae · 2.ª -i · 3.ª -is · 4.ª -us · 5.ª -ei · neutro: N = Ac, plural -a',
                             'bonus, -a, -um · fortis, -e · comparativo -ior · superlativo -issimus · melior, optimus']),
    ('Pronombres', '03', ['ego, tu, se · hic (este), iste (ese), ille (aquel), is, ipse, idem · gen. -ius, dat. -i',
                          'qui, quae, quod: género y número del antecedente, caso de su función · relativo de enlace']),
    ('Verbo', '04', ['Imperf. -ba- · fut. -bo (1.ª y 2.ª) / -am, -es (3.ª y 4.ª) · perf. -i, -isti, -it… · plusc. -eram',
                     'Pasiva -r, -ris, -tur… · perfectos: participio + sum · deponentes · sum, possum, eo, fero, volo']),
    ('Formas nominales', '05', ['Participio: -ns (pres.), -tus (perf.), -turus (fut.) · ablativo absoluto · concertado',
                                'Infinitivo: acusativo sujeto + inf. · gerundio -ndi, -ndo · gerundivo · delendus est']),
    ('Casos', '06', ['N sujeto/atributo · Ac CD/dirección · G CN/partitivo · D CI/posesivo · Ab circunstancial',
                     'Lugar: in + Ac (adonde), in + Ab (donde), ex + Ab (de donde), Romae · agente a/ab + Ab']),
    ('Compuesta', '07', ['et, -que, atque · sed, autem · aut, vel · nam, enim · ergo, igitur',
                         'Completivas: inf. / ut, ne + subj. · timeo ne = temo que · interrogativa indirecta + subj.']),
    ('Adverbiales', '08', ['cum + ind. (cuando) / + subj. (como, aunque) · ut + ind. (como) / + subj. (para que, de modo que)',
                           'quod, quia (porque) · postquam · si, nisi: real, posible, irreal · quamquam, etsi']),
    ('Evolución', '09', ['-m final se pierde · -u > -o · ĕ > ie · ŏ > ue · ĭ > e · ŭ > o · au > o · síncopa',
                         'p, t, c > b, d, g · f- > h- · cl-, pl- > ll- · -ct- > -ch- · -li- > j · -nn- > ñ']),
    ('Léxico', '10', ['Patrimonial / cultismo / semicultismo · dobletes: llave-clave, derecho-directo, habla-fábula',
                      'Latinismos: a priori, in situ, grosso modo · Carthago Nova (h. 227 a. C.; Escipión, 209 a. C.)']),
    ('Literatura', '11', ['Épica: Virgilio, Ovidio · historia: César, Livio, Tácito, Eutropio · oratoria: Cicerón',
                          'Lírica: Catulo, Horacio · teatro: Plauto, Terencio, Séneca · epigrama: Marcial · fábula: Fedro']),
    ('Mitos', '12', ['Personajes · historia · sentido · fuente · pervivencia',
                     'Aracne, Dafne, Faetón, Ícaro, Orfeo, Píramo y Tisbe, Narciso, Vía Láctea, Eneas, Rómulo']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar el Latín II de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + 2 exámenes tipo PAU', '✔ Test en cada tema']))
