from svgs import *
from ._fig import rejilla, tabla


def figs():
    rows = [('ἐγώ, σύ', 'yo, tú (ἐμοῦ / μου, σοῦ)', AC), ('αὐτός, -ή, -ό', 'él (casos oblicuos), mismo', C2), ('οὗτος, αὕτη, τοῦτο', 'este (de lo que se acaba de decir)', C3),
            ('ὅδε, ἥδε, τόδε', 'este (aquí presente, lo que sigue)', C4), ('ἐκεῖνος, -η, -ο', 'aquel', C5), ('ὅς, ἥ, ὅ', 'relativo: que, el cual', C6),
            ('τίς, τί', 'interrogativo: ¿quién?, ¿qué?', AC), ('τις, τι', 'indefinido (enclítico): alguien, algo', C2), ('ἑαυτοῦ, -ῆς', 'reflexivo: de sí mismo', C3)]
    f1 = tabla(rows, x2=170, size=12, label='Pronombres')
    cab = ['Posición', 'Ejemplo', 'Traducción']
    filas = [('Sin artículo', ['casos oblicuos', 'ὁρῶ αὐτόν', 'lo veo']), ('Predicativa', ['fuera del grupo', 'αὐτὸς ὁ βασιλεύς', 'el rey en persona']),
             ('Atributiva', ['entre artículo y nombre', 'ὁ αὐτὸς βασιλεύς', 'el mismo rey'])]
    f2 = rejilla(cab, filas, w0=90, cw=130, size=12, label='Los tres valores de αὐτός')
    return [('Los pronombres', f1, 'Los demostrativos van en posición predicativa: οὗτος ὁ ἀνήρ, «este hombre».'),
            ('αὐτός', f2, 'αὐτός es el pronombre más frecuente de los textos: su significado depende de dónde está respecto al artículo.')]


