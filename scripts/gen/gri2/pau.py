"""Examen tipo PAU de Griego II (Región de Murcia). Preguntas y soluciones de elaboración propia con la estructura
del modelo de Murcia (bloque I: texto A de Homero o B de Esopo, traducción 4 p, morfología 1 p, sintaxis 1 p;
bloque II: léxico 2 p; bloque III: un tema de literatura de dos, 2 p). NO es un examen oficial."""

TITULO = 'Examen tipo PAU de Murcia resuelto'
INTRO = 'La PAU de Griego II de Murcia tiene <b>tres bloques</b>. <b>Bloque I</b> (6 puntos): eliges un texto, <b>A</b> (Homero) o <b>B</b> (Esopo), y sobre él haces la <b>traducción</b> (4 p), el <b>comentario morfológico</b> de dos palabras (1 p) y el <b>comentario sintáctico</b> de un fragmento (1 p). <b>Bloque II</b> (2 puntos): <b>léxico</b>, con derivados castellanos de dos palabras griegas y el comentario de dos helenismos. <b>Bloque III</b> (2 puntos): desarrollar <b>un tema de literatura</b> de dos. Puedes usar diccionario de griego.'
AVISO = 'Las preguntas y las soluciones son <b>de elaboración propia</b>: siguen la estructura del modelo de Murcia, pero no son un examen oficial. Los textos de Homero y la fábula de la zorra son originales (puede haber pequeñas variantes entre ediciones); el de la liebre y la tortuga está adaptado. Las traducciones son orientativas: hay otras correctas.'
VERIFICADO = ' y la estructura se ha contrastado con el examen de junio de 2025 publicado como modelo para 2026'

FUENTES = [
    ('Examen oficial PAU 2026, junio', 'https://www.examenesdepau.com/examen/murcia-griego-ebau-2026-ordinaria/hiaHss/'),
    ('Modelo de examen de Griego II para la PAU 2026 de Murcia (recursoseso.com)', 'https://www.recursoseso.com/modelo-examen-griego-ii-pau-2026-murcia/'),
    ('Textos griegos con análisis de cada palabra (Perseus Digital Library)', 'https://www.perseus.tufts.edu/hopper/'),
]

NOTA = 'Bloque I: traducción 4 p, morfología 1 p, sintaxis 1 p. Bloque II: léxico 2 p. Bloque III: un tema 2 p.'

