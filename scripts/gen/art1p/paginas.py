"""Páginas fijas de la guía de Educación Artística (1.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Arte', '01', ['Pintura, escultura, música, danza', 'Museo: mirar sin tocar']),
    ('Líneas', '02', ['Recta, curva, zigzag, espiral', 'Textura: suave, rugosa']),
    ('Color', '03', ['Primarios: amarillo, rojo, azul', 'Blanco aclara · negro oscurece']),
    ('Técnicas', '04', ['Ceras, témperas, collage', 'Modelar y reciclar']),
    ('Cómic', '05', ['Viñeta, bocadillo, nube', 'Onomatopeyas: ¡PLAF!']),
    ('Animación', '06', ['Muchos dibujos rápidos', 'Stop motion: foto a foto']),
    ('Sonido', '07', ['Fuerte/suave · largo/corto', 'Agudo/grave · silencio']),
    ('Pulso', '08', ['Latido de la música', 'Palmas, pies, pitos']),
    ('Voz', '09', ['Respira, espalda recta, sin gritar', 'Nanas, villancicos, aguilandos']),
    ('Instrumentos', '10', ['Percusión, cuerda, viento', 'Fabrica una maraca']),
    ('Fiestas', '11', ['Bando de la Huerta, Carthagineses y Romanos', 'Parrandas y cuadrillas']),
    ('Teatro', '12', ['Personaje: voz, cara, cuerpo', 'Idea, ensayo, función']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Educación Artística de 1.º de Primaria: mirar el arte, líneas, colores y técnicas, cómic y animación, sonidos, pulso, voz, instrumentos, fiestas de la Región y teatro, con lectura fácil para crear también en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
