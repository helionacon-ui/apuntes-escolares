"""Páginas fijas de la guía de Lengua Castellana y Literatura (4.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Comunicación', '01', ['Emisor, mensaje, receptor · verbal y no verbal', 'Formal / informal · lenguas de España']),
    ('Hablar y escuchar', '02', ['Escucha mirando · espera tu turno', 'Exposición: inicio, desarrollo, final']),
    ('Leer', '03', ['Título e imágenes · idea principal', 'Preguntas literales, de inferencia y de opinión']),
    ('Escribir', '04', ['Pensar → borrador → revisar → limpio', 'Narrar, describir, instruir']),
    ('Carta y noticia', '05', ['Carta: fecha, saludo, cuerpo, despedida, firma', 'Noticia: qué, quién, dónde, cuándo, por qué']),
    ('Sustantivo y adjetivo', '06', ['Común / propio · género y número', 'Determinantes · pronombres personales']),
    ('Verbo', '07', ['Infinitivo -ar, -er, -ir · raíz + desinencia', 'Persona, número · pasado, presente, futuro']),
    ('Oración', '08', ['Sujeto: ¿quién? · predicado con el verbo', 'Enunciativa, interrogativa, exclamativa, imperativa']),
    ('Vocabulario', '09', ['Sinónimos, antónimos, polisemia', 'Familias, prefijos, sufijos, compuestas · diccionario']),
    ('Ortografía', '10', ['Agudas: n, s, vocal · llanas: las demás · esdrújulas siempre', 'm antes de p y b · r / rr · mayúsculas']),
    ('Cuentos y fábulas', '11', ['Planteamiento, nudo, desenlace', 'Fábula con moraleja · leyenda · cómic']),
    ('Poesía y teatro', '12', ['Verso, estrofa, rima · comparación', 'Acotaciones · refranes, adivinanzas']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Lengua de 4.º de Primaria: hablar, leer y escribir mejor, gramática y ortografía, y cuentos, fábulas, poesía y teatro, con lectura fácil para leer también en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
