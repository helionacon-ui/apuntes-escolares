"""Páginas fijas de la guía de Dibujo Técnico I (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Trazados', '01', ['Mediatriz: arcos iguales desde A y B · bisectriz: arcos desde el vértice', 'Escuadra 45° · cartabón 30°/60° · 15°, 75°, 105° combinando']),
    ('Proporcionalidad', '02', ['Tales: une el último punto y traza paralelas', 'Media proporcional x² = ab · escala = dibujo / realidad']),
    ('Polígonos', '03', ['Circuncentro (mediatrices) · incentro (bisectrices)', 'Baricentro (medianas, 2/3) · ortocentro (alturas) · hexágono: lado = radio']),
    ('Transformaciones', '04', ['Traslación, giro, simetría: isometrías', 'Homotecia OA′ = k·OA: semejanza, lados paralelos']),
    ('Tangencias', '05', ['Radio ⟂ tangente · centros y tangencia alineados', 'Tangentes desde P: circunferencia de diámetro OP · enlaces con paralelas a R']),
    ('Curvas', '06', ['Óvalo (2 ejes) · ovoide (1 eje) · espirales', 'Elipse PF+PF′=2a · hipérbola |PF−PF′|=2a · parábola PF=d(P,directriz)']),
    ('Diédrico I', '07', ['Cota → A₂ (sobre LT) · alejamiento → A₁ (bajo LT)', 'Trazas de la recta · horizontal, frontal, de punta, vertical, de perfil']),
    ('Diédrico II', '08', ['Plano por trazas α₁, α₂ · recta en plano: trazas sobre trazas', 'Horizontal de plano: h₂ ∥ LT, h₁ ∥ α₁ · intersección: α₁∩β₁ y α₂∩β₂']),
    ('Axonometría', '09', ['Isometría: 120°, coef. 0,816 (dibujo isométrico: 1)', 'Caballera: frontal real, eje y a 45° con ½, ⅔ o ¾']),
    ('Cónica', '10', ['LH altura de los ojos · P punto principal · D distancia', 'Frontal: perpendiculares al cuadro fugan a P']),
    ('Normalización', '11', ['A4 210 × 297 · gruesa vista, discontinua oculta, trazo y punto eje', 'Europeo: planta debajo, perfil izquierdo a la derecha · cotas en mm']),
    ('Diseño y CAD', '12', ['Necesidad → bocetos → croquis → CAD → prototipo → evaluación', 'Extrusión, revolución, booleanas, empalme, capas']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender el Dibujo Técnico I de 1.º de Bachillerato desde cero: trazados, polígonos, transformaciones, tangencias, diédrico, perspectivas, normalización y CAD.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
