from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Activa', 'Pasiva', 'Valor temporal']
    filas = [('Inf. presente', ['amare', 'amari', 'simultáneo']), ('Inf. perfecto', ['amavisse', 'amatum esse', 'anterior']), ('Inf. futuro', ['amaturum esse', '(amatum iri)', 'posterior']),
             ('Part. presente', ['amans, -ntis', '—', 'simultáneo']), ('Part. perfecto', ['—', 'amatus, -a, -um', 'anterior']), ('Part. futuro', ['amaturus, -a, -um', '—', 'posterior'])]
    f1 = rejilla(cab, filas, w0=110, cw=118, size=11.5, label='Infinitivos y participios')
    rows = [('Participio concertado', 'concuerda con un nombre de la oración: «que…, cuando…»', AC), ('Ablativo absoluto', 'nombre + participio en ablativo, sin relación sintáctica', C4),
            ('Gerundio', 'sustantivo verbal: amandi «de amar»', C2), ('Gerundivo', 'adjetivo verbal pasivo: amandus «que debe ser amado»', C3),
            ('Perifrástica pasiva', 'gerundivo + sum + dativo agente: «hay que»', C5), ('Supino', 'amatum «a amar» (fin); amatu «de amar»', C6)]
    f2 = tabla(rows, x2=180, size=12, label='Construcciones con formas nominales')
    return [('Formas nominales', f1, 'El infinitivo es un sustantivo verbal; el participio, un adjetivo verbal. Su tiempo es relativo al verbo principal.'),
            ('Construcciones clave', f2, 'El ablativo absoluto aparece en casi todos los textos de Eutropio y César.')]


