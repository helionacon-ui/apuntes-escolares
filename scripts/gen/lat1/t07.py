from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Perfecto', 'Pluscuamp.', 'Fut. perf.'], [('1.ª sg', ['amav-i', 'amav-eram', 'amav-ero']), ('2.ª sg', ['amav-isti', 'amav-eras', 'amav-eris']), ('3.ª sg', ['amav-it', 'amav-erat', 'amav-erit']),
                                                         ('1.ª pl', ['amav-imus', 'amav-eramus', 'amav-erimus']), ('2.ª pl', ['amav-istis', 'amav-eratis', 'amav-eritis']), ('3.ª pl', ['amav-erunt', 'amav-erant', 'amav-erint'])],
                 w0=60, cw=110, rh=25, size=12.5, label='Tema de perfecto de amo')
    rows = [('Personales', 'ego, tu, nos, vos; se (reflexivo)', AC), ('Posesivos', 'meus, tuus, suus, noster, vester', C2), ('Anafórico', 'is, ea, id «él, ella, ello; ese»', C3),
            ('Demostrativos', 'hic «este», iste «ese», ille «aquel»', C4), ('Relativo', 'qui, quae, quod «que, el cual, quien»', C5), ('Genitivo y dativo', 'muchos hacen -ius y -i: illius, illi', C6)]
    f2 = tabla(rows, x2=124, size=12, label='Pronombres')
    return [('Tema de perfecto', f1, 'El tema de perfecto sale de la 4.ª forma del enunciado (amavi → amav-). Con él se forman perfecto, pluscuamperfecto y futuro perfecto.'),
            ('Pronombres', f2, 'El relativo concuerda con su antecedente en género y número, pero su caso depende de su función dentro de la oración de relativo.')]