T = dict(
    n=4, id='pronombres', titulo='Pronombres', bloque='Morfología', saberes=['A2'],
    objetivo='Reconocer y traducir los pronombres personales, αὐτός en sus tres valores, los demostrativos, el relativo, el interrogativo, el indefinido y el reflexivo.',
    flash=[
        'αὐτός: «él» en casos oblicuos; «mismo» en posición predicativa; «el mismo» en atributiva (ὁ αὐτός).',
        'οὗτος (este, lo dicho), ὅδε (este, lo que sigue), ἐκεῖνος (aquel): con artículo y en posición predicativa.',
        'Relativo ὅς, ἥ, ὅ: concuerda en género y número con el antecedente; el caso, según su función.',
        'τίς, τί (con acento) pregunta; τις, τι (enclítico, sin acento propio) es indefinido.',
        'Reflexivo ἑαυτοῦ («de sí mismo») remite al sujeto.',
    ],
    cero=[
        'Los pronombres son palabras cortas que aparecen en casi todas las líneas.',
        'Muchos se parecen al artículo: ὅς (relativo) y ὁ (artículo) se distinguen por el acento.',
        'Aprende αὐτός bien: es la palabra que más se confunde en los exámenes.',
    ],
    fondo=[
        ('Personales y αὐτός', r'''<p><b>ἐγώ</b> (ἐμοῦ/μου, ἐμοί/μοι, ἐμέ/με; plural ἡμεῖς) y <b>σύ</b> (σοῦ, σοί, σέ; plural ὑμεῖς). Las formas sin acento son enclíticas y átonas. Para la 3.ª persona se usan los casos oblicuos de <b>αὐτός</b>: λέγω αὐτῷ, «le digo». αὐτός tiene además otros dos valores: en posición <b>predicativa</b> o solo en nominativo es enfático, «mismo, en persona» (αὐτὸς ὁ στρατηγός, «el general en persona»); en posición <b>atributiva</b> significa «el mismo» (ὁ αὐτὸς στρατηγός, «el mismo general»).</p>'''),
        ('Demostrativos', r'''<p><b>οὗτος, αὕτη, τοῦτο</b> («este») se refiere a lo que se acaba de mencionar; <b>ὅδε, ἥδε, τόδε</b> («este de aquí») anuncia lo que viene a continuación; <b>ἐκεῖνος, ἐκείνη, ἐκεῖνο</b> («aquel») señala lo lejano. Con un nombre van en posición predicativa y el nombre lleva artículo: οὗτος ὁ ἀνήρ o ὁ ἀνὴρ οὗτος, «este hombre». La pareja ὁ μέν… ὁ δέ significa «uno… otro»; ὁ δέ al principio de frase, «y él».</p>'''),
        ('Relativo, interrogativo e indefinido', r'''<p>El <b>relativo</b> ὅς, ἥ, ὅ (gen. οὗ, ἧς, οὗ) concuerda con su antecedente en género y número y toma el caso de su función. Puede sufrir <b>atracción</b>: toma el caso del antecedente (ἐκ τῶν πόλεων ὧν ἔχει, «de las ciudades que tiene», donde se esperaría ἅς). El <b>interrogativo</b> τίς, τί (gen. τίνος) lleva siempre acento agudo en la ι: τίς εἶ; «¿quién eres?»; τί, además, puede significar «¿por qué?». El <b>indefinido</b> τις, τι es enclítico: ἀνήρ τις, «un hombre, cierto hombre». El indefinido relativo ὅστις significa «quienquiera que» y también introduce interrogativas indirectas.</p>'''),
        ('Reflexivos y recíproco', r'''<p>El reflexivo de 3.ª persona <b>ἑαυτοῦ, ἑαυτῆς</b> (también contraído αὑτοῦ, con espíritu áspero) remite al sujeto: ὁ σοφὸς ἑαυτὸν γιγνώσκει, «el sabio se conoce a sí mismo». Para 1.ª y 2.ª: ἐμαυτοῦ, σεαυτοῦ. El famoso consejo délfico es γνῶθι σεαυτόν, «conócete a ti mismo». El recíproco <b>ἀλλήλων</b> significa «unos a otros».</p>
<div class="box trap"><b>Cuidado</b> αὐτοῦ (suave, «de él») y αὑτοῦ (áspero, «de sí mismo») solo se distinguen por el espíritu.</div>'''),
    ],
    reel='g-t4-pronombres', sim=('pronombres', 'Identifica el pronombre', 'Lee la frase y decide qué valor tiene el pronombre destacado.'),
    ejemplos=[
        dict(t='αὐτός', enun=r'''<p>Traduce: αὐτὸς ὁ βασιλεὺς τοῖς αὐτοῖς στρατιώταις ἔλεγεν αὐτά.</p>''',
             sol=r'''<p>αὐτὸς ὁ βασιλεύς: predicativa, «el rey en persona». τοῖς αὐτοῖς στρατιώταις: atributiva, «a los mismos soldados» (CI). αὐτά: caso oblicuo, «estas cosas, ello» (CD). «El propio rey decía esto a los mismos soldados».</p>'''),
        dict(t='Relativo', enun=r'''<p>Traduce: ὁ ἀνὴρ ὃν εἶδες σοφός ἐστιν.</p>''',
             sol=r'''<p>Antecedente ὁ ἀνήρ (masculino singular); ὅν, acusativo porque es CD de εἶδες («viste»). «El hombre al que viste es sabio».</p>'''),
        dict(t='Interrogativo e indefinido', enun=r'''<p>Distingue: τίς ἦλθεν; / ἦλθέ τις.</p>''',
             sol=r'''<p><b>τίς ἦλθεν;</b>: interrogativo con acento y signo «;»: «¿quién vino?». <b>ἦλθέ τις</b>: indefinido enclítico (su acento pasa a la palabra anterior): «vino alguien».</p>'''),
    ],
    test=[
        dict(q='ὁ αὐτὸς ἀνήρ significa…', o=[
            ('El mismo hombre', True, 'Posición atributiva.'),
            ('El hombre en persona', False, 'Eso es αὐτὸς ὁ ἀνήρ.'),
            ('Su hombre', False, 'No.'),
            ('Este hombre', False, 'Es οὗτος.')]),
        dict(q='τις, sin acento propio, es…', o=[
            ('Indefinido: alguien', True, 'Enclítico.'),
            ('Interrogativo', False, 'Lleva acento: τίς.'),
            ('Relativo', False, 'Es ὅς.'),
            ('Demostrativo', False, 'No.')]),
        dict(q='El caso del relativo depende de…', o=[
            ('Su función en su oración (salvo atracción)', True, 'Como en latín.'),
            ('El caso del antecedente siempre', False, 'Solo con atracción.'),
            ('El verbo principal', False, 'No.'),
            ('Nada', False, 'No.')]),
        dict(q='ὅδε anuncia…', o=[
            ('Lo que viene a continuación', True, '«Lo siguiente».'),
            ('Lo ya dicho', False, 'Es οὗτος.'),
            ('Lo lejano', False, 'Es ἐκεῖνος.'),
            ('Una pregunta', False, 'No.')]),
    ],
    trucos=['Busca dónde está el artículo para saber qué significa αὐτός.', 'Un pronombre sin acento detrás de una palabra con dos acentos es enclítico.', 'ὁ δέ al comienzo de frase: «y él».'],
    errores=['Traducir siempre αὐτός como «él mismo».', 'Confundir el relativo ὅ con el artículo ὁ.', 'Tomar el interrogativo por indefinido.'],
    videos=[('B9T7kC3u-us', 'Pronombres personales griegos', 'Paco Álvarez philologus')],
    mas=r'''<p>La inscripción γνῶθι σεαυτόν estaba en el templo de Apolo en Delfos. Lee sobre el santuario en la web del <a href="https://whc.unesco.org/es/list/393" rel="noopener" target="_blank">Patrimonio Mundial de la UNESCO</a>.</p>''',
)
