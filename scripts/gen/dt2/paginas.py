"""Páginas fijas de la guía de Dibujo Técnico II (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Potencia y eje radical', '01', ['Pot = PA·PB = d² − r² = PT² · interior: negativa',
                                      'Eje radical ⊥ O₁O₂; secantes: por los cortes; exteriores: circunferencia auxiliar · centro radical']),
    ('Tangencias', '02', ['PPR: M = AB ∩ r; MT = √(MA·MB) · PPC: centro radical con auxiliar',
                          'PRR: bisectriz + simétrico P′ → PPR · tangencia: centros y punto alineados']),
    ('Inversión', '03', ['OP·OP′ = k · puntos dobles: r = √k · pares inversos concíclicos',
                         'Recta por O → sí misma · recta ↔ circunferencia por O · conserva ángulos']),
    ('Homología y afinidad', '04', ['Puntos homólogos alineados con O · rectas homólogas se cortan en el eje',
                                    'Afinidad: centro impropio · pirámide → homología · prisma → afinidad']),
    ('Cónicas', '05', ['Elipse: PF₁ + PF₂ = 2a, a² = b² + c² · hipérbola: |PF₁ − PF₂| = 2a, c² = a² + b²',
                       'Tangente: bisectriz exterior (elipse), interior (hipérbola) · focal: r = 2a · principal: r = a']),
    ('Diédrico I', '06', ['Cota (alzado) · alejamiento (planta) · trazas H y V · plano: α₁, α₂',
                          'Abatir: charnela α₁, afinidad · girar: cota fija · cambio vertical: cota fija']),
    ('Diédrico II', '07', ['Planos: une α₁∩β₁ con α₂∩β₂ · recta-plano: proyectante auxiliar',
                           'r ⊥ α: r′ ⊥ α₁, r″ ⊥ α₂ · distancias = perpendicular + VM']),
    ('Poliedros', '08', ['Tetraedro h = 0,816a · cubo: diagonal a√3 · octaedro: diagonal a√2',
                         'Euler: C + V = A + 2 · sección del cubo ⊥ diagonal: hexágono']),
    ('Superficies', '09', ['Puntos: generatrices (cono, cilindro), paralelos (esfera)',
                           'Esfera: r = √(R² − d²) · cono: θ = 360°·r/g · cilindro oblicuo: elipse']),
    ('Axonometría', '10', ['Isométrica: 120°, coef. 0,816 · u² + v² + w² = 2',
                           'Caballera: XZ en VM, y a 135° con 0,5 · militar: planta en VM']),
    ('Perspectiva cónica', '11', ['LT, LH (ojos), P principal, D distancia = VP',
                                  'Paralelas → mismo punto de fuga · alturas en el cuadro']),
    ('Normalización', '12', ['Europeo: planta debajo, perfil izq. a la derecha · escala = dibujo : real',
                             'Cotas en mm sin unidad, una vez · rayado fino a 45° · A4 = 210 × 297']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar el Dibujo Técnico II de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + examen tipo PAU', '✔ Test en cada tema']))
