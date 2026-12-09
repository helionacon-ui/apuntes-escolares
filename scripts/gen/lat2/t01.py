from svgs import *
from ._fig import caja, tabla


def figs():
    b = ''
    pasos = [('1 Leer', ['todo el texto', 'y el título'], AC), ('2 Verbos', ['localizar y', 'analizar'], C2), ('3 Sujeto', ['y complementos', '(casos)'], C3),
             ('4 Diccionario', ['enunciado', 'y acepción'], C4), ('5 Traducir', ['y revisar', 'en castellano'], C6)]
    for k, (t, l, c) in enumerate(pasos):
        x = 8 + k * 104
        b += caja(x, 18, 92, 66, t, l, c, 11)
        if k < 4:
            b += line(x + 93, 51, x + 103, 51, MU, 1.6, arrow=True)
    b += txt(262, 108, 'Regla de oro: primero las oraciones (un verbo = una oración), luego las palabras', MU, 11)
    f1 = svg(530, 120, arrow_defs() + b, 'Método de traducción en cinco pasos')
    rows = [('rosa, -ae', '1.ª declinación, femenino', AC), ('dominus, -i', '2.ª declinación, masculino', C2), ('consul, -is', '3.ª declinación, masculino', C3),
            ('manus, -us', '4.ª declinación, femenino', C4), ('res, rei', '5.ª declinación, femenino', C5),
            ('amo, -as, -are, -avi, -atum', '1.ª conjugación', C6), ('capio, -is, -ere, cepi, captum', '3.ª mixta', MU)]
    f2 = tabla(rows, x2=240, size=12, label='Cómo leer el enunciado del diccionario')
    return [('El método', f1, 'Traducir no es sustituir palabra por palabra: hay que entender la estructura de cada oración.'),
            ('El enunciado', f2, 'El genitivo singular indica la declinación; el infinitivo, la conjugación.')]