T = dict(
    n=5, id='formas', titulo='Formas nominales: infinitivo, participio, gerundio', bloque='Morfología', saberes=['A2', 'A3'],
    objetivo='Reconocer las formas nominales del verbo y traducir las construcciones de infinitivo, el participio concertado, el ablativo absoluto, el gerundio, el gerundivo, la perifrástica pasiva y el supino.',
    flash=[
        'Infinitivos: presente (amare/amari), perfecto (amavisse/amatum esse), futuro (amaturum esse).',
        'Participios: presente amans (activo), perfecto amatus (pasivo, salvo deponentes), futuro amaturus.',
        'Participio concertado: concuerda con un nombre; se traduce con gerundio, relativo o subordinada temporal.',
        'Ablativo absoluto: sustantivo + participio en ablativo, independiente: «tomada la ciudad», «una vez que…».',
        'Gerundio (amandi, amando) y gerundivo (amandus); perifrástica pasiva: Carthago delenda est, «Cartago debe ser destruida».',
    ],
    cero=[
        'Las formas nominales son verbos que funcionan como nombres o como adjetivos.',
        'El latín ama el participio: donde nosotros ponemos una subordinada, el latín pone un participio.',
        'Si ves dos palabras en ablativo, una de ellas participio, piensa en el ablativo absoluto.',
    ],
    fondo=[
        ('El infinitivo', r'''<p>El infinitivo funciona como sustantivo neutro: sujeto (<i>errare humanum est</i>, «errar es humano») o complemento de verbos como <i>possum, volo, debeo, incipio</i>. Su gran construcción es la <b>oración de infinitivo</b> (completiva): tras verbos de decir, pensar, saber o percibir, el sujeto del infinitivo va en <b>acusativo</b>: <i>Dico Marcum venire</i>, «digo que Marco viene». Valor temporal: presente = simultáneo, perfecto = anterior, futuro = posterior al verbo principal: <i>Dixit Marcum venisse</i>, «dijo que Marco había venido».</p>'''),
        ('El participio', r'''<p>Tres participios: <b>presente</b> activo (<i>amans, amantis</i>, 3.ª declinación), <b>perfecto</b> pasivo (<i>amatus, -a, -um</i>) y <b>futuro</b> activo (<i>amaturus</i>). Los deponentes tienen participio de perfecto con valor activo (<i>secutus</i>, «habiendo seguido»). El <b>participio concertado</b> concuerda con un nombre de la oración y equivale a una subordinada: <i>Milites urbem captam incenderunt</i>, «los soldados incendiaron la ciudad (que había sido) tomada» o «tomaron la ciudad y la incendiaron». También puede sustantivarse: <i>amantes</i>, «los que aman».</p>'''),
        ('El ablativo absoluto', r'''<p>Es un sustantivo (o pronombre) y un participio <b>en ablativo</b>, que no tiene relación sintáctica con el resto de la oración: funciona como una subordinada circunstancial (temporal, causal, concesiva). Se traduce: con un participio (<i>Urbe capta, Caesar discessit</i>, «tomada la ciudad, César se marchó»), con gerundio («habiendo sido tomada la ciudad») o con una subordinada («una vez que fue tomada la ciudad», «cuando tomaron la ciudad»). Con participio de presente indica simultaneidad (<i>Augusto imperante</i>, «mientras gobernaba Augusto»). Puede faltar el participio y aparecer dos sustantivos o sustantivo y adjetivo: <i>Cicerone consule</i>, «siendo cónsul Cicerón».</p>'''),
        ('Gerundio, gerundivo y supino', r'''<p>El <b>gerundio</b> declina el infinitivo en los casos oblicuos: <i>ars amandi</i> («el arte de amar»), <i>ad pugnandum</i> («para luchar»), <i>legendo discimus</i> («aprendemos leyendo»). El <b>gerundivo</b> es un adjetivo verbal pasivo que concuerda con un nombre: <i>ad urbem capiendam</i> («para tomar la ciudad»). Con <i>sum</i> forma la <b>conjugación perifrástica pasiva</b>, que expresa obligación, con el agente en <b>dativo</b>: <i>Carthago delenda est</i>, «Cartago debe ser destruida»; <i>Nobis pugnandum est</i>, «tenemos que luchar». La <b>perifrástica activa</b> (participio de futuro + sum) indica intención: <i>pugnaturus sum</i>, «voy a luchar». El <b>supino</b> en <i>-um</i> expresa finalidad tras verbos de movimiento (<i>venerunt pacem petitum</i>, «vinieron a pedir la paz»).</p>
<div class="box trap"><b>Cuidado</b> El dativo agente de la perifrástica pasiva se traduce como sujeto: <i>mihi legendum est</i>, «tengo que leer».</div>'''),
    ],
    reel='l-t5-formas', sim=('ablabs', '¿Qué construcción es?', 'Lee la frase y decide si la forma destacada es un ablativo absoluto, un participio concertado, una oración de infinitivo, un gerundio o una perifrástica.'),
    ejemplos=[
        dict(t='Ablativo absoluto', enun=r'''<p>Traduce: <i>Hannibale victo, Romani Hispaniam occupaverunt.</i></p>''',
             sol=r'''<p><i>Hannibale victo</i>: ablativo absoluto (<i>Hannibale</i>, ablativo de <i>Hannibal</i>; <i>victo</i>, participio de perfecto pasivo de <i>vinco</i>). Valor temporal-causal, anterior. «Vencido Aníbal, los romanos ocuparon Hispania» o «una vez que Aníbal fue vencido…».</p>'''),
        dict(t='Infinitivo', enun=r'''<p>Traduce: <i>Nuntii dicunt hostes castra posuisse.</i></p>''',
             sol=r'''<p>Oración de infinitivo, CD de <i>dicunt</i>. Sujeto del infinitivo en acusativo: <i>hostes</i>; infinitivo de perfecto activo <i>posuisse</i> (anterior); CD <i>castra</i>. «Los mensajeros dicen que los enemigos han establecido el campamento». Atención: <i>hostes</i> y <i>castra</i> son los dos acusativos; el sentido decide cuál es el sujeto.</p>'''),
        dict(t='Perifrástica', enun=r'''<p>Traduce: <i>Patria omnibus civibus defendenda est.</i></p>''',
             sol=r'''<p>Conjugación perifrástica pasiva: <i>defendenda est</i> (gerundivo de <i>defendo</i> + <i>est</i>) con el agente en dativo <i>omnibus civibus</i>. «La patria debe ser defendida por todos los ciudadanos» o, mejor, «todos los ciudadanos deben defender la patria».</p>'''),
    ],
    test=[
        dict(q='Urbe capta es…', o=[
            ('Un ablativo absoluto', True, 'Sustantivo + participio en ablativo.'),
            ('Un participio concertado con el sujeto', False, 'No concuerda con nada.'),
            ('Una perifrástica', False, 'No hay sum.'),
            ('Un gerundio', False, 'No.')]),
        dict(q='El sujeto de una oración de infinitivo va en…', o=[
            ('Acusativo', True, 'Dico Marcum venire.'),
            ('Nominativo', False, 'No.'),
            ('Ablativo', False, 'No.'),
            ('Dativo', False, 'No.')]),
        dict(q='amandus, -a, -um es…', o=[
            ('El gerundivo', True, 'Adjetivo verbal pasivo.'),
            ('El participio de presente', False, 'amans.'),
            ('El participio de futuro', False, 'amaturus.'),
            ('El supino', False, 'amatum.')]),
        dict(q='El infinitivo de perfecto expresa una acción…', o=[
            ('Anterior a la del verbo principal', True, 'dixit eum venisse.'),
            ('Simultánea', False, 'Presente.'),
            ('Posterior', False, 'Futuro.'),
            ('Habitual', False, 'No.')]),
    ],
    trucos=['Participio en ablativo + nombre en ablativo al principio de la frase = ablativo absoluto casi seguro.', 'Traduce el ablativo absoluto primero con «una vez que…» y luego simplifica.', 'Verbo de lengua + acusativo + infinitivo = «que…».'],
    errores=['Traducir el ablativo absoluto como complemento circunstancial con «con».', 'Olvidar el valor temporal relativo del infinitivo.', 'Confundir gerundio y gerundivo.'],
    videos=[('ApVXquhYlhU', 'El ablativo absoluto (sintaxis y traducción)', 'Didáctica del Latín'), ('hi0fqk_D5xM', 'Traducción de infinitivos en latín', 'Laura Lamata')],
    mas=r'''<p>Lee en traducción bilingüe el <i>Breviario</i> de Eutropio y localiza tres ablativos absolutos. El texto latino está en <a href="https://www.thelatinlibrary.com/eutropius.html" rel="noopener" target="_blank">The Latin Library</a>.</p>''',
)
