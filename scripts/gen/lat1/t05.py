from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['consul (m.)', 'corpus (n.)', 'consul (pl.)', 'corpus (pl.)'],
                 [('N', ['consul', 'corpus', 'consul-es', 'corpor-a']), ('V', ['consul', 'corpus', 'consul-es', 'corpor-a']), ('Ac', ['consul-em', 'corpus', 'consul-es', 'corpor-a']),
                  ('G', ['consul-is', 'corpor-is', 'consul-um', 'corpor-um']), ('D', ['consul-i', 'corpor-i', 'consul-ibus', 'corpor-ibus']), ('Ab', ['consul-e', 'corpor-e', 'consul-ibus', 'corpor-ibus'])],
                 w0=40, cw=106, rh=26, size=12.5, label='Tercera declinación')
    rows = [('Tema en consonante', 'consul, -is; rex, regis; corpus, -oris: G pl -um', AC), ('Tema en -i', 'civis, -is; urbs, urbis; mare, -is: G pl -ium', C4),
            ('Adjetivo 3 term.', 'acer, acris, acre', C3), ('Adjetivo 2 term.', 'fortis (m. y f.), forte (n.)', C2), ('Adjetivo 1 term.', 'felix, felicis; prudens, prudentis', C5)]
    f2 = tabla(rows, x2=150, size=12, label='Tipos de la tercera declinación')
    return [('Tercera declinación', f1, 'El nominativo singular es muy variado; la raíz sale del genitivo: corpus, corpor-is; rex, reg-is; iter, itiner-is.'),
            ('Tipos y adjetivos', f2, 'Los adjetivos de la tercera son, casi todos, de tema en -i: ablativo singular en -i y genitivo plural en -ium (fortium).')]


