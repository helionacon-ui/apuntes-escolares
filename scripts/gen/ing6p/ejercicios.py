from ej import *

E = {
    1: [
        huecos('Completa: «My brother [[has]] got a dog. We [[have]] got a cat.»', ['he/she/it → has got.'], ['My brother (= he) has got.', 'We have got.'], sel=True),
        opc('«This is my aunt. ___ name is Rosa.»', ['Her', 'His', 'Your'], 0, ['Rosa es una mujer.'], ['her = de ella.']),
        opc('¿Cómo dices «tengo 11 años»?', ["I'm 11.", 'I have 11 years.', 'I has 11.'], 0, ['En inglés se usa el verbo be.'], ["I'm 11 (I am eleven)."]),
    ],
    2: [
        opc('¿Cómo dices las 7:15?', ["It's quarter past seven.", "It's quarter to seven.", "It's half past seven."], 0, ['quarter past = y cuarto.'], ['7:15 = quarter past seven.']),
        opc('¿Cómo se lee 4 de mayo?', ['the fourth of May', 'the four of May', 'May four'], 0, ['Las fechas usan ordinales.'], ['the 4th of May = the fourth of May.']),
        rel('Une cada ordinal.', [('1st', 'first'), ('2nd', 'second'), ('3rd', 'third'), ('20th', 'twentieth')], ['first, second, third son irregulares.'], ['1st first.', '2nd second.', '3rd third.', '20th twentieth.']),
    ],
    3: [
        huecos('Completa: «She [[goes]] to school by bus. She [[doesn\'t|does not]] walk.»', ['he/she/it: el verbo lleva -s (go → goes).', 'Negativa: doesn\'t + verbo.'], ['She goes.', "She doesn't walk."]),
        opc('«___ your brother play the piano?»', ['Does', 'Do', 'Is'], 0, ['your brother = he.'], ['Con he/she/it: Does…?']),
        rel('Une cada asignatura.', [('Maths', 'Matemáticas'), ('Science', 'Ciencias'), ('PE', 'Educación Física'), ('Art', 'Plástica')], ['PE = Physical Education.'], ['Maths: Matemáticas.', 'Science: Ciencias.', 'PE: Educación Física.', 'Art: Plástica.']),
    ],
    4: [
        huecos('Completa: «There is [[some]] milk, but there isn\'t [[any]] bread.»', ['some en afirmativa; any en negativa y pregunta.'], ['Afirmativa → some.', 'Negativa → any.'], sel=True),
        opc('«Would you like some juice?» — Respuesta educada:', ['Yes, please.', 'Give me.', 'I want.'], 0, ['please.'], ['Yes, please / No, thank you.']),
        rel('Une cada comida del día.', [('breakfast', 'desayuno'), ('lunch', 'comida (mediodía)'), ('dinner', 'cena')], ['break + fast: romper el ayuno.'], ['breakfast: desayuno.', 'lunch: comida.', 'dinner: cena.']),
    ],
    5: [
        opc('«The library is ___ the bank and the café.» (está en medio)', ['between', 'behind', 'under'], 0, ['En medio de dos cosas.'], ['between = entre.']),
        huecos('Completa: «There [[are]] three bedrooms and there [[is]] a garden.»', ['Plural → are; singular → is.'], ['three bedrooms → there are.', 'a garden → there is.'], sel=True),
        orden('Ordena las indicaciones para ir al parque: sigue recto, gira a la izquierda y lo verás.', ['Go straight on.', 'Turn left.', "The park is on your right."], ['Primero se sigue recto.'], ['Go straight on → Turn left → The park is on your right.']),
    ],
    6: [
        rel('Une cada parte del animal.', [('wings', 'alas'), ('tail', 'cola'), ('fins', 'aletas'), ('feathers', 'plumas')], ['Las aves tienen wings y feathers.'], ['wings: alas.', 'tail: cola.', 'fins: aletas.', 'feathers: plumas.']),
        vf('¿Verdadero o falso?', [('A penguin can fly.', False), ('A whale can swim.', True), ("A camel can't live in the desert.", False)], ['can = puede.'], ['El pingüino no vuela.', 'La ballena nada.', 'El camello sí vive en el desierto.']),
        opc('¿Cuál está bien?', ['a big whale', 'a whale big', 'a bigs whale'], 0, ['El adjetivo va antes y no cambia.'], ['Adjetivo + nombre; el adjetivo no lleva -s.']),
    ],
    7: [
        txt('Escribe la forma -ing de <b>swim</b>.', ['swimming'], ['Vocal corta + consonante: se dobla la consonante.'], ['swim → swimming (doble m).']),
        huecos('Completa: «Look! The children [[are]] playing in the snow.»', ['the children = they.'], ['they → are playing.'], sel=True, extra=['is', 'am']),
        rel('Une cada estación.', [('spring', 'primavera'), ('summer', 'verano'), ('autumn', 'otoño'), ('winter', 'invierno')], ['summer: hace calor.'], ['spring primavera, summer verano, autumn otoño, winter invierno.']),
    ],
    8: [
        rel('Une cada actividad con su verbo.', [('cycling', 'go'), ('basketball', 'play'), ('judo', 'do')], ['-ing: go; pelota: play; arte marcial: do.'], ['go cycling.', 'play basketball.', 'do judo.']),
        opc('Colocación del adverbio:', ['I sometimes go swimming.', 'I go sometimes swimming.', 'Sometimes I swimming go.'], 0, ['El adverbio de frecuencia va antes del verbo principal.'], ['I sometimes go swimming.']),
        opc('«How often do you play tennis?» — Dos veces por semana:', ['Twice a week.', 'Two times week.', 'Second week.'], 0, ['twice = dos veces.'], ['Twice a week.']),
    ],
    9: [
        huecos('Completa: «Yesterday I [[was]] at home and my friends [[were]] at the park.»', ['I/he/she/it → was; you/we/they → were.'], ['I → was.', 'my friends (they) → were.'], sel=True),
        txt('Escribe el pasado de <b>play</b>.', ['played'], ['Verbo regular: + -ed.'], ['play → played.']),
        opc('Negativa en pasado:', ["I didn't watch TV.", "I didn't watched TV.", "I not watched TV."], 0, ["Después de didn't va el verbo en forma base."], ["didn't + base: I didn't watch."]),
    ],
    10: [
        rel('Une cada verbo con su pasado.', [('go', 'went'), ('see', 'saw'), ('eat', 'ate'), ('have', 'had')], ['Son irregulares: hay que aprenderlos.'], ['go → went.', 'see → saw.', 'eat → ate.', 'have → had.']),
        orden('Ordena los conectores de un cuento.', ['Once upon a time…', 'One day…', 'Suddenly…', 'In the end…'], ['¿Cómo empiezan los cuentos?'], ['Once upon a time → One day → Suddenly → In the end.']),
        txt('Escribe el pasado de <b>make</b>.', ['made'], ['Es irregular.'], ['make → made.']),
    ],
    11: [
        txt('Escribe el comparativo de <b>big</b>.', ['bigger'], ['Se dobla la g.'], ['big → bigger.']),
        opc('«An elephant is ___ than a dog.»', ['bigger', 'more big', 'biggest'], 0, ['Comparativo de adjetivo corto: -er than.'], ['bigger than.']),
        opc('El superlativo de <b>good</b> es…', ['the best', 'the goodest', 'the better'], 0, ['Es irregular: good → better → …'], ['good → better → the best.']),
    ],
    12: [
        huecos('Completa: «Next summer I [[am]] going to visit my grandma.»', ['be going to + verbo.'], ['I → am going to.'], sel=True, extra=['is', 'are']),
        rel('Une cada fiesta.', [('Thanksgiving', 'Acción de Gracias (EE. UU.)'), ('Bonfire Night', 'hogueras y fuegos el 5 de noviembre'), ('Halloween', '31 de octubre')], ['Bonfire = hoguera.'], ['Thanksgiving: Acción de Gracias.', 'Bonfire Night: 5 de noviembre.', 'Halloween: 31 de octubre.']),
        opc('Para despedirte en un mensaje a un amigo escribes…', ['See you soon!', 'Dear Sir,', 'Yours faithfully'], 0, ['Es informal.'], ['See you soon! es informal y cercano.']),
    ],
}
