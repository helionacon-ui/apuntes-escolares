"""Páginas fijas de la guía de Música (2.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Sonido', '01', ['Altura = Hz · intensidad = dB · oído 20-20 000 Hz', '> 85 dB riesgo · +3 dB = mitad de tiempo · auriculares al 60 %']),
    ('Pentagrama', '02', ['Clave de sol: líneas Mi Sol Si Re Fa · espacios Fa La Do Mi', '♯ sube ½ tono · ♭ baja · ♮ anula · Do-Sol = 5.ª']),
    ('Ritmo', '03', ['Redonda 4 · blanca 2 · negra 1 · corchea ½ · semicorchea ¼', '2/4, 3/4, 4/4 simples · 6/8 compuesto (2 pulsos) · ppm = pulsos por minuto']),
    ('Armonía', '04', ['Escala mayor T T s T T T s · menor T s T T s T T', 'Tríada 1-3-5 · mayor 3.ª de 4 semitonos, menor de 3 · I, IV, V']),
    ('Timbre', '05', ['Timbre = armónicos · cuerda, madera, metal, percusión, electrófonos', 'Soprano, contralto, tenor, bajo · orquesta, banda, cuadrilla']),
    ('Forma y textura', '06', ['AB · ABA · ABACA · estrofa-estribillo · puente · coda', 'Monodía · melodía acompañada · homofonía · contrapunto']),
    ('Medieval y Renacimiento', '07', ['Gregoriano: monodia, latín, a capela · Cantigas (Alfonso X)', 'Polifonía · misa, motete, madrigal, villancico · Victoria']),
    ('Barroco', '08', ['1600-1750 · bajo continuo · contraste', 'Ópera (Monteverdi), concierto (Vivaldi), fuga (Bach), oratorio (Händel)']),
    ('Clasicismo', '09', ['1750-1820 · claridad · forma sonata', 'Sinfonía, sonata, cuarteto · Haydn, Mozart, Beethoven']),
    ('Romanticismo y s. XX', '10', ['Lied (Schubert), piano (Chopin), ópera (Verdi, Wagner)', 'Nacionalismos (Albéniz, Granados, Falla) · Debussy · vanguardias']),
    ('Folclore murciano', '11', ['Auroros: salves con campana · cuadrillas: cuerda y percusión', 'Parranda y malagueña ternarias · Barranda · Bando de la Huerta']),
    ('Audio digital', '12', ['CD: 44 100 Hz, 16 bits, estéreo · Hz × bits × canales', 'WAV sin comprimir · FLAC sin pérdida · MP3 con pérdida · MIDI = notas']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Música de 1.º y 2.º de ESO: el sonido, el lenguaje musical, instrumentos y formas, la historia de la música de la Edad Media al siglo XX, el folclore de la Región de Murcia y la tecnología musical.',
                       pills=['▶ 12 reels', '🎛 12 simuladores con sonido', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
