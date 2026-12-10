from ej import *

E = {
    1: [
        huecos('Complete: «Look! It [[is raining|\'s raining]]. It [[rains]] a lot in autumn here.» (rain)', ['Now → present continuous; habit → present simple.'], ['Look! = ahora: is raining.', 'Hábito: rains.']),
        opc('Choose the correct sentence.', ['I know the answer.', "I'm knowing the answer.", 'I knowing the answer.'], 0, ['know es un stative verb.'], ['Los stative verbs (know, like, want) no suelen ir en continuo.']),
        opc('Where does the adverb go? «She ___ late.»', ['is never', 'never is', 'is late never'], 0, ['Con be, el adverbio va detrás.'], ['Detrás de be: She is never late.']),
    ],
    2: [
        huecos('Complete: «I [[was having|was eating]] dinner when the phone [[rang]].» (have, ring)', ['Acción larga: past continuous. Acción corta: past simple.'], ['was having: acción en curso.', 'rang: la interrumpe.']),
        opc('«When I was a child, I ___ live in Lorca.» (ya no)', ['used to', 'use to', 'am used to'], 0, ['Hábito o estado pasado que ya no ocurre.'], ['used to + infinitivo.']),
        rel('Match the verb and its past.', [('write', 'wrote'), ('take', 'took'), ('make', 'made'), ('go', 'went')], ['Irregulares.'], ['write-wrote, take-took, make-made, go-went.']),
    ],
    3: [
        huecos('Complete with for or since: «I have lived here [[since]] 2015» and «[[for]] ten years».', ['for + duración; since + punto de inicio.'], ['2015: punto de inicio → since.', 'ten years: duración → for.'], sel=True),
        opc('Choose the correct tense: «I ___ that film yesterday.»', ['saw', 'have seen', 'have saw'], 0, ['yesterday = momento terminado.'], ['Con yesterday: past simple.']),
        opc('«Tom isn\'t here. He has ___ to London.» (está allí todavía)', ['gone', 'been', 'went'], 0, ['been = ida y vuelta.'], ['gone: se fue y sigue allí.']),
    ],
    4: [
        rel('Match each future form with its use.', [("I'll help you with that bag!", 'decisión espontánea'), ("Look at the clouds! It's going to rain.", 'predicción con evidencia'), ("I'm meeting Ana at 6 tomorrow.", 'plan organizado'), ('The train leaves at 8:15.', 'horario')],
            ['will: espontáneo; going to: evidencia.'], ["will: decisión espontánea.", 'going to: evidencia.', 'present continuous: plan organizado.', 'present simple: horario.']),
        opc('«I\'ll call you when I ___ home.»', ['get', 'will get', 'am going to get'], 0, ['Después de when, presente.'], ['when + present: when I get home.']),
        opc('Una promesa:', ["I won't tell anyone.", "I'm not telling anyone at 5.", "I don't tell anyone."], 0, ['Promesas con will.'], ["won't = will not."]),
    ],
    5: [
        txt('Write the comparative of <b>bad</b>.', ['worse'], ['Es irregular.'], ['bad → worse → the worst.']),
        opc('«This exercise is ___ difficult ___ the last one.» (igual)', ['as … as', 'more … than', 'the most … of'], 0, ['Igualdad: as … as.'], ['as difficult as.']),
        rel('Choose the quantifier.', [('How ___ water?', 'much'), ('How ___ apples?', 'many'), ('The tea is ___ hot to drink.', 'too')], ['much: incontable; many: contable.'], ['much water.', 'many apples.', 'too hot.']),
    ],
    6: [
        rel('Match each modal with its meaning.', [("You mustn't smoke here.", 'prohibición'), ("You don't have to come.", 'no es necesario'), ('You should rest.', 'consejo'), ('It might rain.', 'posibilidad')], ['mustn\'t ≠ don\'t have to.'], ["mustn't: prohibido.", "don't have to: no hace falta.", 'should: consejo.', 'might: quizá.']),
        opc('«Her lights are on. She ___ be at home.» (deducción segura)', ['must', "can't", 'should'], 0, ['Estás seguro.'], ['must: deducción segura.']),
        opc('Choose the correct sentence.', ['She can swim.', 'She cans swim.', 'She can to swim.'], 0, ['Modal + infinitivo sin to; sin -s.'], ['She can swim.']),
    ],
    7: [
        huecos('Second conditional: «If I [[had]] more time, I [[would]] learn Chinese.»', ['If + past, would + infinitivo.'], ['If I had…, I would learn.'], sel=True, extra=['will', 'have']),
        opc('Third conditional: «If I ___ earlier, I wouldn\'t have missed the bus.»', ['had left', 'left', 'would leave'], 0, ['If + past perfect.'], ['If I had left earlier…']),
        opc('«I wish I ___ taller.» (pero no lo soy)', ['were', 'am', 'will be'], 0, ['I wish + past.'], ['I wish I were (was) taller.']),
    ],
    8: [
        txt('Make it passive: «They built this bridge in 1890.» → «This bridge ___ in 1890.»', ['was built'], ['be en pasado + participio.'], ['This bridge was built in 1890.']),
        opc('Passive of «People speak English here»:', ['English is spoken here.', 'English is speaking here.', 'English spoke here.'], 0, ['is + participio.'], ['English is spoken here.']),
        opc('«I ___ my hair cut yesterday.» (me lo cortaron)', ['had', 'have', 'did'], 0, ['have something done en pasado.'], ['I had my hair cut.']),
    ],
    9: [
        rel('Choose the relative pronoun.', [('The girl ___ won is my cousin.', 'who'), ('The book ___ I read was great.', 'which'), ('The town ___ I was born is small.', 'where'), ('The man ___ car was stolen called the police.', 'whose')], ['whose = cuyo.'], ['who: personas.', 'which: cosas.', 'where: lugar.', 'whose: posesión.']),
        opc('Non-defining clause: «My brother, ___ lives in Madrid, is a doctor.»', ['who', 'that', '—'], 0, ['Entre comas nunca that.'], ['who (no that) en non-defining.']),
        vf('Can you omit the relative pronoun?', [('The film (that) we saw was good.', True), ('The girl (who) won is my cousin.', False)], ['Solo si es objeto en defining.'], ['we saw: objeto → se puede omitir.', 'who won: sujeto → no.']),
    ],
    10: [
        txt('Reported: «I am tired», she said. → She said that she ___ tired.', ['was'], ['am → was.'], ['El tiempo retrocede: am → was.']),
        opc('«Don\'t touch it», he told me. →', ['He told me not to touch it.', "He told me don't touch it.", 'He said me not touch it.'], 0, ['tell + not to + infinitivo.'], ['He told me not to touch it.']),
        opc('«Are you coming?» →', ['She asked if I was coming.', 'She asked was I coming.', 'She said if I am coming.'], 0, ['ask + if + orden afirmativo.'], ['She asked if I was coming.']),
    ],
    11: [
        rel('Gerund or infinitive?', [('I enjoy ___ (read).', 'reading'), ('We decided ___ (stay).', 'to stay'), ('Avoid ___ (eat) late.', 'eating'), ('I hope ___ (see) you.', 'to see')], ['enjoy, avoid + -ing; decide, hope + to.'], ['enjoy reading.', 'decided to stay.', 'avoid eating.', 'hope to see.']),
        txt('Make the opposite with a prefix: <b>possible</b>.', ['impossible'], ['Antes de p, im-.'], ['im + possible.']),
        opc('«Actually» means…', ['en realidad', 'actualmente', 'activamente'], 0, ['Falso amigo.'], ['actually = en realidad; actualmente = currently.']),
    ],
    12: [
        rel('Formal or informal email?', [('Dear Sir or Madam,', 'formal'), ('Hi Tom!', 'informal'), ('I am writing to complain about…', 'formal'), ('See you soon!', 'informal')], ['Formal: sin contracciones.'], ['Dear Sir/Madam e «I am writing to»: formal.', 'Hi y See you: informal.']),
        orden('Order an opinion essay.', ['Introduction with your opinion', 'First reason with an example', 'Second reason with an example', 'Conclusion'], ['4 párrafos.'], ['Introducción, razón 1, razón 2, conclusión.']),
        opc('Reading for the general idea quickly is called…', ['skimming', 'scanning', 'spelling'], 0, ['scanning = buscar un dato.'], ['skimming: idea general.']),
    ],
}
