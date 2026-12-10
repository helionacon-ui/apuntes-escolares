"""Páginas fijas de la guía de Inglés (3.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Hello!', '01', ['I am · you/we/they are · he/she/it is', 'I have got · he/she has got · his / her']),
    ('Numbers and colours', '02', ['13 thirteen / 30 thirty · 45 forty-five', 'a red car (color delante) · How many…?']),
    ('Classroom', '03', ['pencil, rubber, ruler, schoolbag', 'in, on, under, next to, behind']),
    ('My body', '04', ['head, eyes, ears, hands, legs · foot → feet', 'She’s got long hair · He’s tall']),
    ('My day', '05', ['I get up · he gets up · she watches', 'at 8 o’clock · half past · on Monday']),
    ('Food', '06', ['I like / don’t like · he likes / doesn’t like', 'a banana · an apple · Can I have…, please?']),
    ('My house', '07', ['There is + uno · There are + varios', 'Is there…? · Are there any…?']),
    ('Animals', '08', ['can / can’t + verbo (sin to, sin -s)', 'farm, wild and sea animals']),
    ('Clothes and weather', '09', ['It’s sunny / rainy / cold', 'I’m wearing… · am/is/are + -ing']),
    ('Sports', '10', ['play football · go swimming · do karate', 'always, usually, often, sometimes, never']),
    ('My town', '11', ['bakery, library (¡biblioteca!), park', 'next to, opposite, between · turn left / right']),
    ('Months and festivals', '12', ['spring, summer, autumn, winter · in May', 'Halloween 31/10 · Christmas 25/12 · Easter']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Inglés de 3.º de Primaria (nivel A1): presentarse, números y colores, la clase, el cuerpo, la rutina, la comida, la casa, los animales, la ropa y el tiempo, los deportes, la ciudad y las fiestas, con voz en inglés en los simuladores.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
