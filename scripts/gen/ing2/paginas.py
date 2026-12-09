"""Páginas fijas de la guía de Lengua Extranjera II: Inglés (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Reading', '01', ['Skim → preguntas → scan → cita corta y exacta',
                       'few (casi nadie) ≠ a few (algunos) · rarely, no longer, still, only']),
    ('Paraphrase', '02', ['Sinónimo + cambio de categoría + pasiva/activa',
                          'Nunca 3 palabras seguidas del texto · 10–15 palabras']),
    ('Vocabulary', '03', ['n. -tion -ment -ness -ity · adj. -ful -less -ous -able · adv. -ly',
                          'actually = en realidad · sensible = sensato · career = carrera profesional']),
    ('Tenses', '04', ['ago → past simple · since/for/yet → present perfect',
                      'by the time → past perfect · going to = plan/evidencia']),
    ('Conditionals', '05', ['1: if + present, will · 2: if + past, would · 3: if + had done, would have done',
                            'unless = if not · I wish + past / past perfect / would']),
    ('Passive', '06', ['be (mismo tiempo) + participio · It is said that… = He is said to…',
                       'have something done = me lo hacen']),
    ('Reported', '07', ['is → was · will → would · has done → had done · tomorrow → the next day',
                        'asked if/where + orden afirmativo · suggest/deny + -ing · told me (not) to']),
    ('Relatives', '08', ['who · which · that (no con comas) · whose · where · when',
                         'Relativo objeto en especificativa → se puede omitir']),
    ('Modals', '09', ["mustn't = prohibido · don't have to = no hace falta",
                      "must > may/might > can't · must have / should have + participio"]),
    ('Use of English', '10', ['although + oración · despite + sustantivo/-ing · however entre frases',
                              'preposición + -ing · enjoy/avoid + -ing · want/decide + to']),
    ('Essay', '11', ['Intro · body 1 · body 2 · conclusion · 150–175 palabras',
                     'Sin contracciones · moreover, however, as a result, in conclusion']),
    ('Formal email', '12', ['Dear Sir or Madam → Yours faithfully · Dear Ms X → Yours sincerely',
                            'I am writing to… · I would be grateful if… · I look forward to hearing from you.']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar el Inglés de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + examen tipo PAU', '✔ Test en cada tema']))
