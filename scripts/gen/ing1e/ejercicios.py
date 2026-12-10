from ej import *

E = {
    1: [
        huecos('Complete: «My sister [[is]] 12 and she [[has got]] long hair. We [[are]] from Murcia.»', ['Age goes with be.', 'he/she/it has got.'], ['is (age), has got (3rd person), are (we).'], sel=True, extra=['have got', 'am']),
        opc('Make a question: «You are Spanish.»', ['Are you Spanish?', 'Do you are Spanish?', 'You are Spanish?'], 0, ['Inversion with be.'], ['Are you Spanish?']),
        rel('Match the possessive.', [('I', 'my'), ('he', 'his'), ('she', 'her'), ('they', 'their')], ['his = de él; her = de ella.'], ['my, his, her, their.']),
    ],
    2: [
        rel('Third person -s: write the form.', [('play', 'plays'), ('watch', 'watches'), ('study', 'studies'), ('go', 'goes')], ['-ch, -o → -es; consonant + y → -ies.'], ['plays, watches, studies, goes.']),
        huecos('«She [[doesn\'t]] like fish. [[Does]] your brother play tennis?»', ['he/she/it → does.'], ['doesn\'t + base; Does + subject + base?'], sel=True, extra=['don\'t', 'Do']),
        orden('Order the sentence.', ['I', 'always', 'have', 'breakfast', 'at 8'], ['Frequency adverb before the main verb.'], ['I always have breakfast at 8.']),
    ],
    3: [
        txt('Write the -ing form of <b>swim</b>.', ['swimming'], ['Short verb CVC: double the consonant.'], ['swim → swimming.']),
        huecos('«Look! The baby [[is sleeping]]. I usually [[get up]] at 7.»', ['Look! → now. usually → routine.'], ['is sleeping (now), get up (routine).'], sel=True, extra=['sleeps', 'am getting up']),
        opc('Which is correct?', ['I want a pizza.', 'I am wanting a pizza.', 'I wanting a pizza.'], 0, ['Want does not usually take -ing.'], ['I want a pizza.']),
    ],
    4: [
        huecos('«There [[is]] some milk and there [[are]] two apples, but there aren\'t [[any]] bananas.»', ['is + singular/uncountable.', 'any in negatives.'], ['is, are, any.'], sel=True, extra=['some', 'a']),
        rel('Countable or uncountable?', [('water', 'uncountable'), ('apple', 'countable'), ('bread', 'uncountable'), ('chair', 'countable')], ['Can you count it: one, two…?'], ['water, bread: uncountable; apple, chair: countable.']),
        opc('How ___ money have you got?', ['much', 'many', 'any'], 0, ['Money is uncountable.'], ['How much.']),
    ],
    5: [
        huecos('«I [[was]] at home yesterday. My friends [[were]] at the park.»', ['I/he/she/it → was.'], ['was, were.'], sel=True),
        txt('Past of <b>study</b>.', ['studied'], ['consonant + y → -ied.'], ['studied.']),
        opc('Negative: «She played football.»', ["She didn't play football.", "She didn't played football.", 'She not played football.'], 0, ['didn\'t + base form.'], ["She didn't play football."]),
    ],
    6: [
        rel('Match the past form.', [('go', 'went'), ('see', 'saw'), ('have', 'had'), ('eat', 'ate')], ['Irregular verbs.'], ['went, saw, had, ate.']),
        opc('Question: «You went to the beach.» Where…?', ['Where did you go?', 'Where did you went?', 'Where you went?'], 0, ['did + base.'], ['Where did you go?']),
        orden('Order the story connectors.', ['First', 'Then', 'After that', 'Finally'], ['Finally goes at the end.'], ['First → then → after that → finally.']),
    ],
    7: [
        rel('Comparative.', [('big', 'bigger'), ('happy', 'happier'), ('good', 'better'), ('interesting', 'more interesting')], ['Long adjectives: more.'], ['bigger, happier, better, more interesting.']),
        huecos('«Madrid is [[bigger]] than Murcia. It\'s the [[biggest]] city in Spain.»', ['than → comparative; the … in → superlative.'], ['bigger than; the biggest.'], sel=True, extra=['more big', 'big']),
        opc('«Ana is ___ tall ___ Luis.» (equality)', ['as … as', 'more … than', 'the … in'], 0, ['Same height.'], ['as tall as.']),
    ],
    8: [
        rel('Match the modal with its use.', [('can', 'ability or permission'), ('must', 'obligation'), ("mustn't", 'prohibition'), ('should', 'advice')], ['mustn\'t = no está permitido.'], ['can, must, mustn\'t, should.']),
        opc('«You ___ wear a uniform. It\'s optional.»', ["don't have to", "mustn't", 'must'], 0, ['Not necessary.'], ["don't have to."]),
        opc('Which is correct?', ['She can swim.', 'She cans swim.', 'She can to swim.'], 0, ['Modal + base, no -s, no to.'], ['She can swim.']),
    ],
    9: [
        huecos('«Look at those clouds! It [[is going to]] rain.» — «The phone is ringing.» «I[[\'ll]] answer it.»', ['Prediction with evidence → going to. Spontaneous decision → will.'], ['is going to; \'ll.'], sel=True, extra=['will', '\'m going to']),
        opc('Negative of «I will help you.»', ["I won't help you.", "I willn't help you.", "I don't will help you."], 0, ['will not = won\'t.'], ["I won't help you."]),
        opc('A fixed appointment: «I ___ the dentist tomorrow at 5.»', ["'m seeing", 'see', 'saw'], 0, ['Present continuous for arrangements.'], ["I'm seeing the dentist."]),
    ],
    10: [
        huecos('«This is [[my]] bike. It\'s [[mine]]. Give it to [[me]].»', ['my + noun; mine alone; me = object.'], ['my, mine, me.'], sel=True, extra=['I', 'your']),
        rel('Time prepositions.', [('7 o\'clock', 'at'), ('Monday', 'on'), ('July', 'in'), ('2026', 'in')], ['at hour, on day, in month/year.'], ['at 7, on Monday, in July, in 2026.']),
        opc('The house of my parents =', ["my parents' house", "my parent's house", "my parents house's"], 0, ['Plural ending in -s: apostrophe after.'], ["my parents' house."]),
    ],
    11: [
        rel('Match the ordinal.', [('1st', 'first'), ('2nd', 'second'), ('3rd', 'third'), ('21st', 'twenty-first')], ['first, second, third are irregular.'], ['first, second, third, twenty-first.']),
        opc('8:45 is…', ['quarter to nine', 'quarter past eight', 'half past eight'], 0, ['15 minutes to 9.'], ['quarter to nine.']),
        opc('«Library» means…', ['biblioteca', 'librería', 'libro'], 0, ['False friend.'], ['library = biblioteca; bookshop = librería.']),
    ],
    12: [
        orden('Order an informal email.', ['Greeting (Hi Tom,)', 'Opening (How are you?)', 'Body', 'Closing (Write soon!)', 'Sign-off (Love, Ana)'], ['Greeting first, name last.'], ['Greeting → opening → body → closing → sign-off.']),
        huecos('«I like football [[but]] I don\'t like tennis. I\'m tired [[because]] I went to bed late, [[so]] I\'m going to sleep.»', ['but contrast; because reason; so result.'], ['but, because, so.'], sel=True),
        opc('When you read a text, first you…', ['get the general idea', 'look up every word', 'read only the title'], 0, ['Then the details.'], ['General idea first, then details.']),
    ],
}
