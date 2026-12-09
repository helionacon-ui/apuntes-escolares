"""Páginas fijas de la guía de Inglés (5.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Hello!', '01', ['I am · you/we/they are · he/she/it is', 'I have got · he/she has got · I’m 11']),
    ('Numbers and time', '02', ['13 thirteen / 30 thirty · 1st 2nd 3rd 4th', 'quarter past · half past · quarter to']),
    ('My day', '03', ['He/she/it + -s: plays, watches, goes', 'don’t / doesn’t · Do / Does…?']),
    ('Food', '04', ['some (+) · any (− ?) · a/an + contable', 'I like / love / don’t like · Can I have…, please?']),
    ('My town', '05', ['There is + singular · There are + plural', 'in, on, under, next to, behind, between']),
    ('Animals', '06', ['can / can’t + verbo (sin to, sin -s)', 'Adjetivo delante, sin plural: big dogs']),
    ('Clothes and weather', '07', ['It’s sunny / rainy / cold · I’m wearing…', 'am/is/are + -ing: swimming, dancing']),
    ('Free time', '08', ['play football · go swimming · do karate', 'always, usually, often, sometimes, never']),
    ('Last weekend', '09', ['was / were · played, danced, studied', 'didn’t + base · Did you…?']),
    ('Stories', '10', ['went, had, saw, ate, made, got, came', 'Once upon a time · Suddenly · In the end']),
    ('Comparing', '11', ['-er than / more … than', 'the -est / the most · good-better-best']),
    ('Plans', '12', ['am/is/are going to + verbo', 'Halloween 31/10 · Bonfire Night 5/11 · Christmas 25/12']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Inglés de 5.º de Primaria (nivel A1): presentarse, rutinas, comida, ciudad, animales, tiempo, deportes, pasado, comparativos y planes, con voz en inglés en los simuladores.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
