"""Páginas fijas de la guía de Biología (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Agua y sales', '01', ['Bioelementos primarios: C, H, O, N, P, S · agua polar → puentes de H',
                            'Ósmosis: el agua va al medio hipertónico · tampón de la sangre: bicarbonato']),
    ('Glúcidos y lípidos', '02', ['Maltosa (glc+glc), lactosa (gal+glc), sacarosa (glc+fru, no reductora)',
                                  'Almidón y glucógeno α; celulosa β · triglicérido = glicerina + 3 ácidos grasos (éster)']),
    ('Proteínas', '03', ['Enlace peptídico COOH–NH₂ · 4 niveles; la desnaturalización conserva la primaria',
                         'Km = [S] a Vmáx/2 · competitivo: ↑Km · no competitivo: ↓Vmáx']),
    ('Ácidos nucleicos', '04', ['Nucleótido = fosfato + pentosa + base · fosfodiéster 3′–5′',
                                'A=T (2 puentes), G≡C (3) · antiparalelas · Chargaff solo en ADN doble']),
    ('Célula', '05', ['Procariota: sin núcleo, 70S · eucariota: núcleo, orgánulos, 80S',
                      'Difusión simple, facilitada, activa (Na⁺/K⁺: 3 fuera, 2 dentro) · RER → Golgi → exocitosis']),
    ('Ciclo celular', '06', ['G1 → S (replica) → G2 → M · PMAT',
                             'Meiosis I separa homólogos, II cromátidas · sobrecruzamiento en profase I']),
    ('Catabolismo', '07', ['Glucólisis (citosol): 2 ATP + 2 NADH · Krebs (matriz) · cadena (crestas)',
                           'Respiración ≈ 30-32 ATP · fermentación 2 ATP (láctica, alcohólica)']),
    ('Fotosíntesis', '08', ['Luminosa (tilacoide): H₂O → O₂, ATP, NADPH · cíclica solo ATP',
                            'Calvin (estroma): RuBisCO fija CO₂ · 1 glucosa = 18 ATP + 12 NADPH']),
    ('Del gen a la proteína', '09', ['Replicación semiconservativa · Okazaki en la retardada · polimerasas 5′→3′',
                                     'AUG inicio; UAA, UAG, UGA parada · código universal y degenerado']),
    ('Mutaciones y herencia', '10', ['Silenciosa, de sentido erróneo, sin sentido, desplazamiento de lectura',
                                     'Aa × Aa → 3:1 · ligada al X: XᴬXᵃ portadora, XᵃY afectado']),
    ('Biotecnología', '11', ['Restricción corta, ligasa une, plásmido vector · transcriptasa inversa ARN → ADN',
                             'PCR 95 / 55 / 72 °C · copias = N₀ · 2ⁿ · CRISPR-Cas9 con ARN guía']),
    ('Inmunología', '12', ['B → células plasmáticas → anticuerpos · T CD8 matan · T CD4 coordinan',
                           'Vacuna: activa, memoria · suero: pasiva, inmediata · alergia: IgE, histamina']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar la Biología de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + examen tipo PAU', '✔ Test en cada tema']))