M1 = dict(id='modelo1', nombre='Modelo 1', nota=NOTA, q=[
    dict(id='I.A', pre='Bloque I · texto A (6 p)', t='Homero, Ilíada I 1-5', temas='1, 5, 9, 11',
         enun=r'''<p><i>μῆνιν <u>ἄειδε</u> θεὰ Πηληϊάδεω Ἀχιλῆος<br>οὐλομένην, ἣ μυρί᾽ Ἀχαιοῖς ἄλγε᾽ <u>ἔθηκε</u>,<br>πολλὰς δ᾽ ἰφθίμους ψυχὰς Ἄϊδι προΐαψεν<br>ἡρώων, αὐτοὺς δὲ ἑλώρια τεῦχε κύνεσσιν<br>οἰωνοῖσί τε πᾶσι· Διὸς δ᾽ ἐτελείετο βουλή.</i></p>
<p class="muted">Notas: Πηληϊάδεω = genitivo de Πηληϊάδης, «hijo de Peleo»; μυρί(α) ἄλγε(α): neutros plurales sin contraer; Ἄϊδι: dativo de Ἅιδης; προΐαψεν: aoristo de προϊάπτω, «precipitar»; τεῦχε = ἔτευχε (sin aumento), de τεύχω, «hacer»; κύνεσσιν = κυσί.</p>
<p>1) Traduce (4 p). 2) Comentario morfológico de <i>ἄειδε</i> y <i>ἔθηκε</i> (1 p). 3) Comentario sintáctico de <i>ἣ μυρί᾽ Ἀχαιοῖς ἄλγε᾽ ἔθηκε</i> (1 p).</p>''',
         sol=r'''<p><b>1) Traducción</b>: «Canta, diosa, la cólera funesta de Aquiles, hijo de Peleo, que causó a los aqueos dolores sin número y precipitó al Hades muchas almas valerosas de héroes, y a ellos los hizo presa para los perros y para todas las aves; y se cumplía la voluntad de Zeus».</p>
<p><b>2) Morfología</b>: <i>ἄειδε</i>: 2.ª persona del singular del presente de imperativo activo de ἀείδω, «cantar». <i>ἔθηκε</i>: 3.ª persona del singular del aoristo de indicativo activo de τίθημι, «poner, causar» (aoristo en -κα de los verbos en -μι).</p>
<p><b>3) Sintaxis</b>: oración subordinada <b>de relativo</b> (adjetiva) cuyo antecedente es μῆνιν. ἥ, sujeto (nominativo femenino singular); μυρί(α) ἄλγε(α), CD (acusativo neutro plural; μυρία, adjetivo concertado); Ἀχαιοῖς, complemento indirecto (dativo plural); ἔθηκε, núcleo del predicado.</p>'''),
    dict(id='I.B', pre='Bloque I · texto B (6 p)', t='Esopo, La zorra y las uvas', temas='1, 6, 7, 9, 11',
         enun=r'''<p><i>Ἀλώπηξ <u>λιμώττουσα</u>, ὡς ἐθεάσατο ἀπό τινος ἀναδενδράδος βότρυας κρεμαμένους, ἠβουλήθη αὐτῶν περιγενέσθαι καὶ οὐκ ἠδύνατο. ἀπαλλαττομένη δὲ πρὸς ἑαυτὴν <u>εἶπεν</u>· «ὄμφακές εἰσιν». οὕτω καὶ τῶν ἀνθρώπων ἔνιοι τῶν πραγμάτων ἐφικέσθαι μὴ δυνάμενοι δι᾽ ἀσθένειαν τοὺς καιροὺς αἰτιῶνται.</i></p>
<p class="muted">Notas: ἀναδενδράς, -άδος, ἡ: «parra»; περιγίγνομαι + genitivo: «hacerse con»; ὄμφαξ, -ακος, ἡ: «uva verde»; ἐφικνέομαι + genitivo: «alcanzar».</p>
<p>1) Traduce (4 p). 2) Comentario morfológico de <i>λιμώττουσα</i> y <i>εἶπεν</i> (1 p). 3) Comentario sintáctico de <i>ὡς ἐθεάσατο… κρεμαμένους</i> (1 p).</p>''',
         sol=r'''<p><b>1) Traducción</b>: «Una zorra hambrienta, cuando vio unos racimos que colgaban de una parra, quiso hacerse con ellos y no podía. Al marcharse, se dijo a sí misma: “Están verdes”. Así también algunos hombres, al no poder alcanzar sus objetivos por su debilidad, culpan a las circunstancias».</p>
<p><b>2) Morfología</b>: <i>λιμώττουσα</i>: participio de presente activo, nominativo femenino singular, de λιμώττω, «tener hambre». <i>εἶπεν</i>: 3.ª persona del singular del aoristo de indicativo activo de λέγω (aoristo de otra raíz, εἶπον).</p>
<p><b>3) Sintaxis</b>: subordinada adverbial <b>temporal</b> introducida por ὡς («cuando») con aoristo de indicativo; ἐθεάσατο, de θεάομαι (deponente), núcleo; sujeto elíptico, la zorra; βότρυας, CD; κρεμαμένους, participio de presente de κρέμαμαι («estar colgado») concertado con βότρυας (predicativo con verbo de percepción: «que colgaban»); ἀπό τινος ἀναδενδράδος, complemento de lugar (origen) con el indefinido τινος.</p>'''),
    dict(id='II', pre='Bloque II · léxico (2 p)', t='Derivados y helenismos', temas='10',
         enun=r'''<p>1) Indica al menos dos derivados castellanos de <b>ψυχή</b> y de <b>χρόνος</b> y explica su significado (1 p). 2) Comenta los helenismos <i>biografía</i> y <i>anarquía</i>, indicando su significado y sus componentes griegos (1 p).</p>''',
         sol=r'''<p>1) <b>ψυχή</b> («alma, mente»): <i>psicología</i> (+ λόγος: «ciencia que estudia la mente»), <i>psiquiatra</i> (+ ἰατρός «médico»: «médico de las enfermedades mentales»). <b>χρόνος</b> («tiempo»): <i>cronómetro</i> (+ μέτρον: «instrumento que mide el tiempo»), <i>anacronismo</i> (ἀνά «hacia atrás» + χρόνος: «algo impropio de la época en que se sitúa»).</p>
<p>2) <b>Biografía</b>: βίος («vida») + γράφω («escribir»): «historia escrita de la vida de una persona». <b>Anarquía</b>: ἀν- privativa («sin») + ἀρχή («mando, gobierno»): «ausencia de gobierno o de autoridad».</p>'''),
    dict(id='III', pre='Bloque III · literatura (2 p): un tema', t='Homero o Esopo', temas='11',
         enun=r'''<p>Desarrolla uno: a) <b>Los poemas homéricos</b>: argumento, características del género e influencia posterior. b) <b>Las fábulas de Esopo</b>: personajes, temas, características del género e influencia posterior.</p>''',
         sol=r'''<p><b>a)</b> Autor y contexto (tradición oral, aedos, siglo VIII a. C., cuestión homérica). Argumento de la <i>Ilíada</i> (la cólera de Aquiles, la muerte de Patroclo y de Héctor, el rescate del cadáver por Príamo) y de la <i>Odisea</i> (el regreso de Odiseo: Telemaquia, viajes, venganza contra los pretendientes). Características: hexámetro dactílico, epítetos, fórmulas, símiles, intervención de los dioses, valores heroicos (honor, gloria, astucia). Influencia: Virgilio, Dante, Joyce, Kavafis, cine y literatura de viajes.</p>
<p><b>b)</b> Esopo (siglo VI a. C.), figura casi legendaria; transmisión oral y colecciones posteriores en prosa. Personajes: animales con rasgos humanos fijos (zorra astuta, león poderoso, lobo, cordero), también dioses y personas. Temas: prudencia, astucia, castigo de la soberbia, valor del trabajo. Rasgos: brevedad, prosa sencilla, diálogo, moraleja explícita (ὁ μῦθος δηλοῖ ὅτι…). Influencia: Fedro, la Edad Media (isopetes), La Fontaine, Samaniego e Iriarte.</p>'''),
])

