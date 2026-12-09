"""Páginas fijas de la guía de Lengua Castellana y Literatura (5.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Comunicación', '01', ['Emisor, receptor, mensaje, canal, código, situación', 'Registro formal / informal · lenguas de España']),
    ('Hablar y escuchar', '02', ['Exposición: introducción, desarrollo, conclusión', 'Debate: idea + porque + ejemplo · respeto']),
    ('Leer', '03', ['Antes, durante, después · idea principal', 'Inferir · resumen con tus palabras']),
    ('Escribir', '04', ['Planificar → borrador → revisar → limpio', 'Conectores: primero, además, pero, por eso']),
    ('Medios', '05', ['Noticia: titular, entradilla, cuerpo · 6 preguntas', 'Información / opinión / publicidad · fuentes fiables']),
    ('Clases de palabras', '06', ['Sustantivo, adjetivo, determinante, pronombre, verbo', 'Adverbio, preposición, conjunción, interjección']),
    ('Verbo', '07', ['Raíz + desinencia · -ar, -er, -ir', 'Persona, número, tiempo, modo · infinitivo, gerundio, participio']),
    ('Oración', '08', ['Sujeto: ¿quién? · predicado: núcleo el verbo', 'Enunciativa, interrogativa, exclamativa, imperativa…']),
    ('Vocabulario', '09', ['Sinónimos, antónimos, polisémicas, homófonas', 'Prefijo + lexema + sufijo · familias']),
    ('Ortografía', '10', ['Agudas: vocal, n, s · llanas: las demás · esdrújulas siempre', 'b: mb, br, -aba, -bir · v: nv, -ivo']),
    ('Cuentos y teatro', '11', ['Narrador 1.ª / 3.ª persona · planteamiento, nudo, desenlace', 'Fábula, leyenda · diálogo y acotaciones']),
    ('Poesía', '12', ['Verso, estrofa, rima consonante / asonante', 'Comparación, personificación · trovo, refranes']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Lengua de 5.º de Primaria: hablar, leer y escribir mejor, gramática y ortografía, y cuentos, teatro y poesía, con lectura fácil para leer también en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
