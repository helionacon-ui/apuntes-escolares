/* Reels de Latín (4.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('la4-t1-origen', 1, 'Origen', 'Una lengua que sigue viva', [
  { t: 'title', kick: 'TEMA 1', text: 'El latín', sub: 'Origen, pronunciación y acento', d: 6, say: 'Tema uno. De dónde viene el latín y cómo se pronuncia.' },
  { t: 'text', head: 'Familia', body: 'Indoeuropeo → itálico → latín → lenguas romances: castellano, catalán, gallego, francés…', d: 10 },
  { t: 'table', head: 'Pronunciación', rows: [['c, g', 'siempre /k/, /g/'], ['v', 'como u'], ['ae', '/ai/', 'c4']], d: 10 },
  { t: 'text', head: 'Acento', body: 'Mira la penúltima: si es larga, ahí va el acento; si es breve, va a la antepenúltima.', d: 10, try: 1, tryq: '¿Dónde va el acento en dominus (mĭ breve)?' },
  E(['Nunca en la última', 'Dos consonantes alargan', 'Lee en voz alta']) ],
  { after: 3, q: 'dominus (mĭ breve) se acentúa…', o: ['domínus', 'dóminus', 'dominús', 'domìnus'], a: 1, why: 'Penúltima breve: antepenúltima.' }),
R('la4-t2-casos', 2, 'Casos', 'La terminación manda', [
  { t: 'title', kick: 'TEMA 2', text: 'Los casos', sub: 'Y la primera declinación', d: 6, say: 'Tema dos. Los casos y la primera declinación.' },
  { t: 'table', head: 'Casos', rows: [['Nominativo', 'sujeto'], ['Acusativo', 'CD'], ['Genitivo', 'CN'], ['Dativo', 'CI'], ['Ablativo', 'circunstancial', 'c4']], d: 12 },
  { t: 'text', head: 'Rosa, rosae', body: '-a, -a, -am, -ae, -ae, -ā | -ae, -ae, -as, -arum, -is, -is.', d: 10, try: 1, tryq: '¿Qué casos puede ser rosae?' },
  E(['El genitivo da la declinación', 'Anota todas las opciones', 'Verbo primero']) ],
  { after: 2, q: '«rosae» puede ser…', o: ['solo genitivo', 'G o D sg, N o V pl', 'solo plural', 'acusativo'], a: 1, why: 'Forma muy ambigua.' }),
R('la4-t3-segunda', 3, 'Segunda', 'Señores y templos', [
  { t: 'title', kick: 'TEMA 3', text: 'Segunda declinación', sub: 'Y adjetivos 2-1-2', d: 6, say: 'Tema tres. La segunda declinación y los adjetivos.' },
  { t: 'text', head: 'Dominus, templum', body: 'Genitivo en -i. Masculinos en -us, -er; neutros en -um.', d: 9 },
  { t: 'text', head: 'Regla del neutro', body: 'N = V = Ac. En plural, siempre -a.', d: 9, try: 1, tryq: '¿templa es femenino singular?' },
  { t: 'text', head: 'Concordancia', body: 'nauta bonus: mismo género, número y caso, aunque cambie la terminación.', d: 9 },
  E(['Genitivo en -i', 'Neutros en -a', 'Une adjetivo y nombre']) ],
  { after: 2, q: '«templa» es…', o: ['femenino sg', 'neutro plural', 'genitivo', 'dativo'], a: 1, why: 'Regla del neutro.' }),
R('la4-t4-verbo', 4, 'Verbo', 'Quién y cuándo', [
  { t: 'title', kick: 'TEMA 4', text: 'El verbo', sub: 'Tema de presente', d: 6, say: 'Tema cuatro. El verbo latino.' },
  { t: 'table', head: 'Conjugaciones', rows: [['1.ª', 'amāre'], ['2.ª', 'monēre'], ['3.ª', 'regĕre'], ['4.ª', 'audīre', 'c4']], d: 10 },
  { t: 'text', head: 'Desinencias', body: '-o/-m, -s, -t, -mus, -tis, -nt. Imperfecto con -ba-.', d: 9, try: 1, tryq: '¿reget es presente o futuro?' },
  E(['El infinitivo da la conjugación', '-ba- = imperfecto', 'En la 3.ª, e = futuro']) ],
  { after: 2, q: '«reget» es…', o: ['presente', 'futuro', 'imperfecto', 'perfecto'], a: 1, why: 'En la 3.ª el futuro va con -e-.' }),
R('la4-t5-tercera', 5, 'Tercera', 'El genitivo manda', [
  { t: 'title', kick: 'TEMA 5', text: 'Tercera declinación', sub: 'La más variada', d: 6, say: 'Tema cinco. La tercera declinación.' },
  { t: 'text', head: 'Raíz', body: 'Quita -is al genitivo: rex, reg-is; corpus, corpor-is.', d: 9, try: 1, tryq: '¿Raíz de miles, militis?' },
  { t: 'table', head: 'Temas', rows: [['Consonante', 'G pl -um'], ['En -i', 'G pl -ium'], ['Neutros', 'plural en -a', 'c4']], d: 10 },
  E(['Nunca desde el nominativo', 'Parisílabos: -ium', 'regem > rey']) ],
  { after: 1, q: 'La raíz de «miles, militis» es…', o: ['mil-', 'milit-', 'miles-', 'mile-'], a: 1, why: 'Del genitivo.' }),
R('la4-t6-preposiciones', 6, 'Cuarta y quinta', 'Lugar y preposiciones', [
  { t: 'title', kick: 'TEMA 6', text: '4.ª y 5.ª declinación', sub: 'Y preposiciones', d: 6, say: 'Tema seis. Cuarta y quinta declinación, y preposiciones.' },
  { t: 'text', head: 'Genitivos', body: '-ae, -i, -is, -us, -ei: las cinco declinaciones.', d: 9 },
  { t: 'table', head: 'In', rows: [['in urbem', 'a la ciudad'], ['in urbe', 'en la ciudad', 'c4']], d: 9, try: 1, tryq: '¿Romae significa «a Roma»?' },
  E(['Acusativo: movimiento', 'Ablativo: quietud y origen', 'Ciudades sin preposición']) ],
  { after: 2, q: '«Romae habitat» significa…', o: ['vive hacia Roma', 'vive en Roma', 'vive desde Roma', 'vive de Roma'], a: 1, why: 'Locativo.' }),
R('la4-t7-tiempos', 7, 'Perfecto', 'Llegué, vi, vencí', [
  { t: 'title', kick: 'TEMA 7', text: 'Tema de perfecto', sub: 'Imperfecto, futuro y pronombres', d: 6, say: 'Tema siete. Imperfecto, futuro, perfecto y pronombres.' },
  { t: 'formula', label: 'Perfecto', f: '-i, -isti, -it, -imus, -istis, -erunt', note: 'Veni, vidi, vici.', d: 10 },
  { t: 'text', head: 'Imperfecto y futuro', body: 'amabam = amaba; amabo = amaré; legam = leeré.', d: 9, try: 1, tryq: '¿Tema de perfecto de duco, duxi?' },
  E(['Cuarta forma del enunciado', '-isti, -erunt: perfecto', '-ba- = imperfecto']) ],
  { after: 2, q: 'Tema de perfecto de «duco, …, duxi»…', o: ['duc-', 'dux-', 'duct-', 'ducer-'], a: 1, why: 'De duxi.' }),
R('la4-t8-traduccion', 8, 'Traducción', 'Un método', [
  { t: 'title', kick: 'TEMA 8', text: 'Traducir', sub: 'Paso a paso', d: 6, say: 'Tema ocho. Un método para traducir.' },
  { t: 'table', head: 'Pasos', rows: [['1', 'verbo'], ['2', 'sujeto'], ['3', 'complementos'], ['4', 'orden castellano', 'c4']], d: 10 },
  { t: 'text', head: '-que', body: 'Se pega a la segunda palabra: Senatus Populusque Romanus.', d: 8, try: 1, tryq: '¿Por dónde se empieza a traducir?' },
  E(['Verbo primero', 'Sujeto omitido', 'Relee en castellano']) ],
  { after: 2, q: 'Se empieza a traducir por…', o: ['la primera palabra', 'el verbo', 'el adjetivo', 'el final'], a: 1, why: 'Da persona y número.' }),
R('la4-t9-evolucion', 9, 'Evolución', 'Del latín al castellano', [
  { t: 'title', kick: 'TEMA 9', text: 'Del latín al castellano', sub: 'Reglas y léxico', d: 6, say: 'Tema nueve. Cómo el latín se convirtió en castellano.' },
  { t: 'table', head: 'Reglas', rows: [['-m final', 'se pierde'], ['ĕ, ŏ', 'ie, ue'], ['p, t, c', 'b, d, g'], ['f-', 'h-', 'c4']], d: 11, try: 1, tryq: '¿llave y clave tienen el mismo origen?' },
  { t: 'text', head: 'Latinismos', body: 'grosso modo (sin «a»), motu proprio (sin «de»), statu quo.', d: 9 },
  E(['Patrimonial evoluciona', 'Cultismo apenas cambia', 'Parte del acusativo']) ],
  { after: 1, q: '«llave» y «clave» son…', o: ['sinónimos', 'un doblete', 'latinismos', 'arabismos'], a: 1, why: 'Mismo étimo, clavem.' }),
R('la4-t10-historia', 10, 'Historia', 'De aldea a imperio', [
  { t: 'title', kick: 'TEMA 10', text: 'Historia de Roma', sub: 'Monarquía, república, imperio', d: 6, say: 'Tema diez. La historia de Roma.' },
  { t: 'table', head: 'Fechas', rows: [['753 a. C.', 'fundación'], ['509 a. C.', 'república'], ['27 a. C.', 'Augusto'], ['476', 'fin de Occidente', 'c4']], d: 11, try: 1, tryq: '¿Fue Julio César emperador?' },
  { t: 'text', head: 'República', body: 'Dos cónsules anuales, senado, comicios y tribunos de la plebe con veto.', d: 9 },
  E(['Colegialidad y anualidad', 'Guerras púnicas', 'Augusto, primer emperador']) ],
  { after: 1, q: 'El primer emperador fue…', o: ['Julio César', 'Augusto', 'Rómulo', 'Nerón'], a: 1, why: '27 a. C.' }),
R('la4-t11-sociedad', 11, 'Sociedad', 'Vivir en Roma', [
  { t: 'title', kick: 'TEMA 11', text: 'Sociedad y religión', sub: 'Vida cotidiana y mitos', d: 6, say: 'Tema once. Cómo vivían y en qué creían los romanos.' },
  { t: 'table', head: 'Sociedad', rows: [['Patricios', 'élite antigua'], ['Plebeyos', 'mayoría libre'], ['Esclavos', 'sin derechos'], ['Libertos', 'liberados', 'c4']], d: 11 },
  { t: 'text', head: 'Ocio', body: 'Circo: carros. Anfiteatro: gladiadores. Teatro: obras.', d: 8, try: 1, tryq: '¿Dónde luchaban los gladiadores?' },
  E(['Pater familias', 'Dioses con nombre romano', 'Ovidio cuenta los mitos']) ],
  { after: 2, q: 'Los gladiadores luchaban en…', o: ['el circo', 'el anfiteatro', 'el teatro', 'las termas'], a: 1, why: 'El circo era para carreras.' }),
R('la4-t12-hispania', 12, 'Carthago Nova', 'Roma en Cartagena', [
  { t: 'title', kick: 'TEMA 12', text: 'Hispania romana', sub: 'Carthago Nova', d: 6, say: 'Tema doce. Hispania romana y Carthago Nova.' },
  { t: 'table', head: 'Cartagena', rows: [['h. 227 a. C.', 'Asdrúbal funda Qart Hadasht'], ['209 a. C.', 'Escipión la toma'], ['Augusto', 'teatro y foro', 'c4']], d: 11, try: 1, tryq: '¿Qué significa H S E en una lápida?' },
  { t: 'text', head: 'Riqueza', body: 'Plata de la sierra, puerto, esparto y garum.', d: 8 },
  E(['Púnica antes que romana', 'Teatro de Augusto', 'Desarrolla las abreviaturas']) ],
  { after: 2, q: '«H S E» significa…', o: ['hijo de', 'aquí yace', 'a los dioses Manes', 'de años'], a: 1, why: 'hic situs est.' })
];
})();
