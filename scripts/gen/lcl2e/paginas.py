"""Páginas fijas de la guía de Lengua Castellana y Literatura (2.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Variedades', '01', ['Diacrónica · diatópica · diastrática · diafásica', 'Murciano: -ico, pérdida de -d-, aspiración de -s; bajoca, pésol']),
    ('Texto', '02', ['Adecuación · coherencia · cohesión · corrección', 'Conectores, pronombres, sinónimos, elipsis']),
    ('Comprensión', '03', ['Tema: frase breve · resumen: propio, objetivo, corto', 'Narración, descripción, exposición, argumentación, diálogo']),
    ('Narrar y describir', '04', ['Planteamiento, nudo, desenlace · prosopografía + etopeya', 'Raya en el diálogo · directo → indirecto']),
    ('Medios', '05', ['Instrucciones: pasos, imperativo · noticia: titular, entradilla, cuerpo', 'Qué, quién, cuándo, dónde, cómo, por qué · información ≠ opinión']),
    ('Palabras', '06', ['Sustantivo, adjetivo, determinante, pronombre, verbo, adverbio, nexos', 'Derivación · composición · sinónimos, antónimos, polisemia']),
    ('Ortografía', '07', ['Aguda: vocal, n, s · llana: lo contrario · esdrújula: siempre', 'Hiato con í/ú: tilde · tú/tu, él/el, sí/si, más/mas']),
    ('Oración simple', '08', ['Sujeto concuerda con el verbo · CD → lo/la · CI → le', 'Atributo con ser, estar, parecer · CC de tiempo, lugar, modo']),
    ('Narrativa', '09', ['Narrativa, lírica, teatro · mito, leyenda, fábula, cuento, novela', 'Narrador interno (protagonista, testigo) / externo (omnisciente, observador)']),
    ('Lírica', '10', ['Sinalefa · aguda +1, esdrújula −1 · arte menor ≤ 8', 'Consonante / asonante · metáfora, comparación, personificación']),
    ('Teatro', '11', ['Diálogo + acotaciones · actos y escenas', 'Tragedia, comedia, drama · aparte, monólogo']),
    ('Tradición oral', '12', ['Anónima, con variantes · romance: 8 sílabas, asonante en pares', 'Refranes, cuentos populares · trovo, Cante de las Minas (La Unión)']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Lengua Castellana y Literatura de 1.º y 2.º de ESO: comunicación y tipos de texto, gramática, ortografía, géneros literarios y tradición oral.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