M2 = dict(id='modelo2', nombre='Modelo 2', nota=NOTA, q=[
    dict(id='I.A', pre='Bloque I · texto A (6 p)', t='Homero, Odisea I 1-5', temas='1, 5, 9, 11',
         enun=r'''<p><i>ἄνδρα μοι <u>ἔννεπε</u>, μοῦσα, πολύτροπον, ὃς μάλα πολλὰ<br>πλάγχθη, ἐπεὶ Τροίης ἱερὸν πτολίεθρον <u>ἔπερσε</u>·<br>πολλῶν δ᾽ ἀνθρώπων ἴδεν ἄστεα καὶ νόον ἔγνω,<br>πολλὰ δ᾽ ὅ γ᾽ ἐν πόντῳ πάθεν ἄλγεα ὃν κατὰ θυμόν,<br>ἀρνύμενος ἥν τε ψυχὴν καὶ νόστον ἑταίρων.</i></p>
<p class="muted">Notas: πλάγχθη = ἐπλάγχθη, aoristo pasivo de πλάζω, «andar errante»; πτολίεθρον: «ciudadela»; ἴδεν = εἶδεν; πάθεν = ἔπαθεν, de πάσχω; ὅν, ἥν: posesivos «su»; ἀρνύμενος: «tratando de conseguir».</p>
<p>1) Traduce (4 p). 2) Comentario morfológico de <i>ἔννεπε</i> y <i>ἔπερσε</i> (1 p). 3) Comentario sintáctico de <i>ὃς μάλα πολλὰ πλάγχθη, ἐπεὶ Τροίης ἱερὸν πτολίεθρον ἔπερσε</i> (1 p).</p>''',
         sol=r'''<p><b>1) Traducción</b>: «Háblame, Musa, del hombre de muchos recursos que anduvo errante muchísimo después de destruir la sagrada ciudadela de Troya; vio las ciudades de muchos hombres y conoció su manera de pensar, y sufrió en el mar muchos dolores en su ánimo, tratando de salvar su vida y el regreso de sus compañeros».</p>
<p><b>2) Morfología</b>: <i>ἔννεπε</i>: 2.ª persona del singular del presente de imperativo activo de ἐννέπω, «decir, contar». <i>ἔπερσε</i>: 3.ª persona del singular del aoristo de indicativo activo de πέρθω, «destruir, saquear».</p>
<p><b>3) Sintaxis</b>: ὃς… πλάγχθη: subordinada <b>de relativo</b> con antecedente ἄνδρα; ὅς, sujeto; μάλα πολλά, complemento circunstancial (acusativo adverbial: «muchísimo»). ἐπεὶ… ἔπερσε: subordinada adverbial <b>temporal</b> («después de que») dependiente de πλάγχθη; Τροίης, complemento del nombre de πτολίεθρον; ἱερὸν πτολίεθρον, CD.</p>'''),
    dict(id='I.B', pre='Bloque I · texto B (6 p)', t='La liebre y la tortuga (adaptado de Esopo)', temas='5, 6, 7, 8',
         enun=r'''<p><i>Λαγωὸς κατεγέλα χελώνης ὡς βραδείας. ἡ δὲ χελώνη εἶπεν· «ἐγώ σε <u>νικήσω</u> ἐν δρόμῳ». ὁ δὲ λαγωὸς <u>πιστεύων</u> τῷ τάχει ἐκάθευδεν· ἡ δὲ χελώνη οὐκ ἐπαύσατο βαδίζουσα καὶ πρώτη ἀφίκετο. ὁ μῦθος δηλοῖ ὅτι πολλάκις ὁ πόνος τῆς φύσεως κρείττων ἐστίν.</i></p>
<p class="muted">Notas: καταγελάω + genitivo: «burlarse de»; τάχος, -ους, τό: «rapidez»; παύομαι + participio: «dejar de».</p>
<p>1) Traduce (4 p). 2) Comentario morfológico de <i>νικήσω</i> y <i>πιστεύων</i> (1 p). 3) Comentario sintáctico de <i>ὁ δὲ λαγωὸς πιστεύων τῷ τάχει ἐκάθευδεν</i> (1 p).</p>''',
         sol=r'''<p><b>1) Traducción</b>: «Una liebre se burlaba de una tortuga por lenta. La tortuga le dijo: “Yo te venceré en una carrera”. La liebre, confiando en su rapidez, se echó a dormir; pero la tortuga no dejó de caminar y llegó la primera. La fábula muestra que a menudo el esfuerzo es más fuerte que las cualidades naturales».</p>
<p><b>2) Morfología</b>: <i>νικήσω</i>: 1.ª persona del singular del futuro de indicativo activo de νικάω (contracto que alarga la vocal: νικη-σ-ω). <i>πιστεύων</i>: participio de presente activo, nominativo masculino singular, de πιστεύω, «confiar».</p>
<p><b>3) Sintaxis</b>: oración simple coordinada (δέ). ὁ λαγωός, sujeto; ἐκάθευδεν, imperfecto de καθεύδω, núcleo del predicado; πιστεύων, participio concertado con el sujeto, de valor causal («porque confiaba»); τῷ τάχει, complemento en dativo regido por πιστεύω.</p>'''),
    dict(id='II', pre='Bloque II · léxico (2 p)', t='Derivados y helenismos', temas='10',
         enun=r'''<p>1) Indica al menos dos derivados castellanos de <b>βίος</b> y de <b>φωνή</b> y explica su significado (1 p). 2) Comenta los helenismos <i>filantropía</i> y <i>epidemia</i> (1 p).</p>''',
         sol=r'''<p>1) <b>βίος</b> («vida»): <i>biología</i> («ciencia de los seres vivos»), <i>anfibio</i> (ἀμφί «a ambos lados» + βίος: «que vive en tierra y en agua»). <b>φωνή</b> («voz, sonido»): <i>teléfono</i> (τῆλε «lejos» + φωνή: «aparato para hablar a distancia»), <i>afonía</i> (ἀ- privativa: «pérdida de la voz»).</p>
<p>2) <b>Filantropía</b>: φίλος («amigo») + ἄνθρωπος («ser humano»): «amor al género humano», ayuda desinteresada a los demás. <b>Epidemia</b>: ἐπί («sobre») + δῆμος («pueblo»): «enfermedad que afecta a la vez a muchas personas de un lugar».</p>'''),
    dict(id='III', pre='Bloque III · literatura (2 p): un tema', t='Tragedia o historiografía', temas='12',
         enun=r'''<p>Desarrolla uno: a) <b>La tragedia griega</b>: origen, características, autores e influencia posterior. b) <b>La historiografía griega</b>: autores, obras, características e influencia posterior.</p>''',
         sol=r'''<p><b>a)</b> Origen en el culto a Dioniso (ditirambo) y concursos de las Grandes Dionisias en la Atenas del siglo V a. C. Elementos: actores con máscara, coro, estructura (prólogo, párodo, episodios, estásimos, éxodo), mito como argumento, catarsis. Autores: Esquilo (<i>Orestíada</i>), Sófocles (<i>Edipo rey</i>, <i>Antígona</i>), Eurípides (<i>Medea</i>). Influencia: Séneca, Shakespeare, Racine, Lorca, Buero Vallejo, la ópera y el cine.</p>
<p><b>b)</b> De los logógrafos a Heródoto, «padre de la historia» (guerras médicas, viajes, costumbres), Tucídides (guerra del Peloponeso, búsqueda de causas, discursos, rigor) y Jenofonte (<i>Anábasis</i>, <i>Helénicas</i>, prosa clara); después Polibio (el ascenso de Roma) y Plutarco (<i>Vidas paralelas</i>). Rasgos: prosa, investigación (ἱστορία) frente al mito, explicación humana de los hechos. Influencia: Salustio, Livio y Tácito; la historiografía moderna; Plutarco en Shakespeare.</p>'''),
])

EXAMENES = [M1, M2]
