"""Páginas fijas de la guía de Educación Física (2.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Cuerpo', '01', ['Cabeza, tronco, brazos, piernas', 'Derecha e izquierda']),
    ('Moverse', '02', ['Andar, correr, cuadrupedia, reptar', 'Mira y esquiva']),
    ('Saltos', '03', ['Dos pies · pata coja · comba', 'Caer con rodillas dobladas']),
    ('Lanzar', '04', ['Mira, brazo atrás, suelta', 'Manos como una cesta']),
    ('Equilibrio', '05', ['Brazos abiertos, mirada al frente', 'Si caes, otra vez']),
    ('Juegos', '06', ['Rayuela, comba, pañuelo', 'Juegos de los abuelos']),
    ('Equipo', '07', ['Normas y cooperación', 'Felicita al que gana']),
    ('Ritmo', '08', ['Lento, rápido, fuerte, suave', 'Bailar en corro']),
    ('Expresión', '09', ['El cuerpo habla', 'Mímica e imitación']),
    ('Salud', '10', ['Calentar, jugar, calma', 'Agua y zapatillas atadas']),
    ('Naturaleza', '11', ['Sendero y grupo', 'Basura a mi bolsa']),
    ('Seguridad', '12', ['Sin empujar · avisar', 'Emergencias: 112']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Educación Física de 2.º de Primaria: conocer el cuerpo, desplazarse, saltar, lanzar, equilibrio, juegos populares y en equipo, ritmo, expresión, salud, naturaleza y seguridad, con lectura fácil para moverse también en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
