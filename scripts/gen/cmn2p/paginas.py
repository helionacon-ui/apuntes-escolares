"""Páginas fijas de la guía de Conocimiento del Medio (2.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Ciencia', '01', ['Observo, pregunto, pruebo, cuento', 'Lupa para lo pequeño']),
    ('Seres vivos', '02', ['Nacen, crecen, se alimentan, mueren', 'Piedra y coche: no vivos']),
    ('Animales', '03', ['Domésticos y salvajes', 'Herbívoro, carnívoro, omnívoro']),
    ('Plantas', '04', ['Raíz, tallo, hojas, flor, fruto', 'Agua, luz, tierra y aire']),
    ('Cuerpo', '05', ['Cabeza, tronco, extremidades', '5 sentidos: ojos, orejas, nariz, lengua, piel']),
    ('Salud', '06', ['Fruta y verdura cada día · agua', 'Manos, dientes, dormir, jugar']),
    ('Materiales', '07', ['Madera, metal, vidrio, plástico', 'Hielo, agua, vapor · reciclar']),
    ('Máquinas', '08', ['Enchufes: no se tocan', 'Imán: atrae el hierro']),
    ('Robots', '09', ['Programa = órdenes en orden', 'Girar no avanza · depurar']),
    ('Cielo', '10', ['Día: Sol · noche: Luna y estrellas', 'Ropa según el tiempo']),
    ('Localidad', '11', ['Casa, cole, calle, ayuntamiento', 'Rojo paro · verde cruzo mirando']),
    ('Tiempo', '12', ['Ayer, hoy, mañana', 'Bebé, niño, adulto, mayor']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Conocimiento del Medio de 2.º de Primaria: pequeños científicos, seres vivos, animales y plantas, el cuerpo y la salud, materiales, máquinas, robots, el cielo, la localidad y el paso del tiempo, con lectura fácil para leer en familia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
