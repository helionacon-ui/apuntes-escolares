"""Páginas fijas de la guía de Lengua Castellana y Literatura II (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Variedades', '01', ['Diacrónica (tiempo) · diatópica (lugar) · diastrática (nivel) · diafásica (situación)',
                          'Adecuación: registro formal en el examen']),
    ('Comprensión', '02', ['Tema: sintagma nominal, asunto + enfoque',
                           'Resumen: ¼–⅓, objetivo, con conectores · Estructura: analizante, sintetizante, encuadrada']),
    ('Argumentación', '03', ['Autoridad, datos, ejemplo, causa-efecto, analogía, refutación',
                             'Opinión: tesis → 2 argumentos → contraargumento → conclusión']),
    ('Cohesión', '04', ['Anáfora, catáfora, deixis · sinonimia, hiperonimia, campo semántico',
                        'Conectores: adición, oposición, causa, consecuencia, conclusión']),
    ('Léxico', '05', ['Derivación · composición · parasíntesis (en-trist-ecer) · siglas, acrónimos',
                      'Definir: misma categoría, sin la familia de la palabra']),
    ('Morfología', '06', ['Con sustantivo: determinante; solo: pronombre',
                          'Verbo: persona, número, tiempo, modo, aspecto, voz · «que»: relativo si = el cual']),
    ('Oración simple', '07', ['CD → lo/la · CI → le · Atributo → lo (ser, estar, parecer) · CRég: preposición exigida',
                              '«Se»: reflexivo, recíproco, «le», pasiva refleja, impersonal, pronominal']),
    ('Compuesta I', '08', ['Coordinadas: copulativas, disyuntivas, adversativas, explicativas',
                           'Sustantivas: → «eso» · S, CD, Atrib, CRég, CN, CAdj']),
    ('Compuesta II', '09', ['Relativas: el relativo tiene función · especificativas / explicativas',
                            'Causal, final, condicional, concesiva (a pesar de eso), consecutiva, comparativa']),
    ('Hernández', '10', ['Perito en lunas (1933) · El rayo que no cesa (1936) · Vientos del pueblo (1937)',
                         'Medir: sinalefa · aguda +1 · esdrújula −1 · soneto ABBA ABBA CDC DCD']),
    ('Bernarda Alba', '11', ['1936, tres actos · autoritarismo, honra, deseo, libertad',
                             'Negro, blanco, verde · bastón · «¡Silencio!»']),
    ('Narrativa', '12', ['Nada (1945): Andrea, Aribau, posguerra, 1.ª persona',
                         'Crónica (1981): Santiago Nasar, gemelos Vicario, narrador testigo, prolepsis']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar Lengua Castellana y Literatura II desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + 2 exámenes tipo PAU', '✔ Test en cada tema']))
