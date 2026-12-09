"""Páginas fijas de la guía de Educación Física (6.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Salud', '01', ['60 min al día · 3 días intensos y de fuerza', 'Menos pantallas · pausas activas']),
    ('Habilidades', '02', ['Desplazar, saltar, girar, lanzar, recibir', 'Equilibrio · coordinación · lateralidad']),
    ('Capacidades', '03', ['Resistencia, fuerza, velocidad, flexibilidad', 'Pulso: latidos en 15 s × 4']),
    ('Sesión', '04', ['Calentamiento → parte principal → vuelta a la calma', 'Agua, gorra, aseo']),
    ('Energía', '05', ['Dieta mediterránea · agua siempre', 'Dormir 9-12 h · sin bebidas energéticas']),
    ('Juegos', '06', ['Pañuelo, comba, chapas, peonza, rayuela', 'Cooperación · oposición · colaboración-oposición']),
    ('Equipo', '07', ['Atacar, desmarcarse, defender, ayudar', 'Adversario: lejos del rival']),
    ('Atletismo', '08', ['Velocidad = distancia ÷ tiempo', 'm/s × 3,6 = km/h']),
    ('Expresión', '09', ['Espacio, tiempo, energía', 'Contar en ochos']),
    ('Naturaleza', '10', ['Escala 1:10 000 → 1 cm = 100 m', 'Brújula al norte · no dejar rastro']),
    ('Seguridad', '11', ['PAS: Proteger, Avisar, Socorrer · 112', 'Frío con paño · nariz hacia delante']),
    ('Juego limpio', '12', ['Respetar, saludar, incluir, animar', 'Para, respira, piensa']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Educación Física de 6.º de Primaria: salud, habilidades, juegos y deportes, expresión, naturaleza, seguridad y juego limpio.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
