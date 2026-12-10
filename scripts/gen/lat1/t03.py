from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['dominus (m.)', 'templum (n.)', 'dominī (pl.)', 'templa (pl.)'],
                 [('N', ['domin-us', 'templ-um', 'domin-i', 'templ-a']), ('V', ['domin-e', 'templ-um', 'domin-i', 'templ-a']), ('Ac', ['domin-um', 'templ-um', 'domin-os', 'templ-a']),
                  ('G', ['domin-i', 'templ-i', 'domin-orum', 'templ-orum']), ('D', ['domin-o', 'templ-o', 'domin-is', 'templ-is']), ('Ab', ['domin-o', 'templ-o', 'domin-is', 'templ-is'])],
                 w0=40, cw=104, rh=26, size=12.5, label='Segunda declinación')
    rows = [('bonus', 'masculino: como dominus', AC), ('bona', 'femenino: como rosa', C5), ('bonum', 'neutro: como templum', C2),
            ('Concordancia', 'el adjetivo copia género, número y caso del sustantivo', C4), ('puer, ager', 'nominativo en -er: puer, pueri; ager, agri', C3)]
    f2 = tabla(rows, x2=130, size=12, label='Adjetivos de la 2.ª y 1.ª declinación')
    return [('Segunda declinación', f1, 'Masculinos en -us (y -er) y neutros en -um. Regla de los neutros: nominativo, vocativo y acusativo son iguales, y en plural terminan en -a.'),
            ('Adjetivos 2-1-2', f2, 'bonus, bona, bonum: el masculino y el neutro se declinan por la 2.ª y el femenino por la 1.ª.')]


