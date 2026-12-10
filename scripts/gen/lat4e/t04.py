from svgs import *
from ._fig import rejilla


def figs():
    f1 = rejilla(['sum (ser)', 'amo (amar)'], [('1.ª sg', ['sum', 'amo']), ('2.ª sg', ['es', 'amas']), ('3.ª sg', ['est', 'amat']), ('1.ª pl', ['sumus', 'amamus']),
                                               ('2.ª pl', ['estis', 'amatis']), ('3.ª pl', ['sunt', 'amant'])], w0=60, cw=140, rh=26, size=13, label='Presente de indicativo')
    f2 = rejilla(['Infinitivo', 'Ejemplo', 'Significado'], [('1.ª', ['-āre', 'amo, amare', 'amar']), ('2.ª', ['-ēre', 'moneo, monere', 'aconsejar']), ('3.ª', ['-ĕre', 'lego, legere', 'leer']),
                                                         ('4.ª', ['-īre', 'audio, audire', 'oír'])], w0=50, cw=120, rh=26, size=12, label='Las cuatro conjugaciones')
    return [('Presente', f1, 'Desinencias personales: -o/-m, -s, -t, -mus, -tis, -nt.'),
            ('Conjugaciones', f2, 'El infinitivo indica la conjugación.')]


T = dict(
    n=4, id='verbo', titulo='El verbo: sum y el presente', bloque='El texto latino', saberes=['A4'],
    objetivo='Reconocer las desinencias personales, conjugar el verbo sum y el presente de las cuatro conjugaciones, y usar el enunciado del verbo para buscarlo en el diccionario.',
    flash=[
        'Desinencias: -o/-m, -s, -t, -mus, -tis, -nt.',
        'Sum (ser, estar): sum, es, est, sumus, estis, sunt.',
        'Cuatro conjugaciones según el infinitivo: -āre, -ēre, -ĕre, -īre.',
        'Enunciado: amo, amas, amare, amavi, amatum.',
        'El verbo suele ir al final de la oración.',
    ],
    cero=[
        'El verbo es la pieza central de la oración.',
        'Su terminación dice quién realiza la acción.',
        'Por eso en latín a menudo no hace falta escribir el sujeto.',
    ],
    fondo=[
        ('Las desinencias', r'''<p>Como en castellano, la terminación indica persona y número: <i>amo</i> (yo amo), <i>amas</i> (tú amas), <i>amat</i> (él o ella ama), <i>amamus</i>, <i>amatis</i>, <i>amant</i>. Por eso el sujeto puede omitirse: <i>Laboramus</i> = «trabajamos».</p>'''),
        ('El verbo sum', r'''<p>Es irregular y muy frecuente: <i>sum, es, est, sumus, estis, sunt</i>. Funciona como verbo copulativo: el <b>atributo</b> va en nominativo y concuerda con el sujeto: <i>Puella laeta est</i> («la niña está contenta»). También significa «haber, existir»: <i>Est insula</i> («hay una isla»).</p>'''),
        ('Las conjugaciones', r'''<p>Según la vocal del tema, hay cuatro conjugaciones: 1.ª <i>amāre</i>, 2.ª <i>monēre</i>, 3.ª <i>legĕre</i> y 4.ª <i>audīre</i> (y una mixta, como <i>capio</i>). En el diccionario los verbos aparecen por la 1.ª persona del presente: <i>amo, amas, amare, amavi, amatum</i>. Del infinitivo sale el tema de presente: <i>ama-</i>.</p>
<div class="box trap"><b>Cuidado</b> En el diccionario buscas «amo», no «amare»: la primera palabra del enunciado es la 1.ª persona del singular.</div>'''),
    ],
    reel='la4-t4-verbo', sim=('conjuga', 'Conjugador', 'Elige un verbo, un tiempo y una persona: verás la forma latina y su traducción. Cambia de conjugación para comparar.'),
    ejemplos=[
        dict(t='Sum', enun='Traduce: Roma magna est. Nautae laeti sunt.',
             sol='<p>«Roma es grande.» «Los marineros están contentos.» Atributos en nominativo.</p><p class="sol-ok">Verbo copulativo.</p>'),
        dict(t='Persona', enun='Analiza y traduce: audimus, legis, monent.',
             sol='<p><i>audimus</i>: 1.ª pl., «oímos». <i>legis</i>: 2.ª sg., «lees». <i>monent</i>: 3.ª pl., «aconsejan».</p><p class="sol-ok">Desinencia = persona.</p>'),
        dict(t='Conjugación', enun='¿De qué conjugación son videre, dormire y portare?',
             sol='<p><i>videre</i> (-ēre): 2.ª. <i>dormire</i> (-īre): 4.ª. <i>portare</i> (-āre): 1.ª.</p><p class="sol-ok">2.ª, 4.ª, 1.ª.</p>'),
    ],
    test=[
        dict(q='La 3.ª persona del plural de sum es…', o=[
            ('sunt', True, 'Ellos son.'),
            ('sumus', False, 'Nosotros.'),
            ('est', False, 'Singular.'),
            ('estis', False, 'Vosotros.')]),
        dict(q='La desinencia -mus indica…', o=[
            ('1.ª persona del plural', True, 'Nosotros.'),
            ('2.ª persona del singular', False, 'Es -s.'),
            ('3.ª persona del plural', False, 'Es -nt.'),
            ('1.ª persona del singular', False, 'Es -o/-m.')]),
        dict(q='Un verbo con infinitivo en -īre es de la…', o=[
            ('4.ª conjugación', True, 'Audire.'),
            ('1.ª conjugación', False, '-āre.'),
            ('2.ª conjugación', False, '-ēre.'),
            ('3.ª conjugación', False, '-ĕre breve.')]),
        dict(q='En «Puella laeta est», laeta es…', o=[
            ('atributo', True, 'Con sum, en nominativo.'),
            ('complemento directo', False, 'Iría en acusativo.'),
            ('sujeto', False, 'El sujeto es puella.'),
            ('complemento del nombre', False, 'No.')]),
    ],
    trucos=['O, S, T, MUS, TIS, NT.', 'Con sum, atributo en nominativo.', 'Infinitivo → conjugación.'],
    errores=['Buscar el infinitivo en el diccionario.', 'Poner el atributo en acusativo.', 'Añadir siempre un pronombre sujeto.'],
    videos=[('8FboNFb4HZc', 'El presente de indicativo del verbo sum', 'Un Profe de Latín')],
    mas=r'''<p>Busca verbos castellanos que vengan de latinos que conoces (amar, leer, oír, ver) y compara su conjugación en presente.</p>''',
)
