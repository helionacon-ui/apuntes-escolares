from ej import *

E = {
    1: [
        rel('Match the reading technique.', [('reading quickly to get the main idea', 'skimming'), ('looking for a specific piece of information', 'scanning')], ['Scan = buscar con la vista.'], ['Skimming: general idea; scanning: specific data.']),
        opc('In a True/False question, the justification should be…', ['a short literal quotation that proves the whole statement', 'your own opinion', 'the whole paragraph'], 0, ['One or two lines.'], ['A short exact quotation.']),
        opc('An option with "always" or "never" that the text does not state is…', ['probably wrong', 'always correct', 'irrelevant'], 0, ['Absolute words.'], ['Usually a distractor.']),
    ],
    2: [
        opc('Text: "Many young people find it difficult to get a job." Complete in your own words: "Finding employment…"', ['is hard for a lot of young people.', 'many young people find it difficult.', 'to get a job is difficult.'], 0, ['Do not copy three words in a row.', 'Agreement with the beginning.'], ['"Finding employment is hard for a lot of young people."']),
        rel('Paraphrasing technique.', [('decide → decision', 'change of word class'), ('They built the bridge → The bridge was built', 'active to passive'), ('but → however', 'different linker'), ('rich → not poor', 'negation of the opposite')], ['Several tools.'], ['Word class, passive, linker and negation.']),
        opc('Copying three or more consecutive words from the text…', ['usually counts as copying and loses marks', 'is recommended', 'gives extra points'], 0, ['PAU criteria.'], ['It loses marks.']),
    ],
    3: [
        rel('Word class from the definition.', [('"to make something bigger"', 'verb'), ('"a person who teaches"', 'noun'), ('"full of joy"', 'adjective'), ('"in a careful way"', 'adverb')], ['"to…" = verb.'], ['Verb, noun, adjective, adverb.']),
        rel('Suffix → word class.', [('-ness', 'noun'), ('-ful', 'adjective'), ('-ly', 'adverb'), ('-ise', 'verb')], ['happiness, careful, quickly, realise.'], ['-ness noun, -ful adjective, -ly adverb, -ise verb.']),
        rel('False friends.', [('actually', 'en realidad'), ('sensible', 'sensato'), ('career', 'carrera profesional'), ('assist', 'ayudar')], ['Not "actualmente".'], ['actually, sensible, career, assist.']),
    ],
    4: [
        huecos('«I [[have lived]] here since 2019. Yesterday I [[saw]] Tom. When I arrived, the film [[had started]].»', ['since → present perfect.', 'yesterday → past simple.', 'before another past action → past perfect.'], ['have lived, saw, had started.'], sel=True, extra=['lived', 'have seen', 'started']),
        opc('"Look at those clouds! It ___ rain."', ["'s going to", "'ll", 'rains'], 0, ['Evidence.'], ["It's going to rain."]),
        opc('"I ___ my homework yet."', ["haven't finished", "didn't finish", "don't finish"], 0, ['yet → present perfect.'], ["I haven't finished it yet."]),
    ],
    5: [
        huecos('«If I [[were]] you, I [[would]] study more. If she had come, she [[would have]] enjoyed it.»', ['Second: if + past, would.', 'Third: if + past perfect, would have.'], ['were, would, would have.'], sel=True, extra=['was', 'will', 'had']),
        opc('"Unless you hurry, you will miss the bus" means…', ['If you don\'t hurry, you will miss the bus.', 'If you hurry, you will miss the bus.', 'You will hurry.'], 0, ['unless = if not.'], ['If you don\'t hurry…']),
        opc('Regret about the past: "I wish I ___ harder."', ['had studied', 'studied', 'would study'], 0, ['wish + past perfect.'], ['I wish I had studied harder.']),
    ],
    6: [
        txt('Passive: «They built this bridge in 1900.» → This bridge…', ['was built in 1900', 'this bridge was built in 1900', 'This bridge was built in 1900.'], ['be in past + participle.'], ['This bridge was built in 1900.']),
        opc('«Someone gave me a prize.» → passive with "I"', ['I was given a prize.', 'I was gave a prize.', 'A prize gave me.'], 0, ['Personal subject.'], ['I was given a prize.']),
        opc('«A hairdresser cut my hair.» → causative', ['I had my hair cut.', 'I cut my hair.', 'I had cut my hair.'], 0, ['have + object + participle.'], ['I had my hair cut.']),
    ],
    7: [
        txt('Reported: «I am tired», she said. → She said that she…', ['was tired'], ['Backshift: am → was.'], ['She said that she was tired.']),
        opc('«Where do you live?» he asked me. →', ['He asked me where I lived.', 'He asked me where did I live.', 'He asked me where do I live?'], 0, ['Affirmative word order.'], ['He asked me where I lived.']),
        opc('«Don\'t touch it», she told us. →', ['She told us not to touch it.', 'She told us don\'t touch it.', 'She said us not touch it.'], 0, ['tell + person + not to.'], ['She told us not to touch it.']),
    ],
    8: [
        huecos('«The girl [[who]] won is my cousin. The town [[where]] I was born is small. The man [[whose]] car was stolen called the police.»', ['who: people; where: place; whose: possession.'], ['who, where, whose.'], sel=True, extra=['which', 'that']),
        opc('Which sentence is correct?', ['My brother, who lives in Paris, is a chef.', 'My brother, that lives in Paris, is a chef.', 'My brother who lives in Paris, is a chef.'], 0, ['Non-defining: commas and never "that".'], ['…, who lives in Paris, …']),
        opc('In which sentence can you omit the relative?', ['The book that I read was great.', 'The man who called is here.', 'Madrid, which is big, …'], 0, ['Object in a defining clause.'], ['The book (that) I read…']),
    ],
    9: [
        rel('Deduction.', [('He must be at home.', 'I am sure it is true'), ('He might be at home.', 'it is possible'), ("He can't be at home.", 'I am sure it is not true')], ['must = seguro sí.'], ['must, might, can\'t.']),
        opc('"You ___ wear a uniform. It\'s optional."', ["don't have to", "mustn't", 'must'], 0, ['No obligation.'], ["don't have to."]),
        opc('Criticism about the past: "You ___ me!"', ['should have told', 'should told', 'must tell'], 0, ['modal + have + participle.'], ['You should have told me!']),
    ],
    10: [
        huecos('«[[Despite]] the rain, we went out. [[Although]] it was cold, we swam.»', ['despite + noun; although + clause.'], ['Despite the rain; Although it was cold.'], sel=True, extra=['Even', 'In spite']),
        opc('"She is interested in ___ languages."', ['learning', 'learn', 'to learn'], 0, ['After a preposition, -ing.'], ['interested in learning.']),
        rel('Gerund or infinitive?', [('enjoy', '+ -ing'), ('decide', '+ to'), ('avoid', '+ -ing'), ('manage', '+ to')], ['enjoy doing; decide to do.'], ['enjoy/avoid + -ing; decide/manage + to.']),
    ],
    11: [
        num('Word range for the PAU essay (minimum).', 150, ['150–175.'], ['150 to 175 words.'], u='words'),
        orden('Order the essay paragraphs.', ['Introduction', 'First body paragraph', 'Second body paragraph', 'Conclusion'], ['Four paragraphs.'], ['Introduction → body 1 → body 2 → conclusion.']),
        vf('Formal register:', [('no contractions', True), ('no exclamations', True), ('varied linkers', True), ('abbreviations like "u" or "gonna"', False)], ['Academic style.'], ['No contractions, exclamations or abbreviations.']),
    ],
    12: [
        rel('Match the greeting with the closing.', [('Dear Sir or Madam,', 'Yours faithfully,'), ('Dear Ms Smith,', 'Yours sincerely,')], ['Name known → sincerely.'], ['Sir/Madam → faithfully; name → sincerely.']),
        opc('A formal indirect question:', ['Could you tell me whether the course is free?', 'Is the course free?!', 'Tell me if it\'s free.'], 0, ['Polite and indirect.'], ['Could you tell me whether…?']),
        opc('First paragraph of a complaint letter:', ['I am writing to complain about…', 'Hi! What\'s up?', 'Love, Ana'], 0, ['State the purpose.'], ['I am writing to complain about…']),
    ],
}
