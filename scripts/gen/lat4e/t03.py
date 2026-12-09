from svgs import *
from ._fig import rejilla


def figs():
    f1 = rejilla(['dominus (m.)', 'templum (n.)'], [('N', ['domin-us / -i', 'templ-um / -a']), ('V', ['domin-e / -i', 'templ-um / -a']), ('Ac', ['domin-um / -os', 'templ-um / -a']),
                                                    ('G', ['domin-i / -orum', 'templ-i / -orum']), ('D', ['domin-o / -is', 'templ-o / -is']), ('Ab', ['domin-o / -is', 'templ-o / -is'])],
                 w0=44, cw=150, rh=26, size=12.5, label='Segunda declinación (singular / plural)')
    f2 = rejilla(['Masculino', 'Femenino', 'Neutro'], [('bonus', ['bonus', 'bona', 'bonum']), ('Como', ['dominus', 'rosa', 'templum']), ('Ejemplo', ['amicus bonus', 'puella bona', 'templum bonum'])],
                 w0=70, cw=115, rh=28, size=12, label='Adjetivos de tres terminaciones')
    return [('Segunda declinación', f1, 'Masculinos en -us (y -er) y neutros en -um.'),
            ('Adjetivos', f2, 'El adjetivo concuerda con el sustantivo en género, número y caso.')]


T = dict(
    n=3, id='segunda', titulo='La segunda declinación y los adjetivos', bloque='El texto latino', saberes=['A2'],
    objetivo='Declinar sustantivos masculinos y neutros de la segunda declinación, aplicar la regla del neutro y concertar adjetivos de tres terminaciones.',
    flash=[
        'Segunda declinación: genitivo singular en -i (dominus, domini).',
        'Masculinos en -us y -er (puer, ager); neutros en -um (templum).',
        'Regla del neutro: nominativo = vocativo = acusativo; en plural acaban en -a.',
        'Adjetivos de tres terminaciones: bonus, bona, bonum.',
        'Concordancia: mismo género, número y caso que el sustantivo.',
    ],
    cero=[
        'Hay más grupos de palabras con terminaciones distintas.',
        'La segunda declinación tiene muchos masculinos y neutros.',
        'Los adjetivos cambian de forma para concordar.',
    ],
    fondo=[
        ('Masculinos', r'''<p>Se reconocen por el genitivo en <b>-i</b>: <i>dominus, domini</i> (señor), <i>amicus, amici</i> (amigo), <i>populus, populi</i> (pueblo). Algunos acaban en <b>-er</b>: <i>puer, pueri</i> (niño), <i>ager, agri</i> (campo). El vocativo de los terminados en -us acaba en <b>-e</b>: <i>Brute</i>.</p>'''),
        ('Neutros', r'''<p>Acaban en <b>-um</b>: <i>templum</i> (templo), <i>bellum</i> (guerra), <i>oppidum</i> (ciudad fortificada). <b>Regla del neutro</b>: el nominativo, el vocativo y el acusativo son iguales, y en plural terminan en <b>-a</b>: <i>templa</i>. Por eso, en «templa vident», el contexto dice si <i>templa</i> es sujeto o complemento.</p>'''),
        ('Adjetivos', r'''<p>Los adjetivos de tres terminaciones se declinan como la segunda (masculino y neutro) y la primera (femenino): <i>bonus, bona, bonum</i>; <i>magnus, -a, -um</i> (grande); <i>pulcher, pulchra, pulchrum</i> (hermoso). Concuerdan con el sustantivo en género, número y caso, aunque no tengan la misma terminación: <i>agricola bonus</i> (el buen agricultor).</p>
<div class="box trap"><b>Cuidado</b> Concordar no es rimar: «nauta bonus» es correcto porque nauta es masculino.</div>'''),
    ],
    reel='la4-t3-segunda', sim=('declina', 'Declinador', 'Elige un sustantivo de cualquier declinación y un caso: verás la forma y practicarás reconocerla.'),
    ejemplos=[
        dict(t='Declinar', enun='Escribe el acusativo plural de amicus y de bellum.',
             sol='<p><i>amicos</i> y <i>bella</i> (neutro: plural en -a).</p><p class="sol-ok">amicos, bella.</p>'),
        dict(t='Concordancia', enun='Concierta magnus con insula (f.), populus (m.) y oppidum (n.).',
             sol='<p><i>magna insula</i>, <i>magnus populus</i>, <i>magnum oppidum</i>.</p><p class="sol-ok">Mismo género.</p>'),
        dict(t='Traducir', enun='Traduce: Domini servi in agro laborant.',
             sol='<p><i>laborant</i>: trabajan. Sujeto <i>servi</i>; <i>domini</i>, genitivo: «del señor»; <i>in agro</i>: en el campo. «Los esclavos del señor trabajan en el campo.»</p><p class="sol-ok">Los esclavos del señor trabajan en el campo.</p>'),
    ],
    test=[
        dict(q='La segunda declinación tiene el genitivo singular en…', o=[
            ('-i', True, 'Dominus, domini.'),
            ('-ae', False, 'Primera.'),
            ('-is', False, 'Tercera.'),
            ('-ei', False, 'Quinta.')]),
        dict(q='El nominativo plural de templum es…', o=[
            ('templa', True, 'Regla del neutro.'),
            ('templi', False, 'Es genitivo singular.'),
            ('templos', False, 'Eso es castellano.'),
            ('templum', False, 'Singular.')]),
        dict(q='«Puella pulchra» concuerda porque ambas son…', o=[
            ('femenino, singular, nominativo', True, 'Género, número y caso.'),
            ('de la misma declinación siempre', False, 'No es necesario.'),
            ('neutras', False, 'No.'),
            ('plurales', False, 'No.')]),
        dict(q='El vocativo singular de Brutus es…', o=[
            ('Brute', True, '-us → -e.'),
            ('Brutus', False, 'Es el nominativo.'),
            ('Bruti', False, 'Genitivo.'),
            ('Bruto', False, 'Dativo o ablativo.')]),
    ],
    trucos=['Neutro: tres casos iguales, plural en -a.', 'Genitivo en -i → segunda.', 'Concordar = mismo género, número y caso.'],
    errores=['Hacer el plural neutro en -i.', 'Exigir la misma terminación al adjetivo.', 'Olvidar el vocativo en -e.'],
    videos=[('pFl6OtpGRhQ', 'Repaso general de las declinaciones', 'LatínOnline.es')],
    mas=r'''<p>Busca palabras castellanas que vengan de neutros latinos de la segunda: templo, foro, museo… ¿qué significaban en latín?</p>''',
)
