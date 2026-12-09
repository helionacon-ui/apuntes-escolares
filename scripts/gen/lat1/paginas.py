"""Páginas fijas de la guía de Latín I (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Pronunciación', '01', ['c = /k/, g = /g/, v = /u/, qu = /kw/, ae = /ai/', 'Acento: penúltima larga → llana; breve → esdrújula; nunca aguda']),
    ('1.ª declinación', '02', ['rosa, -ae: -a, -a, -am, -ae, -ae, -ā | -ae, -ae, -as, -arum, -is, -is', 'Casos: N sujeto · Ac CD · G CN · D CI · Ab circunstancial']),
    ('2.ª declinación', '03', ['dominus, -i: -us, -e, -um, -i, -o, -o | -i, -i, -os, -orum, -is, -is', 'templum: N = V = Ac; plural -a · bonus, bona, bonum']),
    ('Verbo (presente)', '04', ['-āre, -ēre, -ĕre, -īre · desinencias -o/-m, -s, -t, -mus, -tis, -nt', 'Imperfecto -ba- · futuro -bo/-bis (1.ª, 2.ª), -am/-es (3.ª, 4.ª)']),
    ('3.ª declinación', '05', ['consul, -is: -, -, -em, -is, -i, -e | -es, -es, -es, -um, -ibus, -ibus', 'Temas en -i: G pl -ium · raíz desde el genitivo']),
    ('4.ª y 5.ª', '06', ['manus, -us: -us, -us, -um, -us, -ui, -u · res, rei: -es, -em, -ei, -e', 'in + Ac «a» · in + Ab «en» · ciudades sin preposición']),
    ('Perfecto', '07', ['-i, -isti, -it, -imus, -istis, -erunt', 'Pluscuamperfecto -eram · futuro perfecto -ero · relativo qui, quae, quod']),
    ('Traducción', '08', ['Verbo → sujeto → complementos → orden castellano', 'et, -que, sed, autem, nam, enim, itaque']),
    ('Evolución', '09', ['-m se pierde · ĕ, ŏ > ie, ue · p, t, c > b, d, g · f- > h-', 'cl-, pl- > ll- · -ct- > ch · -li- > j · patrimonial / cultismo']),
    ('Historia', '10', ['753 fundación · 509 república · 27 a. C. Augusto', '212 ciudadanía · 395 división · 476 fin de Occidente']),
    ('Sociedad', '11', ['Patricios, plebeyos, clientes, esclavos, libertos', 'Praenomen, nomen, cognomen · Júpiter = Zeus, Minerva = Atenea']),
    ('Carthago Nova', '12', ['h. 227 a. C. Asdrúbal · 209 a. C. Escipión · teatro de Augusto', 'D M · H S E · S T T L · ANN · F']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender el Latín I de 1.º de Bachillerato desde cero: pronunciación, declinaciones, verbo, sintaxis, traducción, evolución al castellano, historia de Roma y Carthago Nova.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
