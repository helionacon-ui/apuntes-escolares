from ej import *

E = {
    1: [
        vf('¿Es una lengua románica (procedente del latín)?', [('gallego', True), ('catalán', True), ('euskera', False), ('asturleonés', True)], ['Una de ellas es anterior a los romanos.'], ['El euskera es prerromano; las demás vienen del latín.']),
        rel('Une cada variedad con lo que la explica.', [('diatópica', 'el lugar'), ('diacrónica', 'la época'), ('diastrática', 'el nivel sociocultural'), ('diafásica', 'la situación comunicativa')], ['«topos» = lugar; «cronos» = tiempo.'], ['Diatópica: lugar; diacrónica: tiempo; diastrática: nivel; diafásica: situación.']),
        opc('El murciano es…', ['una variedad meridional del castellano', 'una lengua distinta del castellano', 'un dialecto del catalán'], 0, ['Tiene rasgos aragoneses, catalanes y andaluces.'], ['Una variedad (habla) meridional del castellano.']),
    ],
    2: [
        rel('¿Qué función del lenguaje predomina?', [('«¡Qué dolor de cabeza!»', 'expresiva'), ('«Cierra la puerta.»', 'apelativa'), ('«El agua hierve a 100 °C.»', 'representativa'), ('«¿Me oyes bien?»', 'fática')], ['Fática: comprobar el canal.'], ['Expresiva, apelativa, representativa y fática.']),
        rel('Une cada mecanismo de cohesión.', [('«Vi a Ana. La saludé.»', 'anáfora (pronombre)'), ('«Compré peras, manzanas y uvas. La fruta…»', 'hiperónimo'), ('«Luis come pescado; Marta, carne.»', 'elipsis')], ['Hiperónimo: palabra que engloba a otras.'], ['Anáfora con «la», hiperónimo «fruta», elipsis del verbo.']),
        opc('Escribir «Ey, profe, ¿qué pasa?» en un correo al director del instituto falla en…', ['la adecuación', 'la coherencia', 'la cohesión'], 0, ['Registro.'], ['Adecuación: el registro no se ajusta a la situación.']),
    ],
    3: [
        opc('¿Cuál está bien formulado como tema?', ['La importancia del agua para la agricultura murciana', 'El autor dice que el agua es importante y que hay que cuidarla porque…', 'Agua'], 0, ['Sintagma nominal con asunto y enfoque.'], ['Un sintagma nominal breve que recoge asunto y enfoque.']),
        vf('Un buen resumen…', [('usa tus propias palabras', True), ('incluye tu opinión', False), ('va en tercera persona', True), ('copia frases enteras del texto', False)], ['Objetividad.'], ['Propias palabras, tercera persona, sin opinión.']),
        vf('Rasgos del texto expositivo:', [('objetividad', True), ('tecnicismos', True), ('presente atemporal', True), ('lenguaje coloquial y emotivo', False)], ['Su fin es informar.'], ['Objetivo, con tecnicismos y presente atemporal.']),
    ],
    4: [
        orden('Ordena la estructura del relato.', ['Planteamiento', 'Nudo', 'Desenlace'], ['Presentación, conflicto, final.'], ['Planteamiento → nudo → desenlace.']),
        rel('¿Narrar, describir o dialogar?', [('«Era alta, de ojos verdes y voz suave.»', 'describir'), ('«Salió de casa, cogió el bus y llegó tarde.»', 'narrar'), ('«—¿Vienes? —preguntó Leo.»', 'dialogar')], ['¿Hechos, cómo es algo o palabras de personajes?'], ['Descripción, narración y diálogo.']),
        opc('En el diálogo escrito, cada intervención empieza con…', ['raya (—)', 'guion corto (-)', 'comillas'], 0, ['Es más larga que el guion.'], ['Con raya (—).']),
    ],
    5: [
        orden('Ordena las partes de una noticia.', ['Titular', 'Entradilla', 'Cuerpo'], ['Pirámide invertida.'], ['Titular → entradilla → cuerpo.']),
        rel('¿Información u opinión?', [('noticia', 'información'), ('editorial', 'opinión'), ('reportaje', 'información'), ('columna', 'opinión')], ['La opinión valora.'], ['Noticia y reportaje informan; editorial y columna opinan.']),
        opc('Las instrucciones suelen usar…', ['imperativo o infinitivo', 'pretérito imperfecto', 'futuro de subjuntivo'], 0, ['«Mezcla», «mezclar».'], ['Imperativo o infinitivo.']),
    ],
    6: [
        rel('¿Qué categoría es la palabra en negrita? «<b>Este</b> libro es <b>muy</b> <b>interesante</b>.»', [('Este', 'determinante'), ('muy', 'adverbio'), ('interesante', 'adjetivo')], ['El determinante acompaña al sustantivo.'], ['Este: determinante; muy: adverbio; interesante: adjetivo.']),
        rel('¿Cómo se ha formado?', [('panadero', 'derivación'), ('sacacorchos', 'composición'), ('ensuciar', 'parasíntesis'), ('ONU', 'sigla')], ['Parasíntesis: prefijo y sufijo a la vez.'], ['pan+ero; saca+corchos; en-suci-ar; Organización de las Naciones Unidas.']),
        opc('«Banco» (asiento) y «banco» (entidad) son un caso de…', ['polisemia u homonimia', 'sinonimia', 'antonimia'], 0, ['Misma forma, varios significados.'], ['Polisemia/homonimia.']),
    ],
    7: [
        huecos('Pon tilde donde haga falta: «El [[camión|camion]] llegó; [[árbol|arbol]]; [[examen|exámen]]».', ['camión: aguda en -n; árbol: llana en -l; examen: llana en -n.'], ['camión (aguda en n), árbol (llana no acabada en n, s o vocal), examen (llana en n, sin tilde).'], sel=True),
        rel('¿Diptongo o hiato?', [('cie-lo', 'diptongo'), ('dí-a', 'hiato'), ('ciu-dad', 'diptongo'), ('re-ír', 'hiato')], ['Cerrada tónica + abierta = hiato con tilde.'], ['cielo y ciudad: diptongo; día y reír: hiato.']),
        huecos('Tilde diacrítica: «[[Tú|Tu]] tienes [[tu|tú]] libro y [[él|el]] tiene el suyo.»', ['Pronombre personal con tilde.'], ['Tú (pronombre), tu (posesivo), él (pronombre).'], sel=True),
    ],
    8: [
        opc('Sujeto de «Me encantan las películas de miedo».', ['las películas de miedo', 'me', 'yo'], 0, ['Concuerda con el verbo (plural).'], ['«Las películas de miedo»: encantan (plural).']),
        rel('Función del complemento en negrita.', [('«Compré <b>un libro</b>.»', 'CD (lo compré)'), ('«Di el libro <b>a Ana</b>.»', 'CI (le di)'), ('«Hablamos <b>de música</b>.»', 'C. de régimen'), ('«Marta está <b>cansada</b>.»', 'atributo')], ['Sustituye por lo, le…'], ['CD, CI, C. de régimen y atributo.']),
        rel('Modalidad de la oración.', [('«¡Qué frío hace!»', 'exclamativa'), ('«Ojalá llueva.»', 'desiderativa'), ('«Quizá venga.»', 'dubitativa'), ('«Siéntate.»', 'imperativa')], ['Ojalá: deseo.'], ['Exclamativa, desiderativa, dubitativa e imperativa.']),
    ],
    9: [
        rel('Une cada subgénero narrativo.', [('mito', 'historia de dioses y héroes'), ('leyenda', 'hecho con base real y elementos fantásticos'), ('cuento', 'relato breve con pocos personajes'), ('novela', 'relato largo y complejo')], ['La leyenda parte de algo real.'], ['Mito, leyenda, cuento y novela.']),
        opc('«Aquella mañana me levanté temprano…». El narrador es…', ['interno (1.ª persona)', 'externo (3.ª persona)', 'no hay narrador'], 0, ['«me levanté».'], ['Interno, en primera persona.']),
        vf('Los tres grandes géneros literarios son:', [('narrativa', True), ('lírica', True), ('teatro', True), ('ensayo periodístico', False)], ['Narrar, expresar, representar.'], ['Narrativa, lírica y teatro.']),
    ],
    10: [
        num('¿Cuántas sílabas métricas tiene «Verde que te quiero verde»?', 8, ['ver-de-que-te-quie-ro-ver-de.', 'Termina en llana: se queda igual.'], ['8 sílabas fonológicas; llana, no se suma ni resta: octosílabo.']),
        rel('Une cada estrofa.', [('pareado', '2 versos'), ('terceto', '3 versos'), ('cuarteto', '4 versos de arte mayor'), ('soneto', '14 versos')], ['Soneto: dos cuartetos y dos tercetos.'], ['Pareado 2, terceto 3, cuarteto 4, soneto 14.']),
        rel('¿Rima consonante o asonante?', [('canción / corazón', 'consonante'), ('luna / dura', 'asonante')], ['Consonante: coinciden vocales y consonantes desde la tónica.'], ['-ón/-ón: consonante; u-a / u-a: asonante.']),
    ],
    11: [
        rel('Une cada elemento teatral.', [('acotación', 'indicación del autor sobre la escena'), ('monólogo', 'un personaje habla solo'), ('aparte', 'el personaje habla al público sin que le oigan los demás')], ['Las acotaciones suelen ir entre paréntesis.'], ['Acotación, monólogo y aparte.']),
        opc('Una obra con final desgraciado y personajes nobles es…', ['tragedia', 'comedia', 'sainete'], 0, ['El destino vence al héroe.'], ['Tragedia.']),
        opc('Un texto teatral se divide en…', ['actos y escenas', 'capítulos y párrafos', 'estrofas'], 0, ['Cambia el telón o entra un personaje.'], ['Actos (jornadas) y escenas.']),
    ],
    12: [
        vf('Rasgos de la literatura de tradición oral:', [('anónima', True), ('tiene variantes', True), ('un autor conocido la firma', False), ('se transmite de boca en boca', True)], ['Colectiva.'], ['Anónima, colectiva y con variantes.']),
        opc('El romance tiene versos…', ['octosílabos con rima asonante en los pares', 'endecasílabos con rima consonante', 'libres'], 0, ['Como «Abenámar».'], ['Octosílabos, rima asonante en los pares.']),
        opc('El trovo de Cartagena y La Unión es…', ['poesía improvisada en quintillas', 'un tipo de novela', 'una danza'], 0, ['Repentizar.'], ['Improvisación en quintillas.']),
    ],
}
