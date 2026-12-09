"""Páginas fijas de la guía de Lengua Castellana y Literatura I (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Variedades', '01', ['Diacrónica · diatópica · diastrática · diafásica', 'Murciano: -ico, pérdida de -d-, aspiración de -s; bajoca, pésol']),
    ('Texto', '02', ['Adecuación · coherencia · cohesión · corrección', 'Anáfora, catáfora, deixis, elipsis, sinónimos, hiperónimos, conectores']),
    ('Comprensión', '03', ['Tema: sintagma nominal · resumen: ¼, propio, objetivo', 'Estructura analizante, sintetizante, encuadrada']),
    ('Argumentación', '04', ['Datos, autoridad, ejemplo, causa-efecto, analogía', 'Falacias: ad hominem, generalización, falso dilema']),
    ('Palabras', '05', ['Determinante (con sustantivo) / pronombre (solo)', 'Derivación · composición · parasíntesis · siglas · acrónimos']),
    ('Oración simple', '06', ['CD → lo/la · CI → le · Atributo → lo · CRég: preposición exigida', '«Se»: reflexivo, recíproco, «le», pasiva refleja, impersonal']),
    ('Compuesta', '07', ['Coordinadas: y, o, pero, es decir · yuxtapuestas', 'Sustantivas → eso · relativas → el cual · adverbiales']),
    ('Edad Media', '08', ['Cid (h. 1200) · Berceo · Lucanor (1335) · Manrique (h. 1476) · Celestina (1499)', 'Cuaderna vía 4 × 14 · romance 8, asonante en pares']),
    ('Renacimiento', '09', ['Garcilaso (soneto, égloga) · fray Luis (ascética) · san Juan (mística)', 'Lazarillo 1554: picaresca, 1.ª persona · lira 7a 11B 7a 7b 11B']),
    ('Quijote', '10', ['1605 / 1615 · tres salidas · Cide Hamete', 'Idealismo / realismo · perspectivismo · metaliteratura']),
    ('Barroco', '11', ['Góngora culteranismo · Quevedo conceptismo', 'Lope: Arte nuevo (1609), Fuenteovejuna · Calderón: La vida es sueño (1635)']),
    ('XVIII y XIX', '12', ['Feijoo, Cadalso, Moratín (El sí de las niñas, 1806)', 'Larra, Espronceda, Rivas (1835), Zorrilla (1844), Bécquer, Rosalía']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Lengua Castellana y Literatura de 1.º de Bachillerato desde cero: comunicación, gramática y literatura de la Edad Media al Romanticismo.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
