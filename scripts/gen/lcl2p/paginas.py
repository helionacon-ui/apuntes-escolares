"""Páginas fijas de la guía de Lengua Castellana y Literatura (2.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Hablar', '01', ['Escucho y espero mi turno', 'Hola, por favor, gracias']),
    ('Letras', '02', ['27 letras · 5 vocales', 'ch, ll, rr, qu, gu']),
    ('Sílabas', '03', ['Una palmada, una sílaba', 'Cada sílaba tiene vocal']),
    ('Leer', '04', ['Título y dibujos antes', '¿Quién? ¿Dónde? ¿Qué pasa?']),
    ('Escribir', '05', ['Pienso, escribo, repaso', 'Invitación: qué, cuándo, dónde']),
    ('Nombres', '06', ['Común y propio (mayúscula)', 'Plural: -s o -es']),
    ('Palabras', '07', ['Cómo es: adjetivo', 'Acción: verbo · ayer, hoy, mañana']),
    ('Frase', '08', ['Quién + qué hace', '¿pregunta? ¡exclamación!']),
    ('Vocabulario', '09', ['Sinónimo igual · antónimo contrario', '-ito, -ico']),
    ('Ortografía', '10', ['ca co cu · que qui', 'rr entre vocales · m antes de p y b']),
    ('Cuentos', '11', ['Principio, problema, final', 'Personajes y lugar']),
    ('Poesía', '12', ['Riman si acaban igual', 'Adivinanzas y trabalenguas']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Lengua de 2.º de Primaria: hablar y escuchar, letras y sílabas, leer y escribir frases, nombres y acciones, ortografía, cuentos y poesías, explicado con lectura fácil para leer también en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
