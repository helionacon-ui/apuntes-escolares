"""Examen tipo PAU de Lengua Extranjera II: Inglés (Región de Murcia). Textos, preguntas y soluciones de
elaboración propia, con la estructura de la PAU de 2025 y 2026; NO es un examen oficial."""

TITULO = 'Examen tipo PAU de Murcia resuelto'
INTRO = 'La PAU de Inglés de Murcia dura 90 minutos y tiene tres bloques: <b>Reading comprehension</b> (preguntas 1 a 3, 3 puntos), <b>Use of English</b> (preguntas 4 y 5, 3 puntos) y <b>Writing</b> (pregunta 6, 4 puntos), donde se elige entre dos temas y se escriben 150–175 palabras.'
AVISO = 'El texto, las preguntas y las soluciones son <b>de elaboración propia</b>: siguen la estructura de la PAU de Murcia de 2025 y 2026, pero no son un examen oficial.'
VERIFICADO = ' y la extensión de los textos se ha contado palabra a palabra'

FUENTES = [
    ('Examen oficial PAU 2026, junio', 'https://www.examenesdepau.com/examen/murcia-ingles-ebau-2026-ordinaria/0EzQHx/'),
    ('Examen oficial PAU 2026, julio', 'https://www.examenesdepau.com/examen/murcia-ingles-ebau-2026-extraordinaria/uJ8WBk/'),
    ('PAU de Inglés de Murcia (selectividad.academy)', 'https://www.selectividad.academy/examenes/murcia/ingles'),
    ('PAU 2025 ordinaria (selectividad.academy)', 'https://www.selectividad.academy/examenes/murcia/ingles/2025-ordinaria'),
    ('Strategy sheets PAU Murcia 2025 (Macmillan Education)', 'https://www.macmillaneducation.es/wp-content/uploads/2025/03/regin_de_murcia_pau_2025_strategy_sheets-1.pdf'),
]

TEXTO = r'''<blockquote class="texto"><p><b>Switching off on holiday</b></p>
<p>[1] For many people, a holiday used to mean a break from work, school and daily routines. Today, however, most of us take our routines with us in our pockets. We check emails at the pool, answer messages on the beach and post photos before we have even tasted our food. According to several surveys, a large number of young adults admit that they feel anxious if they cannot use their phones for more than a few hours.</p>
<p>[2] This is why a new kind of tourism has become popular: the "digital detox" holiday. Hotels and rural houses offer guests the chance to leave their devices at reception when they arrive. Instead of scrolling, visitors go hiking, cook with local products or simply read in the shade. Some places in the mountains of Spain even advertise the fact that they have no Wi-Fi as their main attraction.</p>
<p>[3] Supporters say the benefits are obvious. People who disconnect sleep better, talk more to their companions and notice details they would normally miss. Psychologists point out that constant notifications prevent our brains from resting, so even a weekend without screens can reduce stress.</p>
<p>[4] Not everyone is convinced, though. Critics argue that paying extra to stay away from technology is a luxury that only some people can afford. Others feel it is unrealistic: they need their phones for maps, tickets and emergencies, and switching off completely makes them more nervous, not less. For them, the answer is not to abandon technology but to use it with more self-control, for example by turning off notifications or choosing specific times to check messages.</p>
<p>[5] Whatever their opinion, most experts agree on one thing: a holiday should help us recover energy. If our phones stop us from doing that, perhaps it is time to leave them in a drawer, at least for a few days.</p></blockquote>'''

