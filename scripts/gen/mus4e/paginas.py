"""Páginas fijas de la guía de Música (4.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Ritmo', '01', ['Redonda 4 · blanca 2 · negra 1 · corchea ½ · semicorchea ¼', '2/4, 3/4, 4/4 simples · 6/8 compuesto (2 pulsos) · ppm = pulsos por minuto']),
    ('Armonía', '02', ['Escala mayor T T s T T T s · menor T s T T s T T', 'Tríada 1-3-5 · mayor 3.ª de 4 semitonos, menor de 3 · I, IV, V']),
    ('Forma y textura', '03', ['AB · ABA · ABACA · estrofa-estribillo · puente · coda', 'Monodía · melodía acompañada · homofonía · contrapunto']),
    ('Timbre', '04', ['Timbre = armónicos · cuerda, madera, metal, percusión, electrófonos', 'Soprano, contralto, tenor, bajo · orquesta, banda, cuadrilla']),
    ('Sonido', '05', ['Altura = Hz · intensidad = dB · oído 20-20 000 Hz', '> 85 dB riesgo · +3 dB = mitad de tiempo · auriculares al 60 %']),
    ('Audio digital', '06', ['CD: 44 100 Hz, 16 bits, estéreo · Hz × bits × canales', 'WAV sin comprimir · FLAC sin pérdida · MP3 con pérdida · MIDI = notas']),
    ('Blues y jazz', '07', ['Blues: I-I-I-I · IV-IV-I-I · V-IV-I-I · blue notes', 'Nueva Orleans → swing → bebop → modal → fusión · improvisación']),
    ('Música popular', '08', ['50 rock and roll · 60 pop y rock · 70 punk, disco, hip hop', '80 house y techno · siglo XXI reguetón, trap, streaming']),
    ('Flamenco', '09', ['Cante, toque, baile · UNESCO 2010', 'Soleá: 12 tiempos, acentos 3-6-8-10-12 · minas: La Unión']),
    ('Folclore murciano', '10', ['Auroros: salves con campana · cuadrillas: cuerda y percusión', 'Parranda y malagueña ternarias · Barranda · Bando de la Huerta']),
    ('Medios', '11', ['Diegética (la oyen los personajes) / extradiegética', 'Leitmotiv · jingle · música adaptativa en bucles']),
    ('Crear', '12', ['16 pasos = 1 compás · bombo 1 y 3, caja 2 y 4', 'Pentatónica para improvisar · música ajena: permiso o licencia']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Música de 4.º de ESO desde cero: lenguaje musical, sonido y tecnología, blues, jazz, rock, pop y electrónica, flamenco y folclore de la Región de Murcia, música en los medios y creación.',
                       pills=['▶ 12 reels', '🎛 12 simuladores con sonido', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