T = dict(
    n=1, id='traduccion', titulo='La lengua latina y el método de traducción', bloque='El texto', saberes=['A4', 'A1'],
    objetivo='Situar el latín entre las lenguas indoeuropeas, repasar el sistema flexivo y aprender un método para traducir con diccionario: localizar verbos, delimitar oraciones, identificar casos y elegir la acepción adecuada.',
    flash=[
        'El latín es una lengua flexiva: la función de cada palabra la indica su desinencia (el caso), no su posición.',
        'Seis casos: nominativo (sujeto), vocativo, acusativo (CD), genitivo (CN), dativo (CI), ablativo (CC).',
        'El enunciado: nominativo + genitivo (y género) en los nombres; cinco formas (presente, 2.ª persona, infinitivo, perfecto, supino) en los verbos.',
        'Orden típico: sujeto al principio y verbo al final (SOV); el castellano prefiere SVO.',
        'Método: leer, localizar verbos, delimitar oraciones, buscar sujeto y complementos, diccionario, traducir y revisar.',
    ],
    cero=[
        'El latín era la lengua de Roma; de él nacieron el castellano, el catalán, el gallego, el francés, el italiano, el portugués y el rumano.',
        'En latín, «Marcus Iuliam amat» y «Iuliam Marcus amat» significan lo mismo: la terminación -am marca el complemento directo.',
        'Traducir es como resolver un rompecabezas: primero los bordes (los verbos), luego las piezas (los casos).',
    ],
    fondo=[
        ('El latín, lengua flexiva', r'''<p>El latín pertenece a la familia <b>indoeuropea</b>, rama itálica. Del latín hablado (vulgar) nacieron las <b>lenguas romances</b>. Es una lengua <b>flexiva</b>: las palabras cambian de terminación (<b>desinencia</b>) para indicar su función. Los nombres, adjetivos y pronombres se <b>declinan</b> en seis <b>casos</b>, dos números y tres géneros (masculino, femenino, neutro); los verbos se <b>conjugan</b> en persona, número, tiempo, modo y voz. Por eso el orden de palabras es libre, aunque lo habitual es colocar el sujeto al principio y el <b>verbo al final</b>.</p>'''),
        ('Los casos y sus funciones', r'''<p><b>Nominativo</b>: sujeto y atributo. <b>Vocativo</b>: llamada. <b>Acusativo</b>: complemento directo; con preposiciones (<i>ad, in, per, post</i>…), dirección o lugar «adonde»; también sujeto de infinitivo. <b>Genitivo</b>: complemento del nombre («de»). <b>Dativo</b>: complemento indirecto («a, para»). <b>Ablativo</b>: complementos circunstanciales (lugar, tiempo, modo, instrumento, compañía, agente con <i>a/ab</i>); con preposiciones (<i>cum, de, ex, in, sine, pro</i>…). Recuerda que muchas desinencias coinciden: <i>-ae</i> puede ser genitivo o dativo singular o nominativo plural de la 1.ª: el contexto decide.</p>'''),
        ('El diccionario', r'''<p>Para buscar una palabra hay que reconstruir su <b>enunciado</b>. Los <b>sustantivos</b> aparecen con el nominativo y el genitivo singular y el género: <i>consul, consulis</i> m. La terminación del genitivo indica la declinación: <i>-ae</i> (1.ª), <i>-i</i> (2.ª), <i>-is</i> (3.ª), <i>-us</i> (4.ª), <i>-ei/-i</i> (5.ª). Los <b>adjetivos</b>, con las formas de los tres géneros: <i>bonus, -a, -um</i>; <i>fortis, -e</i>; <i>felix, -icis</i>. Los <b>verbos</b>, con cinco formas: <i>amo, amas, amare, amavi, amatum</i>; el infinitivo indica la conjugación (<i>-are</i> 1.ª, <i>-ēre</i> 2.ª, <i>-ĕre</i> 3.ª, <i>-ire</i> 4.ª; <i>capio, capĕre</i>, 3.ª mixta). Elige la acepción que encaje con el contexto; los nombres propios suelen venir con nota.</p>'''),
        ('Método de traducción', r'''<p>1) <b>Lee</b> el texto entero y el título o introducción: te dicen de qué trata. 2) <b>Localiza los verbos</b> en forma personal y las formas nominales (infinitivos, participios): cada verbo personal es una oración. 3) <b>Delimita las oraciones</b> con los nexos (<i>et, sed, cum, ut, qui, quod, si</i>…) y la puntuación. 4) En cada oración, busca el <b>sujeto</b> (nominativo que concuerda con el verbo) y los complementos por su caso. 5) Usa el <b>diccionario</b> con el enunciado correcto. 6) <b>Traduce</b> respetando la estructura y reescribe en un castellano natural. 7) <b>Revisa</b>: ¿tiene sentido?, ¿has traducido todas las palabras?</p>
<div class="box trap"><b>Cuidado</b> No empieces por la primera palabra y sigas en orden: empieza por el verbo y su sujeto.</div>'''),
    ],
    reel='l-t1-traduccion', sim=('enunciado', 'Lee el enunciado', 'Elige una palabra del diccionario y el simulador te dice su declinación o conjugación, su tema y cómo reconocerla en un texto.'),
    ejemplos=[
        dict(t='Casos', enun=r'''<p>Analiza y traduce: <i>Romani urbem magno studio defendebant.</i></p>''',
             sol=r'''<p><i>defendebant</i>: 3.ª pl. pretérito imperfecto de indicativo activo de <i>defendo</i>: es el verbo. <i>Romani</i>: nominativo plural, sujeto. <i>urbem</i>: acusativo singular de <i>urbs, urbis</i>: CD. <i>magno studio</i>: ablativo singular, CC de modo. <b>Traducción</b>: «Los romanos defendían la ciudad con gran empeño».</p>'''),
        dict(t='Enunciado', enun=r'''<p>Escribe el enunciado de las palabras subrayadas y su declinación: <i>militibus</i>, <i>diei</i>, <i>exercitum</i>, <i>bellorum</i>.</p>''',
             sol=r'''<p><i>militibus</i> → <i>miles, militis</i> m. (3.ª), dativo o ablativo plural. <i>diei</i> → <i>dies, diei</i> m. (5.ª), genitivo o dativo singular. <i>exercitum</i> → <i>exercitus, -us</i> m. (4.ª), acusativo singular. <i>bellorum</i> → <i>bellum, -i</i> n. (2.ª), genitivo plural.</p>'''),
        dict(t='Orden', enun=r'''<p>Traduce: <i>Caesar legatos ad Helvetios misit.</i></p>''',
             sol=r'''<p>Verbo: <i>misit</i>, 3.ª sg. perfecto de indicativo de <i>mitto, -is, -ere, misi, missum</i>. Sujeto: <i>Caesar</i>. CD: <i>legatos</i> (acusativo plural de <i>legatus, -i</i>). CC de dirección: <i>ad Helvetios</i> (preposición <i>ad</i> + acusativo). <b>Traducción</b>: «César envió embajadores a los helvecios».</p>'''),
    ],
    test=[
        dict(q='El genitivo singular en -is indica…', o=[
            ('La 3.ª declinación', True, 'consul, consulis.'),
            ('La 2.ª declinación', False, 'Genitivo en -i.'),
            ('La 1.ª declinación', False, 'Genitivo en -ae.'),
            ('La 5.ª declinación', False, 'Genitivo en -ei.')]),
        dict(q='El caso del complemento directo es…', o=[
            ('El acusativo', True, 'Sin preposición.'),
            ('El dativo', False, 'Es el CI.'),
            ('El genitivo', False, 'Es el CN.'),
            ('El ablativo', False, 'Es el CC.')]),
        dict(q='Un infinitivo en -ĕre (e breve) es de…', o=[
            ('La 3.ª conjugación', True, 'rego, regĕre.'),
            ('La 2.ª conjugación', False, 'Infinitivo en -ēre (larga).'),
            ('La 1.ª conjugación', False, 'En -are.'),
            ('La 4.ª conjugación', False, 'En -ire.')]),
        dict(q='Lo primero al traducir es…', o=[
            ('Localizar los verbos y delimitar las oraciones', True, 'Un verbo, una oración.'),
            ('Buscar la primera palabra en el diccionario', False, 'Es un error frecuente.'),
            ('Traducir palabra por palabra', False, 'No.'),
            ('Buscar los adjetivos', False, 'No.')]),
    ],
    trucos=['Subraya los verbos de un color y los nexos de otro antes de traducir.', 'Escribe a lápiz en el borrador el caso de cada palabra dudosa.', 'Si una frase no tiene sentido, revisa primero el sujeto.'],
    errores=['Traducir siguiendo el orden latino.', 'Confundir -ēre (2.ª) y -ĕre (3.ª).', 'Olvidar que -ae, -i o -is tienen varios valores posibles.'],
    videos=[('2OexRiv0miI', 'Paso a paso: cómo traducir latín (con análisis morfosintáctico)', 'Paco Álvarez philologus')],
    mas=r'''<p>El <a href="https://www.perseus.tufts.edu/hopper/" rel="noopener" target="_blank">Perseus Digital Library</a> tiene textos latinos con análisis de cada palabra. Busca un capítulo de Eutropio y comprueba el análisis de cinco formas.</p>''',
)