M1 = dict(id='modelo1', nombre='Modelo: «Switching off on holiday»', nota='Texto de elaboración propia (unas 310 palabras).', q=[
    dict(id='1', pre='Question', t='Reading comprehension', temas='1', enun=TEXTO + r'''<p>Choose the correct answer (1.1, 1.2) and decide whether the statements are TRUE or FALSE, quoting the evidence from the text (1.3, 1.4).</p>
<p>1.1 According to paragraph 1, many young adults… a) never use their phones on holiday. b) feel nervous without their phones for a few hours. c) prefer posting photos to eating.</p>
<p>1.2 Some places in Spain advertise… a) their fast Internet. b) the absence of Internet. c) cooking courses for tourists.</p>
<p>1.3 Psychologists think that a short time without screens can be helpful.</p>
<p>1.4 All critics believe that disconnecting completely is the best solution.</p>''',
         sol=r'''<p><b>1.1 b)</b>: «they feel anxious if they cannot use their phones for more than a few hours» (<i>anxious</i> = <i>nervous</i>). a) dice lo contrario; c) exagera algo que el texto solo menciona.</p>
<p><b>1.2 b)</b>: «advertise the fact that they have no Wi-Fi as their main attraction». Cocinar es una actividad, no lo que anuncian.</p>
<p><b>1.3 TRUE</b>: «even a weekend without screens can reduce stress».</p>
<p><b>1.4 FALSE</b>: «the answer is not to abandon technology but to use it with more self-control». Los críticos proponen moderación, no desconectar del todo.</p>'''),
    dict(id='2', pre='Question', t='In your own words', temas='2', enun=r'''<p>Complete the sentences using your own words (about 10–15 words each). Do not copy from the text.</p>
<p>2.1 Digital detox hotels ask their guests…</p><p>2.2 Some people find it unrealistic to switch off because…</p>''',
         sol=r'''<p><b>2.1</b> …<i>to hand in their phones and other gadgets when they check in.</i> (<i>leave their devices at reception</i> → <i>hand in… when they check in</i>)</p>
<p><b>2.2</b> …<i>they depend on their mobiles to find their way, travel and stay safe.</i> (<i>maps, tickets and emergencies</i> se explican con otras palabras)</p>'''),
    dict(id='3', pre='Question', t='Vocabulary', temas='3', enun=r'''<p>Find words in the text that mean:</p>
<p>3.1 confess that something is true (v., paragraph 1) · 3.2 people who go somewhere with you (n., paragraph 3) · 3.3 stop something from happening (v., paragraph 3) · 3.4 not sensible or possible in real life (adj., paragraph 4)</p>''',
         sol=r'''<p><b>3.1</b> admit · <b>3.2</b> companions · <b>3.3</b> prevent · <b>3.4</b> unrealistic</p>
<p>Las cuatro palabras tienen la categoría que indica la definición y aparecen en esa forma en el párrafo.</p>'''),
    dict(id='4', pre='Question', t='Use of English: gap-fill', temas='4, 6, 8, 10', enun=r'''<p>Choose the correct option (A, B or C) for each gap.</p>
<blockquote class="texto"><p>Electric scooters (1) ___ a common sight in Murcia and Cartagena in recent years. (2) ___ they are cheap and practical, they have also caused problems. Pedestrians complain about riders (3) ___ go too fast on the pavement, and many scooters are left in places (4) ___ they block the way. (5) ___ a result, several cities have introduced new rules. Riders now (6) ___ wear a helmet in some areas, and scooters cannot (7) ___ on pavements. Some people think these rules are too strict, (8) ___ others believe they should be even stricter. Companies (9) ___ rent scooters say they are interested (10) ___ working with councils. If riders (11) ___ the rules, the number of accidents will fall. Experts recommend (12) ___ a short course before using a scooter for the first time. (13) ___ the debate, scooters are probably here to stay. Most users ride them (14) ___ get to work or university. In the future, cities will need (15) ___ space more carefully.</p></blockquote>
<p>(1) A have become B became C become · (2) A Despite B Although C However · (3) A which B who C whose · (4) A where B which C when · (5) A For B As C In · (6) A must to B have to C should to · (7) A be ridden B ride C be riding · (8) A whereas B so C because · (9) A what B that C whose · (10) A on B in C at · (11) A will respect B respected C respect · (12) A to take B take C taking · (13) A Although B Despite C Because · (14) A for B to C so · (15) A planning B to plan C plan</p>''',
         sol=r'''<p>1 <b>A</b> (in recent years → present perfect) · 2 <b>B</b> (+ oración) · 3 <b>B</b> (personas) · 4 <b>A</b> (lugar) · 5 <b>B</b> (<i>as a result</i>) · 6 <b>B</b> (<i>must</i> y <i>should</i> no llevan <i>to</i>) · 7 <b>A</b> (pasiva: los patinetes no conducen) · 8 <b>A</b> (contraste entre dos grupos) · 9 <b>B</b> (relativo especificativo, sujeto de <i>rent</i>) · 10 <b>B</b> (<i>interested in</i>) · 11 <b>C</b> (primer condicional: presente tras if) · 12 <b>C</b> (<i>recommend</i> + -ing) · 13 <b>B</b> (+ sustantivo) · 14 <b>B</b> (finalidad: <i>to</i> + infinitivo) · 15 <b>B</b> (<i>need</i> + to)</p>'''),
    dict(id='5', pre='Question', t='Rephrasing (answer 3 of 5)', temas='5, 6, 7, 8, 9', enun=r'''<p>Complete the second sentence so that it means the same as the first.</p>
<p>5.1 «I'll book the hotel tomorrow,» said Elena. → Elena said…</p>
<p>5.2 They built the Arsenal of Cartagena in the 18th century. → The Arsenal…</p>
<p>5.3 I didn't charge my phone, so I couldn't call you. → If…</p>
<p>5.4 I'm sure Pablo left early: his car isn't here. → Pablo must…</p>
<p>5.5 The hotel was very quiet. We stayed there last summer. → The hotel where…</p>''',
         sol=r'''<p><b>5.1</b> Elena said (that) she <b>would book</b> the hotel <b>the next day</b>.</p>
<p><b>5.2</b> The Arsenal of Cartagena <b>was built</b> in the 18th century.</p>
<p><b>5.3</b> If I <b>had charged</b> my phone, I <b>could have called</b> you.</p>
<p><b>5.4</b> Pablo must <b>have left</b> early.</p>
<p><b>5.5</b> The hotel where <b>we stayed last summer was very quiet</b>.</p>'''),
    dict(id='6', pre='Question', t='Writing (150–175 words)', temas='11, 12', enun=r'''<p>Choose ONE:</p>
<p>a) <b>For-and-against essay</b>: «Should mobile phones be banned during school trips?»</p>
<p>b) <b>Formal email</b>: You have seen an advertisement for a summer job as a guide at a museum in Cartagena. Write to the museum: explain why you are interested, describe your experience and personal qualities, and ask about working hours and accommodation.</p>''',
         sol=r'''<p><b>Modelo (b)</b>, 160 palabras:</p>
<blockquote class="texto"><p>Dear Sir or Madam,</p>
<p>I am writing to apply for the position of summer guide at your museum, which I saw advertised on your website.</p>
<p>I am eighteen years old and I am about to start a degree in History. I have always been fascinated by the Roman past of Cartagena, and I would love to share this interest with visitors. Last summer I worked as a volunteer at a local festival, where I gave information to tourists in Spanish and English. I consider myself friendly, organised and responsible, and I enjoy speaking in public.</p>
<p>I would be grateful if you could give me some further information about the job. Could you tell me how many hours a week guides are expected to work? I would also like to know whether accommodation is provided for staff who do not live in the city.</p>
<p>Thank you for considering my application. I look forward to hearing from you.</p>
<p>Yours faithfully,<br>Javier López</p></blockquote>
<p>Para la opción a), usa la estructura y el modelo del tema 11.</p>'''),
])

EXAMENES = [M1]
