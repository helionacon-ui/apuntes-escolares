from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('Nominativo', 'sujeto y atributo', AC), ('Vocativo', 'para llamar: «¡niña!»', MU), ('Acusativo', 'complemento directo', C4),
            ('Genitivo', 'complemento del nombre («de»)', C3), ('Dativo', 'complemento indirecto («a, para»)', C2), ('Ablativo', 'circunstancial («con, en, por»)', C6)]
    f1 = tabla(rows, x2=110, size=12.5, label='Los seis casos')
    f2 = rejilla(['Singular', 'Plural'], [('N', ['puell-a', 'puell-ae']), ('V', ['puell-a', 'puell-ae']), ('Ac', ['puell-am', 'puell-as']), ('G', ['puell-ae', 'puell-arum']),
                                          ('D', ['puell-ae', 'puell-is']), ('Ab', ['puell-ā', 'puell-is'])], w0=44, cw=120, rh=26, size=13, label='Primera declinación: puella, puellae')
    return [('Casos', f1, 'La terminación indica la función de la palabra en la oración.'),
            ('Primera declinación', f2, 'Casi todas sus palabras son femeninas (salvo agricola, nauta, poeta…).')]


T = dict(
    n=2, id='casos', titulo='Una lengua con casos: la primera declinación', bloque='El texto latino', saberes=['A1', 'A2'],
    objetivo='Comprender qué es una lengua flexiva, relacionar cada caso con su función, declinar palabras de la primera declinación y traducir oraciones sencillas.',
    flash=[
        'Latín: lengua flexiva; la terminación (desinencia) indica la función.',
        'Seis casos: nominativo, vocativo, acusativo, genitivo, dativo y ablativo.',
        'Enunciado: nominativo y genitivo: puella, puellae (f.).',
        'Primera declinación: genitivo singular en -ae.',
        'El orden de las palabras es libre: busca primero el verbo.',
    ],
    cero=[
        'En castellano, el orden indica quién hace qué: «la niña ve al poeta».',
        'En latín, lo indica la terminación de cada palabra.',
        'Por eso puedes cambiar el orden sin cambiar el significado.',
    ],
    fondo=[
        ('Una lengua flexiva', r'''<p>En «Puella poetam videt» y «Poetam puella videt», el significado es el mismo: «la niña ve al poeta». La <b>-a</b> de <i>puella</i> indica sujeto (nominativo) y la <b>-am</b> de <i>poetam</i>, complemento directo (acusativo). Cada forma de la palabra según su función es un <b>caso</b>, y el conjunto de casos, una <b>declinación</b>.</p>'''),
        ('Los casos', r'''<p><b>Nominativo</b>: sujeto y atributo. <b>Vocativo</b>: llamada. <b>Acusativo</b>: complemento directo. <b>Genitivo</b>: complemento del nombre («de»). <b>Dativo</b>: complemento indirecto («a, para»). <b>Ablativo</b>: complementos circunstanciales («con, en, por, desde»), a menudo con preposición. El latín no tiene artículo: <i>puella</i> puede ser «la niña» o «una niña».</p>'''),
        ('La primera declinación', r'''<p>Las palabras se enuncian con el nominativo y el genitivo singular: <i>rosa, rosae</i>. Si el genitivo acaba en <b>-ae</b>, es de la primera declinación. Casi todas son femeninas: <i>aqua</i> (agua), <i>terra</i> (tierra), <i>insula</i> (isla). Hay masculinos de persona: <i>agricola</i> (agricultor), <i>nauta</i> (marinero), <i>poeta</i>.</p>
<div class="box trap"><b>Cuidado</b> -ae puede ser genitivo o dativo singular, o nominativo o vocativo plural: decide por el contexto y el verbo.</div>'''),
    ],
    reel='la4-t2-casos', sim=('casos1', 'Caso y función', 'Identifica el caso de la palabra destacada en oraciones con palabras de la primera declinación y la función que cumple.'),
    ejemplos=[
        dict(t='Traducir', enun='Traduce: Nauta aquam puellae dat.',
             sol='<p>Verbo <i>dat</i> (da). Sujeto <i>nauta</i> (nominativo). CD <i>aquam</i> (acusativo). CI <i>puellae</i> (dativo). «El marinero da agua a la niña.»</p><p class="sol-ok">El marinero da agua a la niña.</p>'),
        dict(t='Analizar', enun='¿En qué caso está «rosarum» y qué significa?',
             sol='<p>Genitivo plural: «de las rosas».</p><p class="sol-ok">Genitivo plural.</p>'),
        dict(t='Orden libre', enun='¿Cambia el sentido de «Agricolam puella amat» si escribimos «Puella agricolam amat»?',
             sol='<p>No: en ambos casos <i>puella</i> es sujeto y <i>agricolam</i>, CD: «la niña ama al agricultor».</p><p class="sol-ok">Mismo significado.</p>'),
    ],
    test=[
        dict(q='El caso del complemento directo es el…', o=[
            ('acusativo', True, 'Puellam, rosam.'),
            ('nominativo', False, 'Sujeto.'),
            ('dativo', False, 'Complemento indirecto.'),
            ('genitivo', False, 'Complemento del nombre.')]),
        dict(q='La primera declinación tiene el genitivo singular en…', o=[
            ('-ae', True, 'Rosa, rosae.'),
            ('-i', False, 'Segunda.'),
            ('-is', False, 'Tercera.'),
            ('-us', False, 'Cuarta.')]),
        dict(q='«Insulārum» significa…', o=[
            ('de las islas', True, 'Genitivo plural.'),
            ('las islas (sujeto)', False, 'Sería insulae.'),
            ('a las islas', False, 'Dativo: insulis.'),
            ('en la isla', False, 'Ablativo: insulā.')]),
        dict(q='En latín, para saber la función de una palabra miramos…', o=[
            ('su terminación', True, 'La desinencia.'),
            ('su posición en la frase', False, 'El orden es libre.'),
            ('el artículo', False, 'No hay artículo.'),
            ('su tamaño', False, 'No.')]),
    ],
    trucos=['Busca primero el verbo, luego el nominativo.', 'Genitivo = «de»; dativo = «a, para».', 'Enunciado: el genitivo dice la declinación.'],
    errores=['Traducir siguiendo el orden latino.', 'Añadir artículos sin pensar.', 'Confundir -ae genitivo y nominativo plural.'],
    videos=[('Hc4wDmhH62c', 'La 1.ª declinación en latín', 'unComo'), ('9j6gS8vy3DQ', 'Casos del latín: sintaxis fundamental', 'Paco Álvarez philologus')],
    mas=r'''<p>Escribe cinco oraciones latinas con palabras de la primera declinación y el verbo <i>est</i> (es) o <i>amat</i> (ama). Cambia el orden y comprueba que significan lo mismo.</p>''',
)
