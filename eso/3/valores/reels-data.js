/* Reels de Valores Cívicos y Éticos (3.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('val3-t1-etica', 1, 'Ética', 'Pensar antes de actuar', [
  { t: 'title', kick: 'TEMA 1', text: '¿Qué es la ética?', sub: 'dignidad, libertad, responsabilidad', d: 6, say: 'Tema uno. Por qué pensar sobre el bien y el mal.' },
  { t: 'text', head: 'Moral y ética', body: 'La moral son normas; la ética pregunta por qué son buenas.', d: 9 },
  { t: 'table', head: 'Claves', rows: [['Dignidad', 'toda persona vale'], ['Libertad', 'puedo elegir', 'c2'], ['Responsabilidad', 'respondo de ello', 'c5']], d: 10 },
  { t: 'text', head: 'Un dilema', body: 'Cuando dos valores chocan: hechos, valores, opciones, decisión.', d: 9, try: 1, tryq: '¿Es lo mismo legal que justo?' },
  E(['Ética = razones', 'Dignidad', 'Libertad responsable']) ],
  { after: 2, q: 'Un dilema moral es…', o: ['un choque entre dos valores', 'una ley', 'un castigo', 'una costumbre'], a: 0, why: 'Cualquier opción tiene un coste.' }),
R('val3-t2-emociones', 2, 'Emociones', 'Conocerte para cuidarte', [
  { t: 'title', kick: 'TEMA 2', text: 'Identidad y emociones', sub: 'autoestima y asertividad', d: 6, say: 'Tema dos. Lo que sientes y cómo lo expresas.' },
  { t: 'table', head: 'Emociones', rows: [['Miedo', 'protege'], ['Ira', 'pone límites', 'c4'], ['Tristeza', 'pide apoyo', 'c2']], d: 10 },
  { t: 'text', head: 'Asertividad', body: 'Decir lo que piensas sin pisar al otro.', d: 9, try: 1, tryq: '¿Qué responderías con asertividad?' },
  { t: 'text', head: 'Relaciones sanas', body: 'Respeto y libertad. Controlar el móvil no es amor.', d: 9 },
  E(['Nombrar la emoción', 'Asertividad', 'Amor sin control']) ],
  { after: 2, q: 'Ser asertivo es…', o: ['decir lo que piensas con respeto', 'callar siempre', 'gritar', 'obedecer al grupo'], a: 0, why: 'Ni pasivo ni agresivo.' }),
R('val3-t3-teorias', 3, 'Teorías éticas', 'Brújulas morales', [
  { t: 'title', kick: 'TEMA 3', text: 'Normas y teorías éticas', sub: 'de la heteronomía a la autonomía', d: 6, say: 'Tema tres. Distintas formas de pensar el bien.' },
  { t: 'text', head: 'Autonomía', body: 'Pasar de obedecer por miedo a actuar por convicción.', d: 9 },
  { t: 'table', head: 'Teorías', rows: [['Aristóteles', 'virtud'], ['Kant', 'deber', 'c2'], ['Utilitarismo', 'consecuencias', 'c5']], d: 10 },
  { t: 'text', head: 'Cuidado', body: 'Atender a quien es vulnerable también es ética.', d: 9, try: 1, tryq: '¿Cuál es el término medio entre cobardía y temeridad?' },
  E(['Normas', 'Autonomía', 'Cuatro teorías']) ],
  { after: 2, q: 'Para Aristóteles la virtud es…', o: ['el término medio', 'el deber', 'el placer', 'la ley'], a: 0, why: 'Entre dos extremos.' }),
R('val3-t4-digital', 4, 'Ética digital', 'Persona también en la red', [
  { t: 'title', kick: 'TEMA 4', text: 'Ética digital', sub: 'privacidad, ciberacoso y bulos', d: 6, say: 'Tema cuatro. Cómo comportarse en internet.' },
  { t: 'text', head: 'Huella digital', body: 'Lo que subes deja rastro durante años.', d: 9 },
  { t: 'text', head: 'Ciberacoso', body: 'No reenvíes, guarda pruebas y cuéntalo.', d: 9, try: 1, tryq: '¿Qué teléfono ayuda en ciberseguridad?' },
  { t: 'table', head: 'Antes de compartir', rows: [['¿Quién?', 'fuente'], ['¿Cuándo?', 'fecha', 'c2'], ['¿Dónde más?', 'otros medios', 'c5']], d: 10 },
  E(['Pide permiso', 'Testigo activo', 'Comprueba antes']) ],
  { after: 2, q: 'Una señal de bulo es…', o: ['pedir que lo reenvíes ya', 'tener autor', 'tener fecha', 'citar fuentes'], a: 0, why: 'Busca difusión rápida.' }),
R('val3-t5-ddhh', 5, 'Derechos humanos', 'Derechos de todos', [
  { t: 'title', kick: 'TEMA 5', text: 'Los derechos humanos', sub: '1948 y la dignidad', d: 6, say: 'Tema cinco. Derechos por el hecho de ser persona.' },
  { t: 'text', head: '1948', body: 'La ONU aprueba la Declaración Universal el 10 de diciembre.', d: 9 },
  { t: 'table', head: 'Generaciones', rows: [['1.ª', 'libertades y voto'], ['2.ª', 'educación y sanidad', 'c2'], ['3.ª', 'paz y medio ambiente', 'c6']], d: 10 },
  { t: 'text', head: 'Infancia', body: 'La Convención de 1989 protege a los menores.', d: 9, try: 1, tryq: '¿Qué significa inalienable?' },
  E(['Universales', 'Inalienables', 'Indivisibles']) ],
  { after: 2, q: 'La Declaración Universal es de…', o: ['1948', '1789', '1978', '1989'], a: 0, why: 'Tras la Segunda Guerra Mundial.' }),
R('val3-t6-democracia', 6, 'Democracia', 'El poder del pueblo', [
  { t: 'title', kick: 'TEMA 6', text: 'Democracia y Constitución', sub: '1978 y el Estado de derecho', d: 6, say: 'Tema seis. Cómo decidimos entre todos.' },
  { t: 'table', head: 'Poderes', rows: [['Legislativo', 'leyes'], ['Ejecutivo', 'gobierno', 'c2'], ['Judicial', 'jueces', 'c5']], d: 10 },
  { t: 'text', head: 'Constitución', body: '1978: Estado social y democrático de derecho, monarquía parlamentaria.', d: 9, try: 1, tryq: '¿Dónde está la Asamblea Regional?' },
  { t: 'text', head: 'Participar', body: 'Votar, asociarse, el consejo escolar, el voluntariado.', d: 9 },
  E(['Separación de poderes', '1978', 'Participación']) ],
  { after: 2, q: 'Las leyes estatales las hacen…', o: ['las Cortes Generales', 'los jueces', 'el Gobierno', 'los ayuntamientos'], a: 0, why: 'Congreso y Senado.' }),
R('val3-t7-igualdad', 7, 'Igualdad', 'Mismos derechos, mismas oportunidades', [
  { t: 'title', kick: 'TEMA 7', text: 'Igualdad entre mujeres y hombres', sub: 'de la ley a la vida real', d: 6, say: 'Tema siete. La igualdad que falta por conseguir.' },
  { t: 'text', head: '1931', body: 'Clara Campoamor defiende el voto femenino en las Cortes.', d: 9 },
  { t: 'table', head: 'Desigualdades', rows: [['Brecha salarial', 'sueldos'], ['Techo de cristal', 'dirección', 'c2'], ['Cuidados', 'reparto desigual', 'c5']], d: 10 },
  { t: 'text', head: '016', body: 'Teléfono gratuito contra la violencia de género; no deja rastro.', d: 9, try: 1, tryq: '¿Qué es la corresponsabilidad?' },
  E(['Estereotipos', 'Igualdad real', '016']) ],
  { after: 2, q: 'Las españolas votaron por primera vez en elecciones generales en…', o: ['1933', '1978', '1900', '1945'], a: 0, why: 'Tras aprobarse el voto en 1931.' }),
R('val3-t8-diversidad', 8, 'Diversidad', 'Nadie fuera', [
  { t: 'title', kick: 'TEMA 8', text: 'Diversidad e inclusión', sub: 'contra toda discriminación', d: 6, say: 'Tema ocho. Lo diferente nos enriquece.' },
  { t: 'table', head: 'La escalera', rows: [['Estereotipo', 'idea'], ['Prejuicio', 'juicio', 'c5'], ['Discriminación', 'acto', 'c4']], d: 10 },
  { t: 'text', head: 'Inclusión', body: 'Cambiar el entorno para que todos participen.', d: 9, try: 1, tryq: '¿Qué es la aporofobia?' },
  { t: 'text', head: 'Testigo', body: 'Decir eso no está bien marca la diferencia.', d: 9 },
  E(['Diversidad', 'Inclusión', 'No al odio']) ],
  { after: 2, q: 'Rechazar a una persona por ser pobre es…', o: ['aporofobia', 'xenofobia', 'inclusión', 'empatía'], a: 0, why: 'Palabra creada por Adela Cortina.' }),
R('val3-t9-convivencia', 9, 'Convivencia', 'Conflicto sí, violencia no', [
  { t: 'title', kick: 'TEMA 9', text: 'Convivencia y conflictos', sub: 'mediación y acoso escolar', d: 6, say: 'Tema nueve. Resolver los problemas sin hacer daño.' },
  { t: 'text', head: 'Negociar', body: 'Buscar una solución en la que ganen las dos partes.', d: 9 },
  { t: 'text', head: 'Mediación', body: 'Una persona neutral ayuda a dialogar; no decide.', d: 9, try: 1, tryq: '¿Contar el acoso es chivarse?' },
  { t: 'table', head: 'Acoso', rows: [['Repetido', 'en el tiempo'], ['Desequilibrio', 'de poder', 'c4'], ['Intención', 'de dañar', 'c5']], d: 10 },
  E(['Escuchar', 'Mediar', 'Romper el silencio']) ],
  { after: 2, q: 'En el acoso escolar hay…', o: ['repetición y desequilibrio de poder', 'una discusión puntual', 'un desacuerdo', 'una broma entre iguales'], a: 0, why: 'Por eso no se resuelve con mediación.' }),
R('val3-t10-justicia', 10, 'Justicia', 'A cada uno lo suyo', [
  { t: 'title', kick: 'TEMA 10', text: 'Justicia y bien común', sub: 'equidad e impuestos', d: 6, say: 'Tema diez. Cómo repartir con justicia.' },
  { t: 'table', head: 'Ideas', rows: [['Igualdad', 'lo mismo'], ['Equidad', 'lo que necesitas', 'c2']], d: 10 },
  { t: 'text', head: 'Impuestos', body: 'Pagan institutos, hospitales y pensiones.', d: 9, try: 1, tryq: '¿El IVA es directo o indirecto?' },
  { t: 'text', head: 'Pobreza', body: 'También existe en España; la solidaridad nos compromete.', d: 9 },
  E(['Equidad', 'Estado del bienestar', 'Solidaridad']) ],
  { after: 2, q: 'Dar más a quien más lo necesita es…', o: ['equidad', 'igualdad', 'caridad', 'fraude'], a: 0, why: 'Compensa las desigualdades.' }),
R('val3-t11-clima', 11, 'Clima', 'Un planeta para mañana', [
  { t: 'title', kick: 'TEMA 11', text: 'Ética ambiental', sub: 'y emergencia climática', d: 6, say: 'Tema once. Responsabilidad con el planeta.' },
  { t: 'text', head: 'Calentamiento', body: 'Más CO₂, más efecto invernadero: olas de calor, sequías y DANA.', d: 9 },
  { t: 'table', head: 'Posturas', rows: [['Antropocentrismo', 'vale lo útil'], ['Biocentrismo', 'vale lo vivo', 'c6'], ['Ecocentrismo', 'valen los ecosistemas', 'c2']], d: 10 },
  { t: 'text', head: 'Mar Menor', body: 'Desde 2022, primera laguna de Europa con derechos propios.', d: 9, try: 1, tryq: '¿Qué es mitigar?' },
  E(['Mitigar y adaptar', 'Generaciones futuras', 'Mar Menor']) ],
  { after: 2, q: 'El Mar Menor tiene personalidad jurídica desde…', o: ['2022', '2015', '1978', '2000'], a: 0, why: 'Por iniciativa popular.' }),
R('val3-t12-consumo', 12, 'Consumo', 'Cada compra cuenta', [
  { t: 'title', kick: 'TEMA 12', text: 'Consumo responsable', sub: 'ODS y bienestar animal', d: 6, say: 'Tema doce. Comprar, cuidar y compartir.' },
  { t: 'table', head: 'Las R', rows: [['Reducir', 'lo primero'], ['Reutilizar', 'segunda vida', 'c2'], ['Reciclar', 'lo último', 'c6']], d: 10 },
  { t: 'text', head: 'Agenda 2030', body: '17 objetivos de la ONU para personas y planeta.', d: 9, try: 1, tryq: '¿Qué ODS trata del clima?' },
  { t: 'text', head: 'Animales', body: 'Son seres sintientes: adopta y no abandones.', d: 9 },
  E(['Menos y mejor', '17 ODS', 'Tenencia responsable']) ],
  { after: 2, q: 'La R más importante es…', o: ['reducir', 'reciclar', 'comprar', 'tirar'], a: 0, why: 'Lo que no se consume no contamina.' })
];
})();
