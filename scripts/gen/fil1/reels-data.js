/* Reels de Filosofía (1.º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('fi1-t1-filosofia', 1, 'Filosofía', 'Del mito al logos', [
  { t: 'title', kick: 'TEMA 1', text: '¿Qué es la filosofía?', sub: 'Amor a la sabiduría', d: 6, say: 'Tema uno. Qué es la filosofía y cómo empezó.' },
  { t: 'table', head: 'Mito y logos', rows: [['Mito', 'dioses, relato'], ['Logos', 'razones, naturaleza', 'c4']], d: 10 },
  { t: 'text', head: 'Tales de Mileto', body: 'Siglo VI a. C.: todo procede del agua. Primera respuesta racional.', d: 9, try: 1, tryq: '¿Qué buscaban los primeros filósofos?' },
  { t: 'text', head: 'Sócrates', body: 'Solo sé que no sé nada. Preguntar es el primer paso para saber.', d: 9 },
  E(['La filosofía nace del asombro', 'Busca razones', 'Sigue preguntando']) ],
  { after: 2, q: 'Los primeros filósofos buscaban…', o: ['el castigo de los dioses', 'el arjé o principio', 'oráculos', 'reyes'], a: 1, why: 'El principio natural de todo.' }),
R('fi1-t2-logica', 2, 'Lógica', 'Razonar bien', [
  { t: 'title', kick: 'TEMA 2', text: 'Lógica y argumentación', sub: 'Validez y falacias', d: 6, say: 'Tema dos. Cómo distinguir un buen argumento de uno tramposo.' },
  { t: 'text', head: 'Validez', body: 'Si las premisas son verdaderas, la conclusión no puede ser falsa.', d: 10 },
  { t: 'table', head: 'Formas', rows: [['Modus ponens', 'válido'], ['Modus tollens', 'válido'], ['Afirmar consecuente', 'falacia', 'c5']], d: 11, try: 1, tryq: '¿Es válido: si llueve, se moja; se moja, luego llueve?' },
  { t: 'text', head: 'Falacias', body: 'Ad hominem, hombre de paja, falso dilema, generalización apresurada.', d: 9 },
  E(['Validez ≠ verdad', 'Detecta falacias', 'Argumenta con razones']) ],
  { after: 2, q: '«Si llueve, se moja la calle; está mojada; luego llovió» es…', o: ['modus ponens', 'modus tollens', 'una falacia', 'una tautología'], a: 2, why: 'Afirmar el consecuente.' }),
R('fi1-t3-conocimiento', 3, 'Conocimiento', '¿Qué podemos saber?', [
  { t: 'title', kick: 'TEMA 3', text: 'Conocimiento y verdad', sub: 'Razón y experiencia', d: 6, say: 'Tema tres. Qué es conocer y qué es la verdad.' },
  { t: 'table', head: 'Corrientes', rows: [['Racionalismo', 'Descartes'], ['Empirismo', 'Locke, Hume'], ['Idealismo trascendental', 'Kant', 'c4']], d: 11 },
  { t: 'text', head: 'Verdad', body: 'Correspondencia, coherencia, utilidad o consenso.', d: 9, try: 1, tryq: '¿Quién dijo que la mente es una tabla rasa?' },
  { t: 'text', head: 'Posverdad', body: 'Cuando la emoción pesa más que los hechos.', d: 8 },
  E(['Conocer = creencia verdadera justificada', 'Contrasta fuentes', 'Duda con método']) ],
  { after: 2, q: 'La mente como tabla rasa es idea de…', o: ['Descartes', 'Platón', 'Locke', 'Kant'], a: 2, why: 'Empirismo.' }),
R('fi1-t4-ciencia', 4, 'Ciencia', 'Cómo avanza la ciencia', [
  { t: 'title', kick: 'TEMA 4', text: 'Filosofía de la ciencia', sub: 'Popper y Kuhn', d: 6, say: 'Tema cuatro. Qué hace científica a una teoría.' },
  { t: 'text', head: 'Falsación', body: 'Popper: una teoría es científica si podría ser refutada.', d: 10, try: 1, tryq: '¿Cuántos cisnes negros refutan la ley?' },
  { t: 'text', head: 'Paradigmas', body: 'Kuhn: ciencia normal, crisis y revolución científica.', d: 10 },
  { t: 'table', head: 'Ciencia y pseudociencia', rows: [['Astronomía', 'ciencia'], ['Astrología', 'pseudociencia', 'c5']], d: 8 },
  E(['Las teorías se corroboran, no se prueban', 'Paradigmas', 'Ciencia con ética']) ],
  { after: 1, q: 'Para refutar «todos los cisnes son blancos» basta…', o: ['mil cisnes blancos', 'un cisne negro', 'un experto', 'una votación'], a: 1, why: 'Asimetría de la falsación.' }),
R('fi1-t5-metafisica', 5, 'Metafísica', 'La pregunta por la realidad', [
  { t: 'title', kick: 'TEMA 5', text: 'Metafísica', sub: '¿Qué es lo real?', d: 6, say: 'Tema cinco. Qué es la realidad y si existe algo más allá de lo que vemos.' },
  { t: 'text', head: 'Platón', body: 'Mundo sensible y mundo de las Ideas: la caverna.', d: 10 },
  { t: 'text', head: 'Aristóteles', body: 'La forma está en las cosas: sustancia, materia y forma.', d: 9, try: 1, tryq: '¿Dónde están las Ideas para Platón?' },
  { t: 'table', head: 'Preguntas', rows: [['¿Existe Dios?', 'teísmo, ateísmo, agnosticismo'], ['¿Somos libres?', 'determinismo', 'c4']], d: 10 },
  E(['Realidad y apariencia', 'Ideas y sustancias', 'Libertad y determinismo']) ],
  { after: 2, q: 'Para Platón, las Ideas están…', o: ['en las cosas', 'en un mundo inteligible', 'en el lenguaje', 'en el cerebro'], a: 1, why: 'Separadas del mundo sensible.' }),
R('fi1-t6-humano', 6, 'Ser humano', '¿Qué somos?', [
  { t: 'title', kick: 'TEMA 6', text: 'El ser humano', sub: 'Naturaleza y cultura', d: 6, say: 'Tema seis. Qué nos hace humanos.' },
  { t: 'text', head: 'Evolución', body: 'Darwin: selección natural. Somos primates culturales.', d: 9 },
  { t: 'table', head: 'Mente y cuerpo', rows: [['Dualismo', 'Descartes'], ['Materialismo', 'mente = cerebro', 'c4']], d: 10, try: 1, tryq: '¿Mente y cerebro son lo mismo?' },
  { t: 'text', head: 'Existencialismo', body: 'Sartre: la existencia precede a la esencia; estamos condenados a ser libres.', d: 10 },
  E(['Naturaleza + cultura', 'El problema mente-cuerpo', 'Libertad y responsabilidad']) ],
  { after: 2, q: '«La existencia precede a la esencia» es de…', o: ['Platón', 'Descartes', 'Darwin', 'Sartre'], a: 3, why: 'Existencialismo.' }),
R('fi1-t7-ia', 7, 'IA', '¿Pueden pensar las máquinas?', [
  { t: 'title', kick: 'TEMA 7', text: 'Lenguaje, mente e IA', sub: 'Turing y Searle', d: 6, say: 'Tema siete. El lenguaje y la pregunta de si las máquinas piensan.' },
  { t: 'text', head: 'Test de Turing', body: 'Si no distinguimos a la máquina de una persona, ¿piensa?', d: 10 },
  { t: 'text', head: 'Habitación china', body: 'Searle: manipular símbolos no es entender.', d: 10, try: 1, tryq: '¿Sintaxis es semántica?' },
  { t: 'table', head: 'Ética de la IA', rows: [['Sesgos', 'datos'], ['Privacidad', 'datos personales'], ['Responsabilidad', '¿quién responde?', 'c4']], d: 10 },
  E(['Imitar no es comprender', 'IA débil y fuerte', 'Usa la IA con criterio']) ],
  { after: 2, q: 'La habitación china critica…', o: ['la IA fuerte', 'la lógica', 'el empirismo', 'la democracia'], a: 0, why: 'Que simular sea comprender.' }),
R('fi1-t8-etica', 8, 'Ética', '¿Qué debo hacer?', [
  { t: 'title', kick: 'TEMA 8', text: 'Ética', sub: 'Virtud, utilidad y deber', d: 6, say: 'Tema ocho. Las grandes teorías éticas.' },
  { t: 'table', head: 'Teorías', rows: [['Aristóteles', 'virtud, término medio'], ['Mill', 'mayor felicidad'], ['Kant', 'deber, imperativo', 'c4']], d: 12 },
  { t: 'text', head: 'Tranvía', body: '¿Desviarías un tranvía para salvar a cinco y matar a uno?', d: 10, try: 1, tryq: '¿Qué diría un utilitarista?' },
  { t: 'text', head: 'Autonomía', body: 'Actuar por normas que la propia razón acepta.', d: 8 },
  E(['Ética ≠ moral', 'Consecuencias, deber, carácter', 'Argumenta tu decisión']) ],
  { after: 2, q: 'Un utilitarista desviaría el tranvía porque…', o: ['es su deber', 'salva más vidas', 'lo dice la ley', 'es virtuoso'], a: 1, why: 'Mayor felicidad para el mayor número.' }),
R('fi1-t9-aplicada', 9, 'Ética aplicada', 'Dilemas de hoy', [
  { t: 'title', kick: 'TEMA 9', text: 'Ética aplicada', sub: 'Bioética, ambiente, cuidados', d: 6, say: 'Tema nueve. La ética ante los problemas actuales.' },
  { t: 'table', head: 'Bioética', rows: [['Autonomía', 'decide el paciente'], ['Beneficencia', 'hacer el bien'], ['No maleficencia', 'no dañar'], ['Justicia', 'equidad', 'c4']], d: 12 },
  { t: 'text', head: 'Mar Menor', body: 'Primer ecosistema de Europa con personalidad jurídica (2022).', d: 9, try: 1, tryq: '¿Qué principio protege el consentimiento informado?' },
  { t: 'text', head: 'Cuidado', body: 'Gilligan: relaciones, empatía y vulnerabilidad.', d: 8 },
  E(['Cuatro principios', 'Responsabilidad ambiental', 'Ética del cuidado']) ],
  { after: 2, q: 'El consentimiento informado protege la…', o: ['justicia', 'beneficencia', 'autonomía', 'propiedad'], a: 2, why: 'El paciente decide.' }),
R('fi1-t10-politica', 10, 'Política', '¿Por qué obedecemos?', [
  { t: 'title', kick: 'TEMA 10', text: 'Filosofía política', sub: 'El contrato social', d: 6, say: 'Tema diez. El origen y la legitimidad del poder.' },
  { t: 'table', head: 'Contractualistas', rows: [['Hobbes', 'soberano absoluto'], ['Locke', 'gobierno limitado'], ['Rousseau', 'voluntad general', 'c4']], d: 12, try: 1, tryq: '¿Quién defiende la voluntad general?' },
  { t: 'text', head: 'Weber', body: 'Legitimidad tradicional, carismática y legal-racional.', d: 9 },
  { t: 'text', head: 'Montesquieu', body: 'Separación de poderes: que el poder frene al poder.', d: 8 },
  E(['El pacto es una hipótesis', 'Poder legítimo', 'Separación de poderes']) ],
  { after: 1, q: 'La voluntad general es de…', o: ['Hobbes', 'Locke', 'Weber', 'Rousseau'], a: 3, why: 'El contrato social, 1762.' }),
R('fi1-t11-justicia', 11, 'Justicia', '¿Qué es una sociedad justa?', [
  { t: 'title', kick: 'TEMA 11', text: 'Justicia y derechos', sub: 'Rawls y la democracia', d: 6, say: 'Tema once. Justicia, derechos humanos y democracia.' },
  { t: 'text', head: 'Velo de ignorancia', body: 'Elige las reglas sin saber qué lugar ocuparás.', d: 10, try: 1, tryq: '¿Qué sociedad elegirías?' },
  { t: 'text', head: 'Principio de diferencia', body: 'Desigualdades solo si benefician a los peor situados.', d: 9 },
  { t: 'table', head: 'Derechos humanos', rows: [['1.ª', 'civiles y políticos'], ['2.ª', 'sociales'], ['3.ª', 'solidaridad', 'c4']], d: 10 },
  E(['Rawls frente a Nozick', 'DUDH 1948', 'Democracia deliberativa']) ],
  { after: 2, q: 'El velo de ignorancia busca…', o: ['imparcialidad', 'beneficio propio', 'castigo', 'tradición'], a: 0, why: 'Decidir sin privilegios.' }),
R('fi1-t12-estetica', 12, 'Estética', '¿Qué es el arte?', [
  { t: 'title', kick: 'TEMA 12', text: 'Estética', sub: 'Belleza y arte', d: 6, say: 'Tema doce. La belleza y la pregunta por el arte.' },
  { t: 'table', head: 'Teorías del arte', rows: [['Mímesis', 'imitación'], ['Expresión', 'sentimientos'], ['Institucional', 'mundo del arte', 'c4']], d: 11 },
  { t: 'text', head: 'Kant', body: 'Lo bello agrada sin interés; lo sublime sobrecoge.', d: 9, try: 1, tryq: '¿Una tormenta en el mar es bella o sublime?' },
  { t: 'text', head: 'Benjamin', body: 'La reproducción técnica hace perder el aura de la obra.', d: 9 },
  E(['Bello, sublime, agradable', 'Duchamp cambió la pregunta', 'El gusto se educa']) ],
  { after: 2, q: 'Una tormenta inmensa sobre el mar es, para Kant,…', o: ['agradable', 'bella', 'sublime', 'fea'], a: 2, why: 'Grandeza que sobrecoge.' })
];
})();