T = dict(
    n=3, id='segunda', titulo='La segunda declinación y los adjetivos de tres terminaciones', bloque='Morfología nominal', saberes=['A2', 'A5'],
    objetivo='Declinar los sustantivos masculinos y neutros de la segunda declinación, aplicar la regla del neutro, declinar y concordar los adjetivos de tres terminaciones y traducir oraciones con sustantivo y adjetivo.',
    flash=[
        '2.ª declinación: genitivo singular en -i. Masculinos en -us/-er; neutros en -um.',
        'Neutros: N = V = Ac; en plural, terminan en -a (templa, bella).',
        'Vocativo de los en -us: -e (domine, «¡oh, señor!»).',
        'Adjetivo de tres terminaciones: bonus, bona, bonum (2-1-2).',
        'Concordancia: el adjetivo va en el mismo género, número y caso que el sustantivo, aunque la terminación sea distinta (agricola bonus).',
    ],
    cero=[
        'La segunda declinación es la de palabras como dominus «señor» y templum «templo».',
        'Los adjetivos latinos cambian para acompañar al sustantivo, como en castellano «niño bueno, niña buena».',
        'Saber dos declinaciones ya permite traducir muchas oraciones.',
    ],
    fondo=[
        ('Masculinos y neutros', r'''<p>La <b>segunda declinación</b> tiene el genitivo singular en <b>-i</b>. Sus sustantivos son masculinos (dominus, -i «señor»; servus «esclavo»; amicus «amigo») y neutros (templum, -i «templo»; bellum «guerra»; oppidum «ciudad fortificada»), con pocos femeninos (nombres de árboles y algunas ciudades). Desinencias masculinas: N -us, V -e, Ac -um, G -i, D -o, Ab -o; plural N -i, V -i, Ac -os, G -orum, D -is, Ab -is. Los neutros cambian en N, V y Ac: -um en singular y -a en plural.</p>'''),
        ('Los nombres en -er', r'''<p>Algunos masculinos terminan en <b>-er</b> en el nominativo. Unos mantienen la e en toda la declinación: <i>puer, pueri</i> «niño»; otros la pierden: <i>ager, agri</i> «campo», <i>magister, magistri</i> «maestro». Por eso es tan importante mirar el <b>genitivo</b> del enunciado: da la raíz real. Lo mismo ocurre con los adjetivos: <i>liber, libera, liberum</i> «libre» frente a <i>pulcher, pulchra, pulchrum</i> «hermoso».</p>
<div class="box trap"><b>Cuidado</b> <i>Liber, libri</i> (m.) es «libro», pero <i>liber, libera, liberum</i> es «libre». El genitivo y el contexto las distinguen.</div>'''),
        ('La regla del neutro', r'''<p>En todas las declinaciones, los <b>neutros</b> tienen igual el nominativo, el vocativo y el acusativo, y en plural esos tres casos terminan siempre en <b>-a</b>. Es una regla de oro: si ves <i>templa</i>, no lo confundas con un femenino singular de la primera. Para saber si un neutro es sujeto o complemento directo, hay que mirar el verbo y el resto de la oración: <i>Templa alta sunt</i> «Los templos son altos» (sujeto); <i>Romani templa aedificant</i> «Los romanos construyen templos» (CD).</p>'''),
        ('Adjetivos y concordancia', r'''<p>Los adjetivos de <b>tres terminaciones</b> (bonus, bona, bonum; magnus, -a, -um; altus, -a, -um) se declinan por la 2.ª (masculino y neutro) y la 1.ª (femenino). El adjetivo <b>concuerda</b> con el sustantivo en género, número y caso, pero no necesariamente en terminación: <i>nauta bonus</i> «el buen marinero» (nauta es masculino de la 1.ª). El adjetivo puede ir delante o detrás del sustantivo, e incluso separado de él, lo que exige localizar la pareja que concuerda. Un adjetivo puede funcionar solo como sustantivo: <i>boni</i> «los buenos», <i>multa</i> «muchas cosas».</p>'''),
    ],
    reel='lat1-t3-segunda', sim=('declina', 'Declinador', 'Elige un sustantivo de cualquier declinación y un caso: verás la forma y practicarás reconocerla.'),
    ejemplos=[
        dict(t='Declinar con adjetivo', enun=r'''<p>Declina en acusativo y genitivo, singular y plural: <i>templum magnum</i> y <i>servus bonus</i>.</p>''',
             sol=r'''<p>Ac sg: templum magnum, servum bonum. G sg: templi magni, servi boni. Ac pl: <b>templa magna</b>, servos bonos. G pl: templorum magnorum, <b>servorum bonorum</b>.</p>'''),
        dict(t='Traducir', enun=r'''<p>Traduce: <i>Domini servis multa dona dant.</i></p>''',
             sol=r'''<p>Verbo <i>dant</i> (3.ª pl). Sujeto: <i>domini</i> (N pl). <i>servis</i>: D pl, CI. <i>multa dona</i>: Ac pl neutro, CD. → «<b>Los señores dan muchos regalos a los esclavos</b>».</p>'''),
        dict(t='Concordancia difícil', enun=r'''<p>Traduce: <i>Poetae Romani magnam gloriam habent.</i></p>''',
             sol=r'''<p><i>poetae Romani</i>: N pl masculino (poeta es masculino de la 1.ª y concuerda con Romani, de la 2.ª). <i>magnam gloriam</i>: Ac sg. → «<b>Los poetas romanos tienen gran gloria</b>».</p>'''),
    ],
    test=[
        dict(q='El genitivo singular de la segunda declinación termina en…', o=[
            ('-i', True, 'domini, templi.'),
            ('-ae', False, 'Es de la primera.'),
            ('-is', False, 'Es de la tercera.'),
            ('-us', False, 'Es de la cuarta.')]),
        dict(q='En un neutro, el nominativo y el acusativo plurales terminan en…', o=[
            ('-a', True, 'templa, bella.'),
            ('-i', False, 'Es el N pl masculino.'),
            ('-os', False, 'Es el Ac pl masculino.'),
            ('-is', False, 'Es D/Ab pl.')]),
        dict(q='«Nauta bonus» es correcto porque…', o=[
            ('El adjetivo concuerda en género, número y caso, aunque cambie la terminación', True, 'Nauta es masculino.'),
            ('Es un error: debería ser nauta bona', False, 'No: nauta es masculino.'),
            ('Bonus es femenino', False, 'No.'),
            ('No concuerda', False, 'Sí concuerda.')]),
        dict(q='El vocativo singular de «amicus» es…', o=[
            ('amice', True, 'Los en -us hacen -e.'),
            ('amicus', False, 'No.'),
            ('amici', False, 'No.'),
            ('amico', False, 'No.')]),
    ],
    trucos=['Mira el genitivo del enunciado: te da la declinación y la raíz.', 'Ante una forma en -a, piensa: ¿femenino singular o neutro plural?', 'Une con una línea cada adjetivo con su sustantivo antes de traducir.'],
    errores=['Concordar por la terminación y no por el género.', 'Confundir templa (neutro plural) con un femenino singular.', 'Olvidar que ager pierde la e: agri.'],
    videos=[('y-jB10zB_sA', 'Segunda declinación del latín', 'LatínOnline.es - Samuel González Ruiz')],
    mas=r'''<p>Busca lemas latinos de instituciones o ciudades y analiza sus sustantivos y adjetivos. Por ejemplo, <i>Citius, altius, fortius</i> (lema olímpico) son comparativos de adverbios; intenta averiguar de qué adjetivos vienen.</p>''',
)
