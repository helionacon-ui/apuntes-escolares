from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['m.', 'f.', 'n.', 'm. pl', 'f. pl', 'n. pl']
    filas = [('N', ['qui', 'quae', 'quod', 'qui', 'quae', 'quae']), ('Ac', ['quem', 'quam', 'quod', 'quos', 'quas', 'quae']), ('G', ['cuius', 'cuius', 'cuius', 'quorum', 'quarum', 'quorum']),
             ('D', ['cui', 'cui', 'cui', 'quibus', 'quibus', 'quibus']), ('Ab', ['quo', 'qua', 'quo', 'quibus', 'quibus', 'quibus'])]
    f1 = rejilla(cab, filas, w0=40, cw=66, label='El pronombre relativo qui, quae, quod')
    rows = [('ego, tu, nos, vos', 'personales: yo, tú, nosotros, vosotros', AC), ('sui, sibi, se', 'reflexivo de 3.ª persona: de sí, a sí, se', C2),
            ('hic, haec, hoc', 'este (cerca del que habla)', C3), ('iste, ista, istud', 'ese', C4), ('ille, illa, illud', 'aquel; también «él»', C5),
            ('is, ea, id', 'anafórico: él, ella, ello; ese', C6), ('ipse, ipsa, ipsum', 'mismo (enfático)', MU), ('idem, eadem, idem', 'el mismo', AC),
            ('quis, quid', 'interrogativo: ¿quién?, ¿qué?', C2)]
    f2 = tabla(rows, x2=160, size=12, label='Pronombres personales, demostrativos e interrogativos')
    return [('El relativo', f1, 'Concuerda con su antecedente en género y número; el caso depende de su función en la oración de relativo.'),
            ('Los demás pronombres', f2, 'Los demostrativos tienen genitivo singular en -ius y dativo en -i en los tres géneros (illius, illi).')]


