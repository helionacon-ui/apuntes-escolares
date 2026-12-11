from ej import *

E = {
    1: [
        huecos('«I [[have known]] her for ten years. She usually [[works]] from home, but this week she [[is working]] at the office.»', ['for → present perfect.', 'usually → present simple; this week → continuous.'], ['have known, works, is working.'], sel=True, extra=['know', 'work', 'has worked']),
        opc('"Have you ___ been to London?"', ['ever', 'yet', 'since'], 0, ['Experience.'], ['ever.']),
        opc('Which is correct?', ['I know the answer.', 'I am knowing the answer.', 'I knowing the answer.'], 0, ['State verb.'], ['I know the answer.']),
    ],
    2: [
        huecos('«I [[was reading]] when the phone [[rang]]. I [[used to]] live in Lorca, but now I live in Murcia.»', ['Background: past continuous. Interruption: past simple.', 'Past habit: used to.'], ['was reading, rang, used to.'], sel=True, extra=['read', 'was ringing', 'use to']),
        opc('"When we arrived, the train ___."', ['had left', 'has left', 'leaves'], 0, ['Before another past action.'], ['had left.']),
        rel('Past form.', [('take', 'took'), ('buy', 'bought'), ('think', 'thought'), ('write', 'wrote')], ['Irregular verbs.'], ['took, bought, thought, wrote.']),
    ],
    3: [
        rel('Which future?', [('a timetable: "The train ___ at 9."', 'leaves'), ('a decided plan: "I ___ study medicine."', "'m going to"), ('a spontaneous offer: "I ___ help you."', "'ll"), ('an arrangement: "I ___ Ana tonight."', "'m meeting")], ['Timetable → present simple.'], ['leaves, \'m going to, \'ll, \'m meeting.']),
        opc('"I\'ll call you when I ___ home."', ['get', 'will get', 'am going to get'], 0, ['After when → present.'], ['when I get home.']),
        opc('"By 2030, I ___ my degree."', ['will have finished', 'will finish', 'finish'], 0, ['Future perfect: by + time.'], ['will have finished.']),
    ],
    4: [
        rel('Opposite with prefix.', [('possible', 'impossible'), ('legal', 'illegal'), ('regular', 'irregular'), ('honest', 'dishonest')], ['im- before p; il- before l; ir- before r.'], ['impossible, illegal, irregular, dishonest.']),
        huecos('Collocations: «[[make]] a mistake, [[do]] your homework, [[make]] a decision.»', ['make: create/produce; do: tasks.'], ['make, do, make.'], sel=True),
        opc('"embarrassed" means…', ['avergonzado', 'embarazada', 'enfadado'], 0, ['False friend.'], ['avergonzado; pregnant = embarazada.']),
    ],
    5: [
        rel('Comparative.', [('cheap', 'cheaper'), ('expensive', 'more expensive'), ('bad', 'worse'), ('far', 'further')], ['Irregular: bad, far.'], ['cheaper, more expensive, worse, further.']),
        huecos('«There are [[few]] people and there is [[little]] water.»', ['few + countable; little + uncountable.'], ['few people, little water.'], sel=True, extra=['much', 'many']),
        opc('Which is correct (general meaning)?', ['Life is short.', 'The life is short.', 'A life is short.'], 0, ['No article for general ideas.'], ['Life is short.']),
    ],
    6: [
        rel('Match the modal.', [('must / have to', 'obligation'), ("mustn't", 'prohibition'), ("don't have to", 'not necessary'), ('should', 'advice')], ['mustn\'t ≠ don\'t have to.'], ['Obligation, prohibition, not necessary, advice.']),
        opc('"She ___ be at home: the lights are on."', ['must', "can't", 'mustn\'t'], 0, ['Logical certainty.'], ['must.']),
        opc('"You ___ studied more." (regret)', ['should have', 'should', 'must'], 0, ['Past criticism.'], ['should have studied.']),
    ],
    7: [
        huecos('«If you heat ice, it [[melts]]. If it rains, we [[will]] stay in. If I [[had]] known, I would have come.»', ['Zero, first and third conditionals.'], ['melts, will, had.'], sel=True, extra=['would', 'melted']),
        opc('"Take an umbrella ___ it rains."', ['in case', 'unless', 'if not'], 0, ['por si.'], ['in case.']),
        opc('"I wish I ___ taller." (present)', ['were', 'am', 'will be'], 0, ['wish + past.'], ['were.']),
    ],
    8: [
        txt('Passive: «People speak English here.» → English…', ['is spoken here', 'english is spoken here', 'English is spoken here.'], ['be + participle.'], ['English is spoken here.']),
        opc('«The mechanic repaired my car.» → causative', ['I had my car repaired.', 'I repaired my car.', 'I had repaired my car.'], 0, ['have + object + participle.'], ['I had my car repaired.']),
        opc('«People believe that he is rich.» →', ['He is believed to be rich.', 'He believes to be rich.', 'He is believed being rich.'], 0, ['Personal passive.'], ['He is believed to be rich.']),
    ],
    9: [
        huecos('«That\'s the boy [[who]] lives next door. This is the phone [[which]] I bought. That\'s the woman [[whose]] dog bit me.»', ['who people; which things; whose possession.'], ['who, which, whose.'], sel=True, extra=['where', 'when']),
        opc('Which is NOT correct?', ['Paris, that is in France, is beautiful.', 'Paris, which is in France, is beautiful.', 'The city that I visited was Paris.'], 0, ['No "that" in non-defining.'], ['"that" can\'t follow a comma.']),
        opc('"This is the person I spoke ___."', ['to', 'who', 'whom to'], 0, ['Preposition at the end.'], ['the person I spoke to.']),
    ],
    10: [
        txt('«I will help you», he said. → He said he… (write two words)', ['would help me', 'would help'], ['will → would.'], ['He said he would help me.']),
        opc('«Are you coming?» she asked. →', ['She asked if I was coming.', 'She asked was I coming.', 'She asked if am I coming.'], 0, ['if + affirmative order.'], ['She asked if I was coming.']),
        opc('In reported speech, "tomorrow" usually becomes…', ['the next day', 'yesterday', 'today'], 0, ['Change of time references.'], ['the next day.']),
    ],
    11: [
        rel('Gerund or infinitive?', [('enjoy', '+ -ing'), ('hope', '+ to'), ('finish', '+ -ing'), ('want', '+ to')], ['enjoy doing; hope to do.'], ['enjoy/finish + -ing; hope/want + to.']),
        rel('Match the phrasal verb.', [('give up', 'dejar (un hábito)'), ('look forward to', 'tener ganas de'), ('find out', 'descubrir, averiguar')], ['look forward to + -ing.'], ['give up, look forward to, find out.']),
        opc('"He stopped ___ ." (dejó de fumar)', ['smoking', 'to smoke', 'smoke'], 0, ['stop doing = dejar de.'], ['stopped smoking.']),
    ],
    12: [
        rel('Formal or informal?', [('Hi Tom,', 'informal'), ('Dear Sir or Madam,', 'formal'), ('Best wishes,', 'informal'), ('Yours faithfully,', 'formal')], ['Faithfully: formal.'], ['Hi and Best wishes informal; Dear Sir/Madam and Yours faithfully formal.']),
        orden('Order an opinion essay.', ['Introduction with thesis', 'First argument', 'Second argument', 'Conclusion'], ['Thesis first.'], ['Introduction → arguments → conclusion.']),
        vf('Before handing in, check…', [('verb tenses', True), ('agreement', True), ('linkers', True), ('the colour of the pen only', False)], ['Revision.'], ['Tenses, agreement, linkers and spelling.']),
    ],
}
