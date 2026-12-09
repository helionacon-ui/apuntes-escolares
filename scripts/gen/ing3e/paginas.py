"""Páginas fijas de la guía de Inglés (3.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Present', '01', ['Simple: rutinas, -s en 3.ª persona, do/does', 'Continuous: am/is/are + -ing; stative verbs sin -ing']),
    ('Past', '02', ['Simple: -ed / irregulares, did + inf.', 'Continuous: was/were + -ing · used to + inf.']),
    ('Present perfect', '03', ['have/has + participio · ever, never, just, already, yet', 'for + duración · since + inicio · fecha → past simple']),
    ('Future', '04', ['will: decisión, predicción, promesa · going to: plan, evidencia', 'Present continuous: citas · present simple: horarios · when + present']),
    ('Compare', '05', ['-er/-est · more/most · good-better-best · as…as', 'many/much/a lot of · too + adj · adj + enough']),
    ('Modals', '06', ['must/have to · mustn’t ≠ don’t have to · should', 'must be / might be / can’t be']),
    ('Conditionals', '07', ['0: present-present · 1: present-will · 2: past-would', '3: had + part.-would have + part. · unless · I wish + past']),
    ('Passive', '08', ['be + participio en el tiempo de la activa', 'by + agente si importa · have something done']),
    ('Relatives', '09', ['who, which, that, whose, where, when', 'Non-defining: comas, sin that · omitir si es objeto']),
    ('Reported', '10', ['say / tell sb · tiempos un paso atrás', 'ask if / wh- sin inversión · tell sb (not) to + inf.']),
    ('Vocabulary', '11', ['-ness, -tion, -ful, -less, -ly · un-, dis-, im-', 'enjoy + -ing · decide + to · actually = en realidad']),
    ('Writing', '12', ['Informal: Hi… Love, · Formal: Dear Sir or Madam… Yours faithfully,', 'Essay: intro, reasons, other view, conclusion · linkers']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Inglés de 3.º de ESO (niveles A2 y B1): tiempos verbales, modales, condicionales, pasiva, relativo, estilo indirecto, vocabulario y escritura de correos, historias y textos de opinión.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
