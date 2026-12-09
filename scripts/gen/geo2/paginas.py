"""Páginas fijas de la guía de Geografía (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('España y la UE', '01', ['Municipios, 50 provincias, 17 CC. AA. + Ceuta y Melilla · Constitución 1978 · Murcia: uniprovincial, 45 municipios',
                              'CEE 1986 · cohesión: FEDER, FSE+, F. Cohesión · PAC · escala: real = mapa × denominador']),
    ('Relieve', '02', ['Herciniano (zócalo) → alpino (Pirineos, Béticas; fractura del zócalo) → Cuaternario (glaciares)',
                       'Meseta · rebordes · exteriores · depresiones Ebro y Guadalquivir · silíceo, calizo (Z), arcilloso, volcánico']),
    ('Clima', '03', ['Factores: latitud, situación, relieve, mar · Azores, borrascas atlánticas, DANA · mes seco: P < 2T',
                     'Oceánico > 800 mm · mediterráneo típico · continentalizado (amplitud > 18 °C) · seco < 300 mm · montaña · canario']),
    ('Aguas', '04', ['Cantábrica (cortos, regulares) · atlántica (largos) · mediterránea (irregulares; Ebro excepción) · ramblas',
                     'Regímenes: pluvial, nival, mixtos · trasvase Tajo-Segura 1979 · desalación, reutilización · Mar Menor: eutrofización']),
    ('Vegetación', '05', ['Caducifolio (haya, roble) · perennifolio (encina, alcornoque) · maquia, garriga, estepa · laurisilva',
                          'Cliserie · 16 parques nacionales · Natura 2000 · Sierra Espuña, Calblanque, Salinas de San Pedro']),
    ('Riesgos', '06', ['Riesgo = peligro × exposición × vulnerabilidad · inundaciones (1879, 2019) · Lorca 2011 · sequía',
                       'Desertificación · cambio climático: mitigación y adaptación · desarrollo sostenible, ODS']),
    ('Población', '07', ['TBN, TBM (‰) · crec. natural = TBN − TBM · real = natural + migratorio · ICF (relevo 2,1)',
                         'España 2024: ICF 1,10, esperanza de vida 84 · pirámides progresiva, estacionaria, regresiva']),
    ('Migraciones', '08', ['América (→1930) · éxodo rural (1950-75) · Europa (1960-75) · inmigración (desde 2000)',
                           'Densidad = hab/km² (España ≈ 97) · España vaciada < 10 hab/km²']),
    ('Ciudad', '09', ['Urbano > 10 000 hab · etapas preindustrial, industrial, postindustrial · emplazamiento ≠ situación',
                      'Plano irregular, ortogonal, radiocéntrico · casco, ensanche, periferia · jerarquía y ejes urbanos']),
    ('Espacio rural', '10', ['Parcela (openfield, bocage) · propiedad (latifundio, minifundio) · poblamiento · secano/regadío',
                             'Oceánico, interior, litoral regadío, montaña, canario · PAC · acuicultura']),
    ('Industria y energía', '11', ['XIX: Cataluña, País Vasco · 1959 · reconversión 1975-85 · CEE 1986',
                                   'Escombreras (energía), Cartagena (naval), agroalimentaria · renovables > 50 % de la electricidad']),
    ('Servicios', '12', ['Terciarización ≈ 3/4 del empleo · red radial → corredores · AVE Murcia 2022 · Corvera 2019',
                         'Turismo ≈ 94 M (2024) · IFT = plazas / hab × 100 · desequilibrios y cohesión']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar la Geografía de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + 2 exámenes tipo PAU', '✔ Test en cada tema']))