T = dict(
    n=3, id='pronombres', titulo='Los pronombres', bloque='Morfología', saberes=['A1', 'A3'],
    objetivo='Reconocer y traducir los pronombres personales, reflexivos, demostrativos, anafóricos, relativos e interrogativos, con atención especial al relativo y a la concordancia con su antecedente.',
    flash=[
        'Personales: ego, tu, nos, vos; la 3.ª persona se suple con is, ea, id o con el reflexivo sui, sibi, se.',
        'Demostrativos: hic (este), iste (ese), ille (aquel); anafórico is, ea, id; enfático ipse; idem «el mismo».',
        'Genitivo singular en -ius y dativo en -i: illius, illi; huius, huic; eius, ei.',
        'Relativo qui, quae, quod: concuerda con el antecedente en género y número; el caso según su función.',
        'Interrogativos quis, quid; indefinidos aliquis, quidam, nemo, nihil, quisque.',
    ],
    cero=[
        'Los pronombres sustituyen a un nombre o lo señalan: «este», «aquel», «quien».',
        'En latín, como los nombres, se declinan: cada forma te dice su función.',
        'El relativo es la puerta de muchas oraciones subordinadas: aprende su tabla de memoria.',
    ],
    fondo=[
        ('Personales y reflexivos', r'''<p><b>Ego</b> (me, mei, mihi, me) y <b>tu</b> (te, tui, tibi, te); plural <b>nos</b> (nos, nostri/nostrum, nobis) y <b>vos</b> (vos, vestri/vestrum, vobis). Como sujeto casi no se usan, porque la desinencia verbal ya indica la persona: cuando aparecen, son enfáticos. Con <i>cum</i> se posponen: <i>mecum</i>, «conmigo». La 3.ª persona no tiene personal propio: se usa el <b>reflexivo</b> <i>sui, sibi, se</i> cuando se refiere al sujeto (<i>se defendit</i>, «se defiende») y el anafórico <i>is, ea, id</i> cuando se refiere a otro. Los posesivos son adjetivos: <i>meus, tuus, suus, noster, vester</i>.</p>'''),
        ('Demostrativos y anafóricos', r'''<p><b>Hic, haec, hoc</b> señala lo cercano («este»); <b>iste, ista, istud</b>, lo cercano al oyente («ese», a veces despectivo); <b>ille, illa, illud</b>, lo lejano («aquel»); en latín tardío dio el artículo y el pronombre «él». <b>Is, ea, id</b> remite a algo ya dicho; su genitivo <i>eius</i> se traduce a menudo por «su» (de él, de ella). <b>Ipse, ipsa, ipsum</b> («mismo, en persona») y <b>idem, eadem, idem</b> («el mismo»). Todos tienen genitivo singular en <b>-ius</b> y dativo en <b>-i</b>. Pueden funcionar como pronombres o como adjetivos: <i>ille vir</i>, «aquel hombre».</p>'''),
        ('El relativo', r'''<p><b>Qui, quae, quod</b> introduce oraciones de relativo. <b>Concuerda con su antecedente en género y número</b>, pero su <b>caso</b> depende de la función que desempeña en su propia oración: <i>Milites, quos Caesar misit, fortes erant</i>: <i>quos</i> es masculino plural como <i>milites</i>, pero acusativo porque es CD de <i>misit</i>. Traducciones: «que, el cual, quien»; <i>cuius</i>, «cuyo, del cual»; <i>quo</i>, «con el que, por el cual». A veces el antecedente se omite (<i>qui</i> = «el que»). Al comienzo de una oración tras punto, el relativo puede equivaler a un demostrativo: es el <b>relativo de enlace</b> (<i>Quibus rebus cognitis</i>, «conocidas estas cosas»).</p>'''),
        ('Interrogativos e indefinidos', r'''<p>El <b>interrogativo</b> sustantivo es <i>quis, quid</i> (¿quién?, ¿qué?); el adjetivo, <i>qui, quae, quod</i> (¿qué?, ¿cuál?). Otros interrogativos: <i>uter</i> (¿cuál de los dos?), <i>quantus</i>, <i>qualis</i>. Introducen también <b>interrogativas indirectas</b> con subjuntivo: <i>Nescio quid faciat</i>, «no sé qué hace». <b>Indefinidos</b>: <i>aliquis, aliquid</i> (alguien, algo); <i>quidam, quaedam, quoddam</i> (cierto, uno); <i>quisque</i> (cada uno); <i>nemo</i> (nadie), <i>nihil</i> (nada), <i>nullus</i> (ninguno), <i>omnis</i> (todo), <i>alius</i> (otro), <i>alter</i> (el otro de dos).</p>
<div class="box trap"><b>Cuidado</b> <i>quae</i> puede ser femenino singular o plural, o neutro plural: busca el antecedente.</div>'''),
    ],
    reel='l-t3-pronombres', sim=('pronombres', 'Identifica el pronombre', 'Lee la forma y decide de qué pronombre es y qué caso o función tiene en la frase.'),
    ejemplos=[
        dict(t='Relativo', enun=r'''<p>Traduce y explica la concordancia: <i>Urbs, in qua natus sum, magna est.</i></p>''',
             sol=r'''<p>«La ciudad en la que nací es grande». <i>qua</i> es femenino singular porque su antecedente es <i>urbs</i> (femenino singular); va en ablativo porque con <i>in</i> expresa el lugar «en donde» dentro de su oración (<i>in qua natus sum</i>).</p>'''),
        dict(t='Reflexivo', enun=r'''<p>Diferencia: <i>Marcus amicum suum laudat</i> y <i>Marcus amicum eius laudat</i>.</p>''',
             sol=r'''<p><i>suum</i> es posesivo reflexivo: remite al sujeto. «Marco alaba a su (propio) amigo». <i>eius</i> remite a otra persona distinta del sujeto: «Marco alaba al amigo de él (de otro)». En castellano ambos se traducen «su», pero el latín los distingue.</p>'''),
        dict(t='Relativo de enlace', enun=r'''<p>Traduce: <i>Hostes castra oppugnaverunt. Quod ubi Caesar cognovit, legiones misit.</i></p>''',
             sol=r'''<p>«Los enemigos atacaron el campamento. Cuando César se enteró de <b>esto</b>, envió las legiones». <i>Quod</i>, al principio de la oración y tras punto, es relativo de enlace: equivale a <i>id</i> («esto») y es CD de <i>cognovit</i>; <i>ubi</i> introduce una temporal.</p>'''),
    ],
    test=[
        dict(q='El relativo concuerda con su antecedente en…', o=[
            ('Género y número', True, 'El caso, según su función.'),
            ('Género, número y caso', False, 'El caso no.'),
            ('Solo en caso', False, 'No.'),
            ('Persona', False, 'No.')]),
        dict(q='illius es…', o=[
            ('Genitivo singular de ille', True, 'Genitivo en -ius.'),
            ('Nominativo plural', False, 'illi.'),
            ('Dativo plural', False, 'illis.'),
            ('Acusativo', False, 'illum.')]),
        dict(q='sibi significa…', o=[
            ('A sí mismo (reflexivo)', True, 'Dativo de sui.'),
            ('A ti', False, 'tibi.'),
            ('A mí', False, 'mihi.'),
            ('A ellos (no reflexivo)', False, 'eis.')]),
        dict(q='Nescio quid faciat es una…', o=[
            ('Interrogativa indirecta', True, 'Con subjuntivo.'),
            ('Oración de relativo', False, 'quid es interrogativo.'),
            ('Final', False, 'No.'),
            ('Causal', False, 'No.')]),
    ],
    trucos=['Al encontrar un relativo, busca enseguida su antecedente y su verbo.', 'Relativo tras punto = demostrativo.', 'Memoriza el genitivo -ius y el dativo -i de los demostrativos.'],
    errores=['Poner el relativo en el caso del antecedente.', 'Traducir suus siempre como «su de él» sin mirar el sujeto.', 'Confundir quod relativo con quod causal o completivo.'],
    videos=[('meoR0H6pJgM', 'El pronombre relativo qui, quae, quod', 'Alejandro Güeto')],
    mas=r'''<p>Busca en un texto de César (por ejemplo, el libro I de <i>La guerra de las Galias</i> en <a href="https://www.thelatinlibrary.com/caesar.html" rel="noopener" target="_blank">The Latin Library</a>) cinco relativos y explica su antecedente y su función.</p>''',
)
