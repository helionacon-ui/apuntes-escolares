from ej import *

E = {
    1: [
        huecos('Completa con el verbo <i>be</i>: «I [[am]] Lucía. She [[is]] my sister. We [[are]] from Cartagena.»',
               ['I am, you are, he/she/it is, we/they are.'], ['I → am.', 'She → is.', 'We → are.'], sel=True, extra=['be']),
        opc('«This is my brother. ___ name is Pablo.»', ['His', 'Her', 'My'], 0, ['Pablo es un chico: «de él».'], ['his = de él; her = de ella.', 'His name is Pablo.']),
        opc('¿Qué frase está bien?', ['She has got a cat.', 'She have got a cat.', 'She is got a cat.'], 0, ['Con he/she/it usamos has got.'], ['I/you/we/they have got; he/she/it has got.']),
    ],
    2: [
        txt('Escribe en inglés el número <b>45</b>.', ['forty-five', 'forty five', 'fortyfive'], ['40 = forty (¡sin u!).', 'Se une con guion: …-five.'], ['40 = forty, 5 = five.', '45 = forty-five.']),
        rel('Une cada número.', [('13', 'thirteen'), ('30', 'thirty'), ('50', 'fifty'), ('100', 'one hundred')],
            ['-teen para 13-19; -ty para las decenas.'], ['13 thirteen.', '30 thirty.', '50 fifty.', '100 one hundred.']),
        opc('Para preguntar cuántos lápices hay dices…', ['How many pencils are there?', 'How old are you?', 'What colour is it?'], 0, ['many = muchos/cuántos.'], ['How many…? pregunta la cantidad.']),
    ],
    3: [
        rel('Une cada preposición con su significado.', [('in', 'dentro de'), ('on', 'encima de'), ('under', 'debajo de'), ('behind', 'detrás de')],
            ['under the table = debajo de la mesa.'], ['in: dentro.', 'on: encima.', 'under: debajo.', 'behind: detrás.']),
        opc('«The rubber is ___ the pencil case» (está dentro).', ['in', 'on', 'under'], 0, ['Dentro de…'], ['Dentro = in.']),
        opc('Para pedir ir al baño dices…', ['Can I go to the toilet, please?', 'Sit down, please!', 'Open your books!'], 0, ['Can I…? = ¿puedo…?'], ['Can I go to the toilet, please? = ¿Puedo ir al baño, por favor?']),
    ],
    4: [
        rel('Une cada parte del cuerpo.', [('fingers', 'dedos de la mano'), ('feet', 'pies'), ('mouth', 'boca'), ('hair', 'pelo')], ['foot = pie; feet = pies.'], ['fingers: dedos.', 'feet: pies.', 'mouth: boca.', 'hair: pelo.']),
        opc('«She has got long hair» significa…', ['Ella tiene el pelo largo', 'Ella es alta', 'Ella tiene los ojos azules'], 0, ['long = largo.'], ['long hair = pelo largo.']),
        opc('«Has he got blue eyes?» — «Yes, …»', ['he has', 'he is', 'he does'], 0, ['Se contesta con el mismo verbo: has.'], ['Has he got…? — Yes, he has / No, he hasn\'t.']),
    ],
    5: [
        huecos('Completa: «I get up at seven. My brother [[gets]] up at eight.»', ['Con he/she/it el verbo lleva -s.'], ['he/she/it → gets.']),
        opc('Son las 8:30. ¿Cómo lo dices?', ["It's half past eight.", "It's eight o'clock.", "It's half past nine."], 0, ['half past = y media.'], ['8:30 = half past eight.']),
        orden('Ordena los días desde el lunes.', ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], ['El fin de semana va al final.'], ['Monday… Friday, y el weekend: Saturday y Sunday.']),
    ],
    6: [
        opc('«Do you like fish?» — «No, …»', ["I don't", "I doesn't", "I not"], 0, ['Do you…? — Yes, I do / No, I don\'t.'], ["No, I don't."]),
        huecos('Completa con a o an: «[[an]] apple» y «[[a]] banana».', ['Delante de vocal usamos an.'], ['apple empieza por vocal: an apple.', 'banana empieza por consonante: a banana.'], sel=True),
        opc('Para pedir agua con educación dices…', ['Can I have some water, please?', 'Give me water!', 'I like water.'], 0, ['please = por favor.'], ['Can I have…, please? es la forma educada.']),
    ],
    7: [
        huecos('Completa: «There [[is]] a bed and there [[are]] two chairs.»', ['Uno: there is. Varios: there are.'], ['a bed (uno) → there is.', 'two chairs (varios) → there are.'], sel=True),
        rel('Une cada mueble con su habitación.', [('bath', 'bathroom'), ('bed', 'bedroom'), ('fridge', 'kitchen'), ('sofa', 'living room')], ['fridge = nevera.'], ['bath: bathroom.', 'bed: bedroom.', 'fridge: kitchen.', 'sofa: living room.']),
        opc('«Are there any plants?» — «No, …»', ["there aren't", "there isn't", "they don't"], 0, ['Pregunta con are → respuesta con are.'], ["No, there aren't."]),
    ],
    8: [
        vf('¿Verdadero o falso?', [('A dolphin can swim.', True), ('A fish can walk.', False), ('A bird can fly.', True), ("A snake can't run.", True)],
           ['can = puede; can\'t = no puede.'], ['Los delfines nadan: verdadero.', 'Los peces no andan: falso.', 'Los pájaros vuelan: verdadero.', 'Las serpientes no corren: verdadero.']),
        rel('Une cada animal con su grupo.', [('cow', 'farm animal'), ('lion', 'wild animal'), ('octopus', 'sea animal')], ['farm = granja; wild = salvaje.'], ['cow: granja.', 'lion: salvaje.', 'octopus (pulpo): mar.']),
        opc('«Can you ride a bike?» — «Yes, …»', ['I can', 'I do', 'I am'], 0, ['Se responde con can.'], ['Yes, I can / No, I can\'t.']),
    ],
    9: [
        huecos('Completa: «She [[is]] wearing a coat. I [[am]] wearing shorts.»', ['am/is/are + -ing.'], ['she → is wearing.', 'I → am wearing.'], sel=True, extra=['are']),
        opc("«What's the weather like?» — Hace sol.", ["It's sunny.", "It's rainy.", "It's snowy."], 0, ['sun = sol.'], ["It's sunny."]),
        opc('It\'s cold. Put on your…', ['coat', 'shorts', 'sandals'], 0, ['cold = frío.'], ['Con frío, el abrigo: coat.']),
    ],
    10: [
        rel('Une cada deporte con su verbo.', [('football', 'play'), ('swimming', 'go'), ('karate', 'do')], ['Juegos de pelota: play; -ing: go; artes marciales: do.'], ['play football.', 'go swimming.', 'do karate.']),
        orden('Ordena de más a menos frecuente.', ['always', 'usually', 'often', 'sometimes', 'never'], ['always = siempre; never = nunca.'], ['always (100 %) → usually → often → sometimes → never (0 %).']),
        opc('«I like ___ tennis.»', ['playing', 'play', 'plays'], 0, ['Después de like va -ing.'], ['I like playing tennis.']),
    ],
    11: [
        rel('Une cada lugar.', [('bakery', 'panadería'), ('library', 'biblioteca'), ('hospital', 'hospital'), ('museum', 'museo')],
            ['¡Ojo! library no es librería.'], ['bakery: panadería.', 'library: biblioteca.', 'hospital: hospital.', 'museum: museo.']),
        opc('«Turn left» significa…', ['gira a la izquierda', 'gira a la derecha', 'sigue recto'], 0, ['left = izquierda.'], ['left: izquierda; right: derecha; go straight on: recto.']),
        opc('«The park is opposite the school» quiere decir que el parque está…', ['enfrente del colegio', 'al lado del colegio', 'detrás del colegio'], 0, ['opposite…'], ['opposite = enfrente de.']),
    ],
    12: [
        orden('Ordena los meses.', ['January', 'February', 'March', 'April', 'May'], ['El año empieza en January.'], ['January, February, March, April, May…']),
        rel('Une cada fiesta con su felicitación o mes.', [('Christmas', 'Merry Christmas!'), ('Halloween', '31st October'), ('your birthday', 'Happy birthday!')], ['Christmas es en diciembre.'], ['Christmas: Merry Christmas!', 'Halloween: 31 de octubre.', 'Cumpleaños: Happy birthday!']),
        opc('«My birthday is ___ May.»', ['in', 'on', 'at'], 0, ['Con los meses usamos in.'], ['in May, in June…']),
    ],
}
