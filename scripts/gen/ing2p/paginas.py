"""Páginas fijas de la guía de Inglés (2.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Hello', '01', ['Hello! Goodbye!', 'I’m Ana. I’m seven.']),
    ('Numbers', '02', ['one … ten', '11–19: eleven, twelve, -teen · 20 twenty']),
    ('Colours', '03', ['red, blue, yellow, green', 'a red ball']),
    ('Classroom', '04', ['pencil, rubber, ruler, book', 'Sit down! Stand up!']),
    ('Family', '05', ['mum, dad, brother, sister', 'This is my…']),
    ('Body', '06', ['head, arms, legs, hands, feet', 'eyes, ears, nose, mouth']),
    ('Animals', '07', ['dog, cat, bird, fish', 'cow, horse, dolphin']),
    ('Food', '08', ['apple, banana, milk', 'I like / I don’t like']),
    ('Toys', '09', ['ball, doll, kite, car', 'I’ve got… Let’s play!']),
    ('Weather', '10', ['sunny, rainy, windy, cold', 'I’m wearing…']),
    ('House', '11', ['bedroom, kitchen, bathroom', 'Where’s…? In the…']),
    ('Days', '12', ['Monday … Sunday', 'spring, summer, autumn, winter']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Inglés de 2.º de Primaria: saludos, números hasta el 20, colores, clase, familia, cuerpo, animales, comida, juguetes, tiempo, casa y días, con audio en inglés y lectura fácil para practicar también en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
