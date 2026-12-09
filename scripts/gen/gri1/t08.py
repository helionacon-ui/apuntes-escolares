from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['1.ª', '2.ª', '3.ª (αὐτός)']
    filas = [('N sg', ['ἐγώ', 'σύ', '—']), ('Ac sg', ['ἐμέ, με', 'σέ, σε', 'αὐτόν, -ήν, -ό']), ('G sg', ['ἐμοῦ, μου', 'σοῦ, σου', 'αὐτοῦ, -ῆς, -οῦ']), ('D sg', ['ἐμοί, μοι', 'σοί, σοι', 'αὐτῷ, -ῇ, -ῷ']),
             ('N pl', ['ἡμεῖς', 'ὑμεῖς', '—']), ('Ac pl', ['ἡμᾶς', 'ὑμᾶς', 'αὐτούς, -άς, -ά']), ('G pl', ['ἡμῶν', 'ὑμῶν', 'αὐτῶν']), ('D pl', ['ἡμῖν', 'ὑμῖν', 'αὐτοῖς, -αῖς, -οῖς'])]
    f1 = rejilla(cab, filas, w0=56, cw=120, size=12, label='Pronombres personales')
    rows = [('αὐτὸς ὁ ἀνήρ', 'fuera del bloque: «el hombre mismo, en persona»', AC), ('ὁ αὐτὸς ἀνήρ', 'dentro del bloque: «el mismo hombre»', C2),
            ('αὐτόν (sin artículo)', 'en caso oblicuo: «lo, a él»', C3), ('οὗτος, αὕτη, τοῦτο', '«este»: lo cercano o lo que se acaba de decir', C4),
            ('ἐκεῖνος, -η, -ο', '«aquel»: lo lejano', C5), ('ὅς, ἥ, ὅ', 'relativo «que, el cual»', C6)]
    f2 = tabla(rows, x2=150, size=12, label='αὐτός, demostrativos y relativo')
    return [('Personales', f1, 'Las formas sin acento (με, μου, μοι) son enclíticas y menos enfáticas; las acentuadas marcan contraste.'),
            ('Los usos de αὐτός', f2, 'αὐτός tiene tres traducciones según su posición: «mismo» (enfático), «el mismo» (identidad) o «él» (personal).')]


