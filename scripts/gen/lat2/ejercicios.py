from ej import *

E = {
    1: [
        rel('Une cada caso con su función principal.', [('nominativo', 'sujeto y atributo'), ('acusativo', 'complemento directo'), ('genitivo', 'complemento del nombre'), ('dativo', 'complemento indirecto'), ('ablativo', 'complemento circunstancial')], ['El vocativo es la llamada.'], ['Nom. sujeto, Ac. CD, Gen. CN, Dat. CI, Abl. CC.']),
        opc('En latín, la función de una palabra la indica…', ['su desinencia (caso)', 'su posición en la frase', 'la preposición siempre'], 0, ['Lengua flexiva.'], ['La desinencia.']),
        orden('Ordena el método de traducción.', ['Leer el texto entero', 'Localizar los verbos', 'Delimitar las oraciones', 'Buscar sujeto y complementos', 'Traducir y revisar'], ['El verbo primero.'], ['Leer → verbos → oraciones → funciones → traducir.']),
    ],
    2: [
        rel('Declinación según el genitivo singular.', [('-ae', '1.ª'), ('-i', '2.ª'), ('-is', '3.ª'), ('-us', '4.ª'), ('-ei', '5.ª')], ['rosae, domini, regis, manus, rei.'], ['1.ª -ae, 2.ª -i, 3.ª -is, 4.ª -us, 5.ª -ei.']),
        opc('Los neutros en plural terminan en nominativo y acusativo en…', ['-a', '-es', '-i'], 0, ['templa, corpora.'], ['-a.']),
        rel('Comparativos irregulares.', [('bonus', 'melior'), ('malus', 'peior'), ('magnus', 'maior'), ('parvus', 'minor')], ['mejor, peor, mayor, menor.'], ['melior, peior, maior, minor.']),
    ],
    3: [
        rel('Une cada demostrativo.', [('hic, haec, hoc', 'este'), ('iste, ista, istud', 'ese'), ('ille, illa, illud', 'aquel'), ('ipse, ipsa, ipsum', 'él mismo (enfático)')], ['hic: cerca de mí.'], ['hic este, iste ese, ille aquel, ipse mismo.']),
        opc('En «Puer, quem vidi, venit», «quem» está en acusativo porque…', ['es CD de «vidi» en la subordinada', 'concuerda en caso con «puer»', 'es sujeto'], 0, ['El caso lo da su función.'], ['Es CD dentro de la relativa.']),
        txt('Genitivo singular de «ille».', ['illius'], ['Pronominal: -ius.'], ['illius.']),
    ],
    4: [
        rel('Tema de cada forma en «amo, amas, amare, amavi, amatum».', [('amabat', 'presente'), ('amaverat', 'perfecto'), ('amatus est', 'supino')], ['Pasiva perfectiva con participio.'], ['amabat presente; amaverat perfecto; amatus est supino.']),
        rel('Analiza.', [('amabamus', 'pretérito imperfecto, 1.ª pl., activa'), ('amantur', 'presente, 3.ª pl., pasiva'), ('amavisti', 'perfecto, 2.ª sg., activa')], ['-ba-: imperfecto; -ntur: pasiva.'], ['Imperfecto 1.ª pl.; presente pasiva 3.ª pl.; perfecto 2.ª sg.']),
        opc('«sequor, sequi, secutus sum» es un verbo…', ['deponente: forma pasiva y significado activo', 'irregular', 'impersonal'], 0, ['Significa «seguir».'], ['Deponente.']),
    ],
    5: [
        opc('Traduce «Urbe capta, milites discesserunt».', ['Tomada la ciudad, los soldados se marcharon.', 'La ciudad tomó a los soldados.', 'Los soldados toman la ciudad.'], 0, ['Ablativo absoluto.'], ['«Tomada la ciudad…» (ablativo absoluto).']),
        opc('«Carthago delenda est» significa…', ['Cartago debe ser destruida', 'Cartago fue destruida', 'Cartago destruye'], 0, ['Perifrástica pasiva.'], ['Cartago debe ser destruida.']),
        rel('Forma nominal.', [('amans', 'participio de presente'), ('amatus', 'participio de perfecto'), ('amaturus', 'participio de futuro'), ('amandi', 'gerundio')], ['-ns presente; -tus perfecto; -turus futuro.'], ['amans, amatus, amaturus, amandi.']),
    ],
    6: [
        rel('Complemento de lugar.', [('ad urbem', 'adónde'), ('in urbe', 'dónde'), ('ex urbe', 'de dónde'), ('per urbem', 'por dónde')], ['in + Ab: dónde.'], ['ad + Ac adónde; in + Ab dónde; ex + Ab de dónde; per + Ac por dónde.']),
        opc('«Mihi est liber» se traduce…', ['Tengo un libro', 'El libro es para mí', 'Soy un libro'], 0, ['Dativo posesivo.'], ['Tengo un libro.']),
        opc('En «prima luce», el ablativo expresa…', ['tiempo «cuándo» (al amanecer)', 'instrumento', 'agente'], 0, ['Sin preposición.'], ['Tiempo: al amanecer.']),
    ],
    7: [
        opc('«Dico Caesarem venire». Caesarem está en acusativo porque…', ['es el sujeto del infinitivo (completiva de infinitivo)', 'es CD de dico', 'es dirección'], 0, ['Verbo de lengua + infinitivo.'], ['Sujeto del infinitivo: «Digo que César viene».']),
        opc('«Timeo ne veniat» significa…', ['Temo que venga', 'Temo que no venga', 'No temo que venga'], 0, ['ne tras verbos de temor.'], ['Temo que venga.']),
        rel('Conjunción coordinante.', [('et, -que', 'copulativa'), ('aut, vel', 'disyuntiva'), ('sed, autem', 'adversativa'), ('nam, enim', 'causal')], ['sed: pero.'], ['Copulativa, disyuntiva, adversativa y causal.']),
    ],
    8: [
        rel('Valor de la subordinada.', [('cum + subjuntivo (imperfecto)', 'cum histórico: como, cuando'), ('ut / ne + subjuntivo tras verbo de movimiento', 'final'), ('tam… ut + subjuntivo', 'consecutiva'), ('quamquam + indicativo', 'concesiva')], ['tam… ut: tan… que.'], ['Cum histórico, final, consecutiva y concesiva.']),
        opc('«Postquam venit, cenavimus» se traduce…', ['Después de que llegó, cenamos', 'Para que llegara, cenamos', 'Aunque llegó, cenamos'], 0, ['Postquam + perfecto.'], ['Temporal: después de que llegó.']),
        opc('«Si vis pacem, para bellum». La subordinada es…', ['condicional', 'final', 'causal'], 0, ['si = si.'], ['Condicional: «Si quieres la paz, prepara la guerra».']),
    ],
    9: [
        rel('Evoluciona (palabra patrimonial).', [('filium', 'hijo'), ('noctem', 'noche'), ('clavem', 'llave'), ('lupum', 'lobo')], ['f- > h-; -ct- > -ch-; cl- > ll-; -p- > -b-.'], ['hijo, noche, llave, lobo.']),
        opc('¿De qué caso parten casi todas las palabras castellanas?', ['del acusativo', 'del nominativo', 'del genitivo'], 0, ['rosam > rosa.'], ['Del acusativo.']),
        opc('En «pŏrtam > puerta», la ŏ tónica…', ['diptonga en ue', 'se pierde', 'pasa a u'], 0, ['Diptongación.'], ['ŏ tónica > ue.']),
    ],
    10: [
        rel('Significado del latinismo.', [('in situ', 'en el lugar'), ('motu proprio', 'por propia iniciativa'), ('per capita', 'por cabeza'), ('sui generis', 'peculiar, de su propio género')], ['Se escriben en cursiva.'], ['in situ, motu proprio, per capita, sui generis.']),
        opc('¿Qué ciudad actual corresponde a Carthago Nova?', ['Cartagena', 'Cartago', 'Lorca'], 0, ['Puerto romano.'], ['Cartagena.']),
        rel('Raíz culta.', [('-cida', 'que mata'), ('-voro', 'que come'), ('-fero', 'que lleva'), ('-forme', 'con forma de')], ['insecticida, carnívoro.'], ['-cida, -voro, -fero, -forme.']),
    ],
    11: [
        rel('Une cada obra con su autor.', [('Eneida', 'Virgilio'), ('Metamorfosis', 'Ovidio'), ('Guerra de las Galias', 'César'), ('Catilinarias', 'Cicerón')], ['César escribe en 3.ª persona.'], ['Virgilio, Ovidio, César y Cicerón.']),
        rel('Autor hispano y su ciudad.', [('Séneca', 'Córdoba'), ('Marcial', 'Bílbilis'), ('Quintiliano', 'Calahorra')], ['Bílbilis, cerca de Calatayud.'], ['Séneca, Marcial y Quintiliano.']),
        opc('El tópico «carpe diem» procede de…', ['Horacio', 'Plauto', 'Tito Livio'], 0, ['Lírica.'], ['Horacio.']),
    ],
    12: [
        rel('Nombre griego del dios latino.', [('Júpiter', 'Zeus'), ('Minerva', 'Atenea'), ('Venus', 'Afrodita'), ('Marte', 'Ares')], ['Minerva, diosa de la sabiduría.'], ['Zeus, Atenea, Afrodita y Ares.']),
        num('Año tradicional de la fundación de Roma (a. C.).', 753, ['Rómulo y Remo.'], ['753 a. C.']),
        opc('«Las hilanderas» de Velázquez recrea el mito de…', ['Aracne', 'Dafne', 'Ícaro'], 0, ['La tejedora que desafió a Minerva.'], ['Aracne.']),
    ],
}