T = dict(
    n=7, id='perfecto', titulo='El tema de perfecto y los pronombres', bloque='Morfología verbal y pronominal', saberes=['A4', 'A3', 'A5'],
    objetivo='Formar y traducir el perfecto, el pluscuamperfecto y el futuro perfecto de indicativo activo, reconocer los principales pronombres (personales, posesivos, demostrativos y relativo) y traducir oraciones de relativo sencillas.',
    flash=[
        'Tema de perfecto: 4.ª forma del enunciado sin -i (amavi → amav-; rexi → rex-).',
        'Perfecto: -i, -isti, -it, -imus, -istis, -erunt. «amé / he amado».',
        'Pluscuamperfecto: -eram, -eras, -erat… «había amado». Futuro perfecto: -ero, -eris, -erit… «habré amado».',
        'Pronombres: ego, tu; is, ea, id; hic, haec, hoc; ille, illa, illud; qui, quae, quod.',
        'El relativo concuerda en género y número con el antecedente; su caso lo da su función.',
    ],
    cero=[
        'El perfecto sirve para acciones terminadas: «llegué, vi, vencí».',
        'Para formarlo hay que fijarse en la cuarta forma del enunciado del verbo.',
        'Los pronombres sustituyen o señalan nombres, igual que «yo, este, aquel, que» en castellano.',
    ],
    fondo=[
        ('El tema de perfecto', r'''<p>El <b>tema de perfecto</b> se obtiene quitando la -i final a la 4.ª forma del enunciado: amavi → <b>amav-</b>; monui → <b>monu-</b>; rexi → <b>rex-</b>; audivi → <b>audiv-</b>; fui → <b>fu-</b> (de sum). En la 3.ª conjugación los perfectos son muy variados (rego → rexi; duco → duxi; capio → cepi; vinco → vici) y hay que aprenderlos con el enunciado. Sobre este tema se forman tres tiempos de indicativo activo, con las mismas terminaciones en todas las conjugaciones.</p>'''),
        ('Perfecto, pluscuamperfecto y futuro perfecto', r'''<p>El <b>perfecto</b> (desinencias propias: -i, -isti, -it, -imus, -istis, -erunt) expresa una acción acabada: «amé» o «he amado». La frase de César <i>Veni, vidi, vici</i> «Llegué, vi, vencí» son tres perfectos (de venio, video y vinco). El <b>pluscuamperfecto</b> se forma con el tema + -eram, -eras, -erat… (como el imperfecto de sum): <i>amaveram</i> «había amado». El <b>futuro perfecto</b>, con el tema + -ero, -eris, -erit, -erimus, -eritis, -erint: <i>amavero</i> «habré amado». El infinitivo de perfecto es tema + -isse: <i>amavisse</i> «haber amado».</p>
<div class="box trap"><b>Cuidado</b> <i>regit</i> (presente) y <i>rexit</i> (perfecto) solo se distinguen por el tema. Mira bien la raíz antes de la desinencia.</div>'''),
        ('Pronombres personales, posesivos y demostrativos', r'''<p>Los <b>personales</b> de 1.ª y 2.ª persona son ego «yo» (me, mei, mihi, me), tu «tú» (te, tui, tibi, te), nos y vos. Para la 3.ª persona se usa el <b>reflexivo</b> se, sui, sibi (cuando se refiere al sujeto) o el anafórico <b>is, ea, id</b> (cuando se refiere a otro). Los <b>posesivos</b> se declinan como adjetivos: meus, tuus, suus (reflexivo), noster, vester. Los <b>demostrativos</b> señalan: hic, haec, hoc «este»; iste, ista, istud «ese»; ille, illa, illud «aquel». Muchos pronombres tienen el genitivo singular en <b>-ius</b> y el dativo en <b>-i</b>: eius, huius, illius; ei, huic, illi.</p>'''),
        ('El relativo', r'''<p>El pronombre relativo <b>qui, quae, quod</b> introduce una oración subordinada que funciona como un adjetivo y complementa a un sustantivo, su <b>antecedente</b>. Concuerda con él en <b>género y número</b>, pero su <b>caso</b> depende de la función que cumple dentro de su propia oración: <i>Puella quam vides soror mea est</i> «La niña a la que ves es mi hermana»: <i>quam</i> es femenino singular como <i>puella</i>, pero acusativo porque es el CD de <i>vides</i>. Para traducir, busca el antecedente, delimita la oración de relativo (empieza en el relativo y suele acabar en su verbo) y tradúcela aparte.</p>'''),
    ],
    reel='lat1-t7-perfecto', sim=('perfecto', 'Perfecto y pronombres', 'Identifica tiempos del tema de perfecto y pronombres en frases cortas: elige el análisis o la traducción correcta.'),
    ejemplos=[
        dict(t='Analizar perfectos', enun=r'''<p>Analiza y traduce: <i>rexerunt, monueras, audivit, fuerimus</i>.</p>''',
             sol=r'''<p><i>rexerunt</i>: 3.ª pl perfecto de rego, «gobernaron». <i>monueras</i>: 2.ª sg pluscuamperfecto de moneo, «habías aconsejado». <i>audivit</i>: 3.ª sg perfecto de audio, «oyó». <i>fuerimus</i>: 1.ª pl futuro perfecto de sum, «habremos sido».</p>'''),
        dict(t='Relativo', enun=r'''<p>Traduce: <i>Oppidum quod Romani ceperunt magnum erat.</i></p>''',
             sol=r'''<p>Antecedente <i>oppidum</i> (neutro sg). <i>quod</i>: neutro sg, Ac, CD de <i>ceperunt</i> (perfecto de capio). Principal: <i>Oppidum magnum erat</i>. → «<b>La ciudad que tomaron los romanos era grande</b>».</p>'''),
        dict(t='Reflexivo o no', enun=r'''<p>Diferencia: <i>Marcus suum librum legit</i> / <i>Marcus eius librum legit</i>.</p>''',
             sol=r'''<p><i>suum</i> es reflexivo: «Marco lee <b>su (propio)</b> libro». <i>eius</i> remite a otra persona: «Marco lee el libro <b>de él</b> (de otro)».</p>'''),
    ],
    test=[
        dict(q='El tema de perfecto de «duco, ducis, ducere, duxi, ductum» es…', o=[
            ('dux-', True, 'De duxi.'),
            ('duc-', False, 'Ese es el de presente.'),
            ('duct-', False, 'Es el de supino.'),
            ('ducer-', False, 'No.')]),
        dict(q='«Amaverant» es…', o=[
            ('3.ª pl pluscuamperfecto: «habían amado»', True, 'Tema de perfecto + -erant.'),
            ('3.ª pl imperfecto', False, 'Sería amabant.'),
            ('3.ª pl perfecto', False, 'Sería amaverunt.'),
            ('3.ª pl futuro perfecto', False, 'Sería amaverint.')]),
        dict(q='En «Liber quem legis meus est», quem está en acusativo porque…', o=[
            ('Es CD de legis', True, 'El caso depende de su función.'),
            ('Concuerda en caso con liber', False, 'Solo concuerda en género y número.'),
            ('Es sujeto', False, 'No.'),
            ('Todos los relativos van en acusativo', False, 'No.')]),
        dict(q='«Illius» es…', o=[
            ('Genitivo singular de ille', True, 'Terminación -ius.'),
            ('Nominativo plural', False, 'No.'),
            ('Dativo plural', False, 'No.'),
            ('Un adverbio', False, 'No.')]),
    ],
    trucos=['Aprende los verbos con su enunciado completo: el perfecto no se adivina.', 'Perfecto: -isti y -erunt son inconfundibles.', 'Relativo: género y número del antecedente, caso de su función.'],
    errores=['Formar el perfecto desde el tema de presente.', 'Poner al relativo el caso de su antecedente.', 'Traducir suus siempre como «su» sin mirar a quién se refiere.'],
    videos=[('0XSmqDrl5bw', 'Pretérito perfecto de indicativo en latín', 'LAURA LAMATA')],
    mas=r'''<p>Lee frases célebres en perfecto: <i>Veni, vidi, vici</i> (César), <i>Alea iacta est</i> «La suerte está echada» (que es pasiva) o <i>Vixit</i> «vivió», que aparece en muchas inscripciones funerarias. Busca alguna en el Museo Arqueológico de Cartagena.</p>''',
)