T = dict(
    n=8, id='pronombres', titulo='Pronombres', bloque='Morfología', saberes=['A3'],
    objetivo='Declinar y traducir los pronombres personales, distinguir los tres usos de αὐτός, reconocer los demostrativos y el relativo y localizar el antecedente de una oración de relativo.',
    flash=[
        'Personales: ἐγώ, σύ; ἡμεῖς, ὑμεῖς. Formas enclíticas: με, μου, μοι.',
        'αὐτός: «mismo» (predicativo), «el mismo» (atributivo), «él/lo» (casos oblicuos).',
        'Demostrativos: ὅδε «este aquí», οὗτος «este», ἐκεῖνος «aquel».',
        'Los demostrativos van en posición predicativa: οὗτος ὁ ἀνήρ.',
        'Relativo ὅς, ἥ, ὅ: género y número del antecedente; caso de su función.',
    ],
    cero=[
        'Los pronombres sustituyen a los nombres para no repetirlos.',
        'El griego tiene casi los mismos tipos que el castellano.',
        'Hay que saber a quién se refieren: a eso se llama antecedente.',
    ],
    fondo=[
        ('Personales', r'''<p>De 1.ª persona: <b>ἐγώ, ἐμέ, ἐμοῦ, ἐμοί</b>; plural ἡμεῖς, ἡμᾶς, ἡμῶν, ἡμῖν. De 2.ª: <b>σύ, σέ, σοῦ, σοί</b>; plural ὑμεῖς, ὑμᾶς, ὑμῶν, ὑμῖν. Como el verbo ya indica la persona, el nominativo solo se usa para insistir o contrastar: <i>ἐγὼ μὲν γράφω, σὺ δὲ παίζεις</i> «yo escribo y tú, en cambio, juegas». Las formas breves y sin acento (με, μου, μοι, σε, σου, σοι) son <b>enclíticas</b>.</p>'''),
        ('αὐτός, αὐτή, αὐτό', r'''<p>Se declina como ἀγαθός (con neutro αὐτό) y tiene <b>tres usos</b>: 1) <b>predicativo</b>, fuera del bloque del artículo, «mismo, en persona»: <i>αὐτὸς ὁ βασιλεύς</i> «el rey en persona»; también en nominativo solo: <i>αὐτὸς ἔφη</i> «él mismo lo dijo». 2) <b>atributivo</b>, dentro del bloque, «el mismo» (identidad): <i>ὁ αὐτὸς βασιλεύς</i> «el mismo rey». 3) En <b>acusativo, genitivo o dativo sin artículo</b>, sustituye a la 3.ª persona: <i>ὁρῶ αὐτόν</i> «lo veo»; <i>ὁ πατὴρ αὐτοῦ</i> «su padre».</p>'''),
        ('Demostrativos', r'''<p><b>ὅδε, ἥδε, τόδε</b> «este (aquí)», lo que está presente o lo que se va a decir; <b>οὗτος, αὕτη, τοῦτο</b> «este», lo cercano o lo que se acaba de mencionar; <b>ἐκεῖνος, ἐκείνη, ἐκεῖνο</b> «aquel», lo lejano. Acompañando a un nombre, se colocan en posición <b>predicativa</b> pero se traducen como atributivos: <i>οὗτος ὁ ἀνήρ</i> o <i>ὁ ἀνὴρ οὗτος</i> «este hombre». En neutro plural son muy frecuentes: <i>ταῦτα</i> «estas cosas, esto».</p>
<div class="box trap"><b>Cuidado</b> οὗτος cambia de raíz: el masculino y el femenino del nominativo empiezan por espíritu áspero (οὗτος, αὕτη, οὗτοι, αὗται) y el resto por τ (τοῦτον, ταύτην, τοῦτο).</div>'''),
        ('El relativo', r'''<p>El relativo <b>ὅς, ἥ, ὅ</b> se parece al artículo, pero siempre lleva acento y espíritu áspero: ὅς, ὅν, οὗ, ᾧ; ἥ, ἥν, ἧς, ᾗ; ὅ, οὗ, ᾧ. Concuerda con su <b>antecedente en género y número</b>, pero su <b>caso</b> depende de su función dentro de la oración de relativo: <i>ὁ ἀνὴρ ὃν εἶδες</i> «el hombre al que viste» (ὅν es Ac porque es CD de εἶδες). Los interrogativos <b>τίς, τί</b> «¿quién?, ¿qué?» llevan acento; los indefinidos τις, τι «alguien, algo» son enclíticos.</p>'''),
    ],
    reel='gri1-t8-pronombres', sim=('pronombres', 'Reconoce el pronombre', 'Lee la frase y decide qué valor tiene el pronombre marcado: personal, αὐτός enfático o de identidad, demostrativo, relativo…'),
    ejemplos=[
        dict(t='αὐτός', enun=r'''<p>Traduce: a) <i>αὐτὸς ὁ στρατηγὸς ἦλθεν</i>; b) <i>ὁ αὐτὸς στρατηγὸς ἦλθεν</i>; c) <i>εἶδον αὐτόν</i>.</p>''',
             sol=r'''<p>a) «<b>El general en persona vino</b>» (predicativo). b) «<b>El mismo general vino</b>» (atributivo). c) «<b>Lo vi</b>» (personal, Ac sin artículo).</p>'''),
        dict(t='Relativo', enun=r'''<p>Traduce: <i>ἡ πόλις ἐν ᾗ οἰκοῦμεν καλή ἐστιν.</i> (οἰκέω «habitar»)</p>''',
             sol=r'''<p>Antecedente ἡ πόλις (f sg) → relativo ᾗ (f sg), en dativo por la preposición ἐν. → «<b>La ciudad en la que vivimos es bella</b>».</p>'''),
        dict(t='Demostrativos', enun=r'''<p>Traduce: <i>ταῦτα ἔλεγεν ἐκεῖνος.</i></p>''',
             sol=r'''<p>ταῦτα: Ac pl n de οὗτος, «estas cosas, esto» (CD). ἐκεῖνος: N sg m, «aquel» (sujeto). → «<b>Aquel decía estas cosas</b>» o «Eso decía aquel».</p>'''),
    ],
    test=[
        dict(q='ὁ αὐτὸς ἀνήρ significa…', o=[
            ('El mismo hombre', True, 'Atributivo: identidad.'),
            ('El hombre en persona', False, 'Eso es αὐτὸς ὁ ἀνήρ.'),
            ('Él, el hombre', False, 'No.'),
            ('Este hombre', False, 'Sería οὗτος.')]),
        dict(q='El relativo toma de su antecedente…', o=[
            ('El género y el número', True, 'El caso, de su función.'),
            ('El caso', False, 'No.'),
            ('Todo', False, 'No.'),
            ('Nada', False, 'No.')]),
        dict(q='ἡμῖν es…', o=[
            ('Dativo plural de 1.ª persona: «a nosotros»', True, 'De ἡμεῖς.'),
            ('Acusativo de 2.ª', False, 'Sería ὑμᾶς.'),
            ('Genitivo singular', False, 'No.'),
            ('Nominativo', False, 'Sería ἡμεῖς.')]),
        dict(q='ταῦτα se traduce normalmente por…', o=[
            ('Estas cosas, esto', True, 'Neutro plural de οὗτος.'),
            ('Aquellas', False, 'No.'),
            ('Las mismas', False, 'No.'),
            ('Lo cual', False, 'No.')]),
    ],
    trucos=['αὐτός con artículo delante = «el mismo»; sin artículo en oblicuo = «él».', 'Relativo: busca antes el antecedente y luego la función dentro de su oración.', 'Neutro plural de demostrativo: «esto, eso».'],
    errores=['Traducir siempre αὐτός por «él».', 'Poner el relativo en el caso de su antecedente.', 'Confundir el relativo ὅ con el artículo ὁ (el relativo lleva acento).'],
    videos=[('B9T7kC3u-us', 'Pronombres personales griegos', 'Paco Álvarez philologus')],
    mas=r'''<p>Busca la frase de Delfos γνῶθι σεαυτόν («conócete a ti mismo») y averigua qué tipo de pronombre es σεαυτόν. ¿Qué otras frases griegas célebres conoces?</p>''',
)
