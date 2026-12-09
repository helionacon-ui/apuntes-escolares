"""Páginas fijas de la guía de Educación Plástica, Visual y Audiovisual (4.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Lenguaje visual', '01', ['Punto, línea, plano, textura · horizontal calma, diagonal movimiento', 'Tercios: motivo en los cruces · equilibrio simétrico / asimétrico']),
    ('Color', '02', ['Luz RGB → blanco · pigmento CMY(K) → negro', 'Complementarios opuestos · tono, saturación, luminosidad']),
    ('Técnicas', '03', ['Secas: grafito (H duro, B blando), carboncillo, pastel', 'Húmedas: acuarela transparente, témpera opaca, acrílico, óleo']),
    ('Estampación', '04', ['Relieve (lino, madera) · hueco (metal) · permeable (serigrafía)', 'La estampa sale invertida · 3/20 = copia 3 de 20']),
    ('Volumen', '05', ['Luz, penumbra, sombra propia, reflejada y arrojada', 'Modelar añade · tallar quita · construir une · Salzillo']),
    ('Figura', '06', ['Adulto ≈ 8 cabezas · mitad en la cadera', 'Ojos a media cabeza · encaje antes que detalle']),
    ('Perspectiva', '07', ['Horizonte = ojos · frontal 1 PF · oblicua 2 PF', 'Aérea: lejos más claro y azulado · isométrica sin PF']),
    ('Fotografía', '08', ['f pequeño = más luz, fondo borroso · velocidad alta congela', 'ISO alto = ruido · pide permiso para fotografiar personas']),
    ('Imagen digital', '09', ['Mapa de bits (píxeles) / vectorial (SVG) · 300 ppp para imprimir', 'JPG con pérdida · PNG sin pérdida y transparente']),
    ('Audiovisual', '10', ['GPG, PG, americano, medio, primer plano, detalle', 'Picado empequeñece · contrapicado engrandece · storyboard · raccord']),
    ('Animación', '11', ['Cine 24 fps · animación 12 dibujos/s · segundos × fps', 'Estirar y encoger · anticipación · fotogramas clave']),
    ('Proyecto', '12', ['Idea → investigar → planificar → producir → exponer', 'Cartela: autor, título, técnica, medidas, año · cita referentes']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Educación Plástica, Visual y Audiovisual (Expresión Artística) de 4.º de ESO desde cero: lenguaje visual, color, técnicas, grabado, volumen, figura, perspectiva, fotografía, imagen digital, cine, animación y proyecto artístico.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
