"""Páginas fijas de la guía de Inglés (2.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Be / have got', '01', ['I’m, he’s, we’re · edad y estados con be', 'I’ve got, he’s got · Has she got…? No, she hasn’t']),
    ('Present simple', '02', ['he plays, watches, studies, has', 'don’t / doesn’t + base · adverbio antes del verbo']),
    ('Present continuous', '03', ['am / is / are + -ing · now, look!, listen!', 'like, know, want: sin -ing']),
    ('Quantity', '04', ['there is / there are · some (+) / any (− ?)', 'many + contable · much + incontable · a lot of']),
    ('Past (I)', '05', ['was / were · -ed: /t/, /d/, /ɪd/', 'studied, stopped · didn’t + base · Did you…?']),
    ('Past (II)', '06', ['went, saw, bought, ate, took, made', 'first, then, after that, finally']),
    ('Compare', '07', ['-er / the -est · more / the most · than', 'good-better-best · bad-worse-worst · as … as']),
    ('Modals', '08', ['can / could · must / mustn’t · should', 'mustn’t = prohibido · don’t have to = no hace falta']),
    ('Future', '09', ['going to: plan, evidencia · will: decisión, promesa', 'present continuous: citas · won’t']),
    ('Pronouns', '10', ['me, him, her, us, them · mine, yours · Ana’s', 'at 8, on Monday, in July · next to, between, opposite']),
    ('Vocabulary', '11', ['first, second, third, twelfth · the 3rd of May', 'half past, quarter to · library = biblioteca']),
    ('Writing', '12', ['Hi… / Love, · un párrafo por idea', 'and, but, because, so · revisa -s y pasados']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Inglés de 2.º de ESO (niveles A1 y A2): be y have got, presentes, cantidades, pasado regular e irregular, comparativos, modales, futuro, pronombres y preposiciones, vocabulario básico y escritura de descripciones y correos.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