T = dict(
    n=5, id='tercera', titulo='La tercera declinación', bloque='Morfología nominal', saberes=['A2'],
    objetivo='Obtener la raíz de los sustantivos de la tercera declinación a partir del genitivo, distinguir temas en consonante y en -i, declinar masculinos, femeninos y neutros y concordar los adjetivos de la tercera.',
    flash=[
        '3.ª declinación: genitivo singular en -is. El nominativo varía mucho; la raíz sale del genitivo.',
        'Desinencias: -, -, -em, -is, -i, -e | -es, -es, -es, -um/-ium, -ibus, -ibus.',
        'Temas en -i: genitivo plural -ium (civium, urbium).',
        'Neutros: N = V = Ac; plural en -a (corpora, maria).',
        'Adjetivos de la 3.ª: fortis, forte; felix, felicis; acer, acris, acre.',
    ],
    cero=[
        'La tercera declinación es la más numerosa y la más variada.',
        'Su truco es que el nominativo engaña: hay que mirar el genitivo.',
        'Muchas palabras castellanas salen del acusativo de esta declinación: regem → rey, legem → ley.',
    ],
    fondo=[
        ('El genitivo manda', r'''<p>La <b>tercera declinación</b> tiene el genitivo singular en <b>-is</b> y reúne masculinos, femeninos y neutros. Su nominativo singular es muy variado (consul, rex, corpus, iter, urbs, mare), y la <b>raíz</b> se obtiene quitando -is al genitivo: rex, reg-is; miles, milit-is; corpus, corpor-is; iter, itiner-is. Por eso hay que aprender siempre el enunciado completo. A la raíz se añaden las desinencias: singular -em (Ac), -is (G), -i (D), -e (Ab); plural -es (N, V, Ac), -um (G), -ibus (D, Ab).</p>'''),
        ('Temas en consonante y en -i', r'''<p>Hay dos grandes grupos. Los de <b>tema en consonante</b> (consul, rex, miles, corpus) hacen el genitivo plural en <b>-um</b>. Los de <b>tema en -i</b> lo hacen en <b>-ium</b>, y algunos neutros, el ablativo singular en -i y el plural en -ia (mare, maris: mari, maria, marium). Reglas prácticas para reconocer los temas en -i: los <b>parisílabos</b> (mismo número de sílabas en nominativo y genitivo: civis, civis; navis, navis), los que tienen dos consonantes antes de -is (urbs, urbis; mons, montis) y los neutros en -e, -al, -ar (mare, animal, exemplar).</p>
<div class="box trap"><b>Cuidado</b> Una forma en -es puede ser nominativo, vocativo o acusativo plural. Y una en -is puede ser genitivo singular de la 3.ª o dativo/ablativo plural de la 1.ª y 2.ª: mira el enunciado.</div>'''),
        ('Los neutros de la tercera', r'''<p>Siguen la regla del neutro: nominativo, vocativo y acusativo iguales, y plural en -a: <i>corpus, corpora</i>; <i>nomen, nominis</i> «nombre», <i>nomina</i>; <i>tempus, temporis</i> «tiempo», <i>tempora</i>; <i>flumen, fluminis</i> «río», <i>flumina</i>. Atención a los neutros en -us de la tercera (corpus, tempus, genus): no son de la 2.ª, porque su genitivo es -oris o -eris.</p>'''),
        ('Adjetivos de la tercera', r'''<p>Hay adjetivos de <b>tres terminaciones</b> (acer, acris, acre «agudo»), de <b>dos</b> (fortis para masculino y femenino, forte para neutro) y de <b>una</b> (felix, felicis «feliz»; prudens, prudentis «prudente»; ingens, ingentis «enorme»), cuyo enunciado da el nominativo y el genitivo. Casi todos se declinan como temas en -i: ablativo singular en -i, neutro plural en -ia y genitivo plural en -ium. Pueden acompañar a sustantivos de cualquier declinación: <i>puella fortis, consul fortis, bellum forte</i>.</p>'''),
    ],
    reel='lat1-t5-tercera', sim=('enunciado', 'Lee el enunciado', 'Elige una palabra del diccionario: el simulador te dice qué tipo es, cómo se reconoce su declinación o conjugación y qué formas practicar.'),
    ejemplos=[
        dict(t='Obtener la raíz', enun=r'''<p>Da la raíz y el acusativo singular y plural de: <i>rex, regis (m.); lex, legis (f.); flumen, fluminis (n.); urbs, urbis (f.)</i>.</p>''',
             sol=r'''<p><i>reg-</i>: regem, reges. <i>leg-</i>: legem, leges. <i>flumin-</i>: flumen, <b>flumina</b> (neutro). <i>urb-</i>: urbem, urbes (G pl urbium, tema en -i).</p>'''),
        dict(t='Traducir', enun=r'''<p>Traduce: <i>Consules legibus urbem regebant.</i></p>''',
             sol=r'''<p><i>consules</i>: N pl (sujeto, con el verbo en plural). <i>legibus</i>: Ab pl, instrumental «con leyes». <i>urbem</i>: Ac sg, CD. → «<b>Los cónsules gobernaban la ciudad con leyes</b>».</p>'''),
        dict(t='Del latín al castellano', enun=r'''<p>Muchas palabras castellanas vienen del acusativo latino. ¿De qué forma latina vienen <i>rey, ley, nombre, ciudad</i>?</p>''',
             sol=r'''<p>rey &lt; regem; ley &lt; legem; nombre &lt; nomen (neutro: N = Ac); ciudad &lt; civitatem (de civitas, civitatis). La -m final se perdió muy pronto en el latín hablado.</p>'''),
    ],
    test=[
        dict(q='La raíz de «miles, militis» es…', o=[
            ('milit-', True, 'Se quita -is al genitivo.'),
            ('mil-', False, 'Hay que partir del genitivo.'),
            ('miles-', False, 'No.'),
            ('mile-', False, 'No.')]),
        dict(q='El genitivo plural de «civis, civis» es…', o=[
            ('civium', True, 'Parisílabo: tema en -i.'),
            ('civum', False, 'Sería tema en consonante.'),
            ('civorum', False, 'Es de la 2.ª.'),
            ('civibus', False, 'Es D/Ab pl.')]),
        dict(q='«Corpora» es…', o=[
            ('N, V o Ac plural neutro', True, 'Regla del neutro.'),
            ('Femenino singular de la 1.ª', False, 'Corpus es neutro de la 3.ª.'),
            ('Genitivo plural', False, 'Sería corporum.'),
            ('Ablativo singular', False, 'Sería corpore.')]),
        dict(q='«Fortis, forte» es un adjetivo de…', o=[
            ('Dos terminaciones de la 3.ª', True, 'fortis (m. y f.), forte (n.).'),
            ('Tres terminaciones', False, 'No.'),
            ('La 2.ª declinación', False, 'No.'),
            ('Una terminación', False, 'No.')]),
    ],
    trucos=['Nunca declines desde el nominativo: parte del genitivo.', 'Parisílabo o dos consonantes antes de -is → genitivo plural en -ium.', 'Las palabras castellanas suelen salir del acusativo: te ayudan a recordar la raíz.'],
    errores=['Tomar los neutros en -us de la 3.ª (corpus, tempus) por la 2.ª.', 'Hacer «regum» o «reges» desde el nominativo rex sin mirar el genitivo.', 'Confundir -is de la 3.ª (genitivo singular) con -is de la 1.ª y 2.ª (dativo/ablativo plural).'],
    videos=[('pFl6OtpGRhQ', 'Repaso general de las declinaciones', 'LatínOnline.es')],
    mas=r'''<p>Haz una lista de diez palabras castellanas terminadas en -ión, -dad o -or (nación, ciudad, amor) y busca su origen latino: casi todas vienen de sustantivos de la tercera declinación en acusativo.</p>''',
)
