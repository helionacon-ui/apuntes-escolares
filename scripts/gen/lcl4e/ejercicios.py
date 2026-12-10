from ej import *

E = {
    1: [
        rel('Une cada variedad con su tipo.', [('el habla de Murcia', 'geográfica (dialecto)'), ('un registro formal en una entrevista de trabajo', 'situacional'), ('la forma de hablar según el nivel de estudios', 'social')],
            ['Geográfica: depende del lugar.'], ['Murcia: geográfica.', 'Entrevista: situacional (registro).', 'Nivel de estudios: social.']),
        vf('Rasgos del habla murciana…', [('diminutivo -ico', True), ('aspiración o pérdida de -s final', True), ('pronunciar la «ll» como «y» es exclusivo de Murcia', False)], ['El yeísmo está en casi todo el mundo hispano.'], ['-ico y la -s aspirada son típicos.', 'El yeísmo es general.']),
        opc('Decir que un dialecto es «peor» que otro es…', ['un prejuicio lingüístico', 'un hecho científico', 'una norma de la RAE'], 0, ['Todas las variedades son válidas.'], ['Es un prejuicio que discrimina a las personas.']),
    ],
    2: [
        opc('¿Cuál está mejor formulado como <b>tema</b>?', ['La importancia de la lectura en la adolescencia', 'El texto habla de que leer es bueno y que los jóvenes deberían leer más porque…', 'Leer'], 0,
            ['El tema es una frase breve, normalmente nominal.'], ['Breve, nominal y preciso: la primera.']),
        rel('Une cada estructura con dónde está la idea principal.', [('deductiva', 'al principio'), ('inductiva', 'al final'), ('encuadrada', 'al principio y al final')], ['Deducir: de lo general a lo particular.'], ['Deductiva: al principio.', 'Inductiva: al final.', 'Encuadrada: en ambos.']),
        vf('Un buen resumen…', [('ocupa aproximadamente un 20-25 % del original', True), ('usa tus propias palabras', True), ('incluye tu opinión', False)], ['Objetivo y breve.'], ['Breve, con tus palabras y sin opinión.']),
    ],
    3: [
        rel('Une cada falacia.', [('«No le hagas caso, que suspendió el año pasado»', 'ad hominem'), ('«Todos los jóvenes son irresponsables»', 'generalización'), ('«O estás conmigo o contra mí»', 'falso dilema'), ('«Lo hace todo el mundo, así que está bien»', 'popularidad')],
            ['Ad hominem ataca a la persona, no al argumento.'], ['Ataque personal: ad hominem.', 'Todos…: generalización.', 'Solo dos opciones: falso dilema.', 'Todo el mundo: popularidad.']),
        orden('Ordena la estructura de un texto argumentativo.', ['Introducción', 'Tesis', 'Argumentos', 'Conclusión'], ['La conclusión cierra.'], ['Introducción, tesis, argumentos (y contraargumentos) y conclusión.']),
        rel('¿Género informativo o de opinión?', [('noticia', 'informativo'), ('editorial', 'opinión'), ('reportaje', 'informativo'), ('columna', 'opinión')], ['El editorial expresa la opinión del periódico.'], ['Noticia y reportaje: informativos.', 'Editorial y columna: opinión.']),
    ],
    4: [
        rel('Une cada conector con su tipo.', [('sin embargo', 'adversativo'), ('por tanto', 'consecutivo'), ('además', 'aditivo'), ('porque', 'causal')], ['Adversativo: oposición.'], ['sin embargo: adversativo.', 'por tanto: consecutivo.', 'además: aditivo.', 'porque: causal.']),
        opc('En «Compré manzanas y peras. Las dejé en la mesa», «las» es un mecanismo de…', ['referencia (anáfora)', 'catáfora', 'repetición'], 0, ['Remite a algo dicho antes.'], ['«Las» recupera «manzanas y peras»: anáfora (cohesión gramatical).']),
        opc('«Fruta» respecto a «manzana» es un…', ['hiperónimo', 'hipónimo', 'antónimo'], 0, ['El término general.'], ['Fruta es el hiperónimo; manzana, el hipónimo.']),
    ],
    5: [
        rel('Clasifica cada palabra.', [('panadero', 'derivada'), ('sacacorchos', 'compuesta'), ('enrojecer', 'parasintética'), ('ONU', 'sigla')], ['Parasintética: prefijo y sufijo a la vez.'], ['pan + -ero: derivada.', 'saca + corchos: compuesta.', 'en- + roj + -ecer: parasintética.', 'ONU: sigla.']),
        huecos('En «niñas», el lexema es [[niñ]] y los morfemas flexivos son -a (género) y [[-s|s]] (número).', ['El lexema lleva el significado.'], ['niñ-: lexema.', '-a: femenino; -s: plural.']),
        opc('«Banco» (asiento) y «banco» (de peces) son…', ['polisemia u homonimia', 'sinonimia', 'antonimia'], 0, ['Misma forma, distinto significado.'], ['Misma forma y significados distintos.']),
    ],
    6: [
        huecos('En «Le regalé un libro a mi hermana», «un libro» es [[CD]] y «a mi hermana» es [[CI]].', ['CD → lo; CI → le.'], ['Lo regalé → CD.', 'Le regalé → CI.'], sel=True, extra=['Sujeto', 'Atributo']),
        opc('En «Los alumnos llegaron cansados», «cansados» es…', ['complemento predicativo', 'atributo', 'complemento directo'], 0, ['Concuerda con el sujeto y el verbo no es copulativo.'], ['Llegar no es copulativo y cansados concuerda con alumnos: C. Predicativo.']),
        opc('¿Cuál es impersonal?', ['Hace mucho frío.', 'Hago los deberes.', 'Ellos hacen ruido.'], 0, ['Sin sujeto posible.'], ['«Hacer» referido al tiempo: impersonal.']),
    ],
    7: [
        rel('Une cada oración con su tipo.', [('Estudia o vete a jugar.', 'coordinada disyuntiva'), ('Quería ir, pero llovía.', 'coordinada adversativa'), ('Llegó, saludó, se fue.', 'yuxtapuesta')], ['Yuxtapuestas: sin nexo.'], ['o: disyuntiva.', 'pero: adversativa.', 'comas sin nexo: yuxtapuestas.']),
        opc('En «Me dijo que vendría», la subordinada «que vendría» funciona como…', ['CD', 'sujeto', 'atributo'], 0, ['Sustitúyela por «eso»: me dijo eso → «lo» dijo.'], ['Me lo dijo: CD (sustantiva).']),
        opc('En «Me gusta que vengas», «que vengas» es…', ['sujeto', 'CD', 'CI'], 0, ['¿Qué me gusta?'], ['Eso me gusta: sujeto.']),
    ],
    8: [
        opc('«Los alumnos, que estaban cansados, salieron antes». La relativa es…', ['explicativa', 'especificativa', 'adverbial'], 0, ['Va entre comas.'], ['Entre comas: explicativa (se refiere a todos los alumnos).']),
        rel('Une cada subordinada adverbial con su tipo.', [('Si llueve, no iremos.', 'condicional'), ('Aunque llueva, iremos.', 'concesiva'), ('Estudia para aprobar.', 'final'), ('No vino porque estaba enfermo.', 'causal')], ['Concesiva: obstáculo que no impide.'], ['si: condicional.', 'aunque: concesiva.', 'para: final.', 'porque: causal.']),
        opc('En «El libro que leí es genial», «que» funciona dentro de la subordinada como…', ['CD', 'sujeto', 'CI'], 0, ['Leí el libro → lo leí.'], ['Leí «que» (= el libro): CD.']),
    ],
    9: [
        rel('Une cada autor con su obra.', [('Zorrilla', 'Don Juan Tenorio'), ('Bécquer', 'Rimas'), ('Clarín', 'La Regenta'), ('Galdós', 'Fortunata y Jacinta')], ['Bécquer es posromántico.'], ['Zorrilla: Tenorio.', 'Bécquer: Rimas.', 'Clarín: La Regenta.', 'Galdós: Fortunata y Jacinta.']),
        rel('¿Romanticismo o Realismo?', [('exaltación del yo y rebeldía', 'Romanticismo'), ('observación de la sociedad burguesa', 'Realismo'), ('evasión a lugares exóticos', 'Romanticismo'), ('narrador omnisciente', 'Realismo')], ['El Realismo retrata la realidad.'], ['Yo y evasión: Romanticismo.', 'Sociedad y narrador omnisciente: Realismo.']),
        opc('La «Canción del pirata» es de…', ['Espronceda', 'Bécquer', 'Galdós'], 0, ['Libertad y rebeldía romántica.'], ['José de Espronceda.']),
    ],
    10: [
        rel('Une cada autor con su movimiento u obra.', [('Rubén Darío', 'Modernismo'), ('Valle-Inclán', 'Luces de bohemia (esperpento)'), ('Antonio Machado', 'Campos de Castilla'), ('Ramón Gómez de la Serna', 'greguerías')], ['Darío es el gran modernista.'], ['Darío: Modernismo.', 'Valle: esperpento.', 'Machado: Campos de Castilla.', 'Ramón: greguerías.']),
        opc('El tema central de la Generación del 98 es…', ['el «problema de España»', 'el exotismo oriental', 'la vida en la ciudad moderna'], 0, ['Tras el desastre de 1898.'], ['La decadencia y el «problema de España».']),
        vf('Rasgos del Modernismo…', [('musicalidad', True), ('sinestesias', True), ('realismo social crudo', False)], ['Belleza y sensorialidad.'], ['Musicalidad, exotismo, sinestesias.']),
    ],
    11: [
        num('¿En qué año fue el homenaje a Góngora que da nombre a la generación?', 1927, ['Tercer centenario de su muerte (1627).'], ['1627 + 300 = 1927.']),
        rel('Une cada obra con su autor.', [('Romancero gitano', 'Lorca'), ('El rayo que no cesa', 'Miguel Hernández'), ('La casa de Bernarda Alba', 'Lorca'), ('Viento del pueblo', 'Miguel Hernández')], ['Hernández nació en Orihuela.'], ['Romancero gitano y Bernarda Alba: Lorca.', 'El rayo que no cesa y Viento del pueblo: Hernández.']),
        num('Mide el verso «<i>Verde que te quiero verde</i>» (Lorca). ¿Cuántas sílabas métricas?', 8, ['Ver-de-que-te-quie-ro-ver-de.', 'Termina en palabra llana.'], ['Ver-de-que-te-quie-ro-ver-de: 8 sílabas.', 'Final llano: no se suma ni resta. Octosílabo.']),
    ],
    12: [
        rel('Une cada obra con su década o movimiento.', [('La familia de Pascual Duarte', 'años 40: tremendismo'), ('El Jarama', 'años 50: realismo social'), ('Tiempo de silencio', 'años 60: experimentación'), ('Cien años de soledad', 'boom hispanoamericano')], ['El boom es hispanoamericano.'], ['Pascual Duarte: 40.', 'El Jarama: 50.', 'Tiempo de silencio: 60.', 'Cien años: boom.']),
        opc('El «realismo mágico» se asocia sobre todo a…', ['García Márquez', 'Buero Vallejo', 'Cela'], 0, ['Macondo.'], ['Gabriel García Márquez.']),
        opc('«Historia de una escalera» es una obra de teatro de…', ['Buero Vallejo', 'Lorca', 'Delibes'], 0, ['Teatro de posguerra.'], ['Antonio Buero Vallejo (1949).']),
    ],
}
