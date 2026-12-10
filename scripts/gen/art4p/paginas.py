"""Páginas fijas de la guía de Educación Artística (4.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Mirar arte', '01', ['Mirar → describir → sentir → opinar', 'Salzillo, Teatro Romano, Catedral, Ramón Gaya']),
    ('Lenguaje visual', '02', ['Punto, línea, forma, textura', 'Simétrica · asimétrica · tercios']),
    ('Color', '03', ['Primarios: amarillo, magenta, cian', 'Secundarios: naranja, verde, violeta · cálidos y fríos']),
    ('Técnicas', '04', ['Secas: lápiz, ceras · húmedas: acuarela, témpera', 'Collage · modelado · estampado · reciclaje']),
    ('Foto y cómic', '05', ['Viñeta, bocadillo, cartela, onomatopeya', 'Plano general, medio, primer plano, detalle']),
    ('Animación', '06', ['Taumatropo · flipbook · stop motion', 'Idea → guion → storyboard → grabar → montar']),
    ('Sonido', '07', ['Altura, duración, intensidad, timbre', 'Piano = suave · forte = fuerte']),
    ('Partitura', '08', ['5 líneas · clave de sol', 'Redonda 4 · blanca 2 · negra 1 · corchea ½']),
    ('Ritmo', '09', ['Pulso · ritmo · compás 2/4, 3/4, 4/4', 'Lento · andante · allegro']),
    ('Instrumentos', '10', ['Cuerda · viento · percusión', 'Orquesta y banda · cuidar la voz']),
    ('Folclore', '11', ['Cuadrillas, auroros, parranda, jota', 'Cante de las Minas · trovo · Bando de la Huerta']),
    ('Proyecto', '12', ['Idea, investigar, planificar, crear, presentar, valorar', 'Guion, escenografía, vestuario, público']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Educación Artística de 4.º de Primaria: plástica, imagen y cine, música, danza y teatro, con ejemplos del patrimonio de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
