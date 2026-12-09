"""Páginas fijas de la guía de Lengua Extranjera I: Inglés (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Present', '01', ['work / am working / have worked / have been working', 'since + punto · for + periodo · already, yet, just, ever']),
    ('Narrative', '02', ['was doing (fondo) + did (acción) + had done (antes)', 'used to (hábitos y estados) · would (solo acciones)']),
    ('Future', '03', ['will (decisión, predicción) · going to (plan, pruebas)', 'present continuous (cita) · will be doing · will have done']),
    ('Vocabulary', '04', ['-tion -ment -ness · -ful -less -able · -ise -en · -ly', 'actually = en realidad · sensible = sensato · make a mistake']),
    ('Compare', '05', ['-er/-est · more/most · good-better-best', 'many/few (contables) · much/little (incontables)']),
    ('Modals', '06', ['must/have to · mustn’t · don’t have to · should', 'must be / might be / can’t be · should have done']),
    ('Conditionals', '07', ['If + present, will · If + past, would · If + had done, would have done', 'unless = if not · I wish + past / past perfect']),
    ('Passive', '08', ['be + participio en todos los tiempos', 'have something done · It is said that…']),
    ('Relatives', '09', ['who · which · that · whose · where · when', 'Con comas: sin that y sin omitir']),
    ('Reported', '10', ['am → was · will → would · did/have done → had done', 'asked if / where … · told me (not) to …']),
    ('Use of English', '11', ['enjoy/avoid + -ing · want/decide + to · prep + -ing', 'although + oración · despite + nombre/-ing']),
    ('Writing', '12', ['Essay: intro + 2 argumentos + conclusión', 'Dear Sir or Madam → Yours faithfully · Dear Ms X → Yours sincerely']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para afianzar el inglés de 1.º de Bachillerato (nivel B1+) desde cero, con la base de gramática, vocabulario y escritura que pedirá 2.º.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
