/* Reels de Biología. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('b-t1-agua', 1, 'Agua', 'La molécula que hace posible la vida', [
  { t: 'title', kick: 'TEMA 1', text: 'Agua y sales', sub: 'Polaridad y puentes de hidrógeno', d: 6, say: 'Tema uno. Por qué el agua es tan especial.' },
  { t: 'steps', head: 'Propiedades', items: ['Disolvente universal', 'Alto calor específico', 'Cohesión y capilaridad', 'El hielo flota'], d: 12, try: 1, tryq: '¿Qué propiedad amortigua la temperatura?' },
  { t: 'table', head: 'Ósmosis', rows: [['hipotónico', 'entra agua'], ['isotónico', 'no cambia'], ['hipertónico', 'sale agua', 'c4']], d: 12 },
  { t: 'text', head: 'Salinas de San Pedro', body: 'Artemia y Dunaliella viven en agua muy hipertónica. La microalga da a algunas balsas su color rojizo.', d: 10 },
  { t: 'end', items: ['Polar → puentes de H', 'El agua va hacia donde hay más soluto', 'Tampón de la sangre: bicarbonato'], d: 7 } ],
  { after: 2, q: 'Un glóbulo rojo en agua destilada…', o: ['se hincha y estalla', 'se arruga', 'no cambia', 'se divide'], a: 0, why: 'El medio es hipotónico: entra agua.' }),
R('b-t2-glucidos', 2, 'Glúcidos y lípidos', 'Azúcares y grasas', [
  { t: 'title', kick: 'TEMA 2', text: 'Glúcidos y lípidos', sub: 'Energía y estructura', d: 6, say: 'Tema dos. Azúcares y grasas.' },
  { t: 'table', head: 'Polisacáridos', rows: [['almidón', 'reserva vegetal (α)'], ['glucógeno', 'reserva animal (α)'], ['celulosa', 'pared vegetal (β)', 'c4']], d: 13 },
  { t: 'text', head: 'Sacarosa', body: 'Glucosa más fructosa unidas por sus carbonos anoméricos: por eso no es reductora.', d: 10 },
  { t: 'steps', head: 'Lípidos', items: ['Triglicéridos: reserva', 'Fosfolípidos: membranas', 'Esteroides: colesterol, hormonas', 'Terpenos: vitaminas A, E, K'], d: 12, try: 1, tryq: '¿Qué lípido forma las membranas?' },
  { t: 'end', items: ['α se digiere, β no', 'Saponificación: grasa + base → jabón', 'Anfipático: cabeza polar, colas apolares'], d: 7 } ],
  { after: 1, q: '¿Por qué no digerimos la celulosa?', o: ['por sus enlaces β', 'porque no tiene glucosa', 'porque es un lípido', 'porque es muy pequeña'], a: 0, why: 'No tenemos celulasas.' }),
R('b-t3-proteinas', 3, 'Proteínas', 'Proteínas y enzimas', [
  { t: 'title', kick: 'TEMA 3', text: 'Proteínas', sub: 'La forma es la función', d: 6, say: 'Tema tres. Proteínas y enzimas.' },
  { t: 'steps', head: 'Estructura', items: ['Primaria: secuencia', 'Secundaria: hélice α, lámina β', 'Terciaria: forma 3D', 'Cuaternaria: varias cadenas'], d: 13, try: 0, tryq: '¿Qué estructura se conserva al desnaturalizar?' },
  { t: 'text', head: 'Enzimas', body: 'Bajan la energía de activación. Km es la concentración de sustrato que da la mitad de la velocidad máxima.', d: 11 },
  { t: 'table', head: 'Inhibidores', rows: [['competitivo', 'sube Km'], ['no competitivo', 'baja Vmáx', 'c4']], d: 10 },
  { t: 'end', items: ['Enlace peptídico: COOH + NH₂', 'Calor y pH desnaturalizan', 'Coenzimas: vitaminas B'], d: 7 } ],
  { after: 1, q: 'La desnaturalización rompe…', o: ['los enlaces débiles del plegamiento', 'los enlaces peptídicos', 'los aminoácidos', 'el ADN'], a: 0, why: 'La primaria se conserva.' }),
R('b-t4-nucleicos', 4, 'Ácidos nucleicos', 'ADN y ARN', [
  { t: 'title', kick: 'TEMA 4', text: 'Ácidos nucleicos', sub: 'El libro de instrucciones', d: 6, say: 'Tema cuatro. ADN y ARN.' },
  { t: 'steps', head: 'Nucleótido', items: ['Fosfato', 'Pentosa', 'Base nitrogenada'], d: 10, try: 2, tryq: '¿Qué base cambia en el ARN?' },
  { t: 'table', head: 'Doble hélice', rows: [['A = T', '2 puentes de H'], ['G ≡ C', '3 puentes de H'], ['cadenas', 'antiparalelas', 'c4']], d: 12 },
  { t: 'text', head: 'Chargaff', body: 'Si un ADN tiene 22 % de adenina, tiene 22 % de timina y 28 % de guanina y de citosina.', d: 11 },
  { t: 'end', items: ['ARN: ribosa y uracilo', 'ARNm, ARNt, ARNr', 'Complementaria: cambia letras y gira extremos'], d: 7 } ],
  { after: 2, q: 'Con 30 % de A, ¿cuánta G hay?', o: ['20 %', '30 %', '40 %', '70 %'], a: 0, why: 'A + T = 60 %; G = C = 20 %.' }),
R('b-t5-celula', 5, 'La célula', 'Membrana y orgánulos', [
  { t: 'title', kick: 'TEMA 5', text: 'La célula', sub: 'Membrana y orgánulos', d: 6, say: 'Tema cinco. Dentro de la célula.' },
  { t: 'table', head: 'Transporte', rows: [['difusión simple', 'O₂, CO₂'], ['facilitada', 'iones, glucosa'], ['activo', 'bombas con ATP', 'c4']], d: 12 },
  { t: 'steps', head: 'Ruta de secreción', items: ['Retículo rugoso', 'Aparato de Golgi', 'Vesícula', 'Exocitosis'], d: 12, try: 1, tryq: '¿Dónde se empaquetan las proteínas?' },
  { t: 'text', head: 'Endosimbiosis', body: 'Mitocondrias y cloroplastos tienen doble membrana, ADN circular y ribosomas 70S: fueron bacterias.', d: 11 },
  { t: 'end', items: ['Procariota: sin núcleo', 'Bomba Na⁺/K⁺: 3 fuera, 2 dentro', 'Vegetal: pared, cloroplastos, vacuola'], d: 7 } ],
  { after: 1, q: 'La bomba de Na⁺/K⁺ es transporte…', o: ['activo', 'pasivo', 'por ósmosis', 'por fagocitosis'], a: 0, why: 'Gasta ATP y va contra gradiente.' }),
R('b-t6-ciclo', 6, 'Ciclo celular', 'Mitosis y meiosis', [
  { t: 'title', kick: 'TEMA 6', text: 'Dividirse', sub: 'Mitosis y meiosis', d: 6, say: 'Tema seis. Cómo se dividen las células.' },
  { t: 'steps', head: 'Mitosis', items: ['Profase', 'Metafase', 'Anafase', 'Telofase'], d: 11, try: 2, tryq: '¿Cuándo se separan las cromátidas?' },
  { t: 'table', head: 'Mitosis o meiosis', rows: [['mitosis', '2 células 2n iguales'], ['meiosis', '4 células n distintas', 'c4']], d: 11 },
  { t: 'text', head: 'Variabilidad', body: 'Sobrecruzamiento en la profase I y reparto al azar de los homólogos en la anafase I.', d: 11 },
  { t: 'end', items: ['El ADN se copia en la fase S', 'n cuenta cromosomas, c cuenta ADN', 'Meiosis I separa homólogos'], d: 7 } ],
  { after: 1, q: '¿En qué fase se alinean los cromosomas en el centro?', o: ['metafase', 'profase', 'anafase', 'telofase'], a: 0, why: 'Placa ecuatorial.' }),
R('b-t7-catabolismo', 7, 'Catabolismo', 'De la glucosa al ATP', [
  { t: 'title', kick: 'TEMA 7', text: 'Catabolismo', sub: 'Respiración y fermentación', d: 6, say: 'Tema siete. Cómo saca energía la célula.' },
  { t: 'steps', head: 'Respiración', items: ['Glucólisis (citosol)', 'Acetil-CoA', 'Ciclo de Krebs (matriz)', 'Cadena respiratoria (crestas)'], d: 13, try: 3, tryq: '¿Dónde se forma la mayor parte del ATP?' },
  { t: 'table', head: 'Balance', rows: [['respiración', '≈ 30-32 ATP'], ['fermentación', '2 ATP', 'c4']], d: 10 },
  { t: 'text', head: 'Vino y pan', body: 'Sin oxígeno las levaduras fermentan: etanol y CO₂. Así se hacen el vino de Jumilla y el pan.', d: 10 },
  { t: 'end', items: ['O₂: aceptor final de electrones', 'ATP sintasa: gradiente de H⁺', 'Fermentar regenera NAD⁺'], d: 7 } ],
  { after: 1, q: '¿Dónde ocurre el ciclo de Krebs?', o: ['matriz mitocondrial', 'citosol', 'crestas', 'cloroplasto'], a: 0, why: 'La cadena está en las crestas.' }),
R('b-t8-fotosintesis', 8, 'Fotosíntesis', 'Luz convertida en azúcar', [
  { t: 'title', kick: 'TEMA 8', text: 'Fotosíntesis', sub: 'Fase luminosa y ciclo de Calvin', d: 6, say: 'Tema ocho. Cómo fabrican las plantas su alimento.' },
  { t: 'table', head: 'Dos fases', rows: [['luminosa', 'ATP, NADPH, O₂'], ['Calvin', 'CO₂ → azúcar', 'c4']], d: 12 },
  { t: 'text', head: 'El oxígeno', body: 'Sale de la rotura del agua, no del CO₂. Lo demostraron con oxígeno marcado.', d: 10 },
  { t: 'steps', head: 'Factores', items: ['Luz', 'CO₂', 'Temperatura', 'Agua'], d: 11, try: 0, tryq: '¿Qué factor limita con poca luz?' },
  { t: 'end', items: ['RuBisCO fija el CO₂', 'Cíclica: solo ATP', 'Quimiosíntesis: bacterias nitrificantes'], d: 7 } ],
  { after: 2, q: 'El O₂ de la fotosíntesis viene…', o: ['del agua', 'del CO₂', 'de la glucosa', 'del suelo'], a: 0, why: 'Fotólisis del agua.' }),
R('b-t9-expresion', 9, 'Genética molecular', 'Del gen a la proteína', [
  { t: 'title', kick: 'TEMA 9', text: 'Del gen a la proteína', sub: 'Replicación, transcripción, traducción', d: 6, say: 'Tema nueve. Cómo se lee el ADN.' },
  { t: 'steps', head: 'Replicación', items: ['Helicasa abre', 'Primasa pone cebador', 'Polimerasa alarga 5′→3′', 'Ligasa une Okazaki'], d: 13, try: 2, tryq: '¿En qué sentido alarga la polimerasa?' },
  { t: 'table', head: 'Código', rows: [['AUG', 'inicio (Met)'], ['UAA, UAG, UGA', 'parada'], ['64 codones', '20 aminoácidos', 'c4']], d: 12 },
  { t: 'text', head: 'Maduración', body: 'En eucariotas el ARNm recibe caperuza y cola de poli-A, y se eliminan los intrones.', d: 10 },
  { t: 'end', items: ['Semiconservativa', 'Molde 3′→5′, producto 5′→3′', 'Código degenerado y universal'], d: 7 } ],
  { after: 2, q: '¿Qué codón inicia la traducción?', o: ['AUG', 'UAA', 'GGC', 'UGA'], a: 0, why: 'Codifica metionina.' }),
R('b-t10-herencia', 10, 'Herencia', 'Mutaciones y herencia', [
  { t: 'title', kick: 'TEMA 10', text: 'Mutaciones y herencia', sub: 'De Mendel al cáncer', d: 6, say: 'Tema diez. Erratas en el ADN y cómo se heredan los genes.' },
  { t: 'table', head: 'Mutaciones', rows: [['génicas', 'una o pocas bases'], ['cromosómicas', 'estructura'], ['genómicas', 'número (trisomía 21)', 'c4']], d: 12 },
  { t: 'text', head: 'Fenilcetonuria', body: 'Autosómica recesiva. Se detecta con la prueba del talón y se trata con una dieta pobre en fenilalanina.', d: 11 },
  { t: 'steps', head: 'Aa × Aa', items: ['1/4 AA', '2/4 Aa', '1/4 aa'], d: 10, try: 2, tryq: '¿Qué probabilidad hay de un hijo aa?' },
  { t: 'end', items: ['Ligada al X: afecta más a varones', 'Oncogenes y supresores de tumores', 'Mutación + selección = evolución'], d: 7 } ],
  { after: 3, q: 'Padres sanos con un hijo enfermo: la enfermedad es…', o: ['recesiva', 'dominante', 'del cromosoma Y', 'imposible'], a: 0, why: 'Los dos padres son portadores.' }),
R('b-t11-biotecnologia', 11, 'Biotecnología', 'Microbios y genes a la carta', [
  { t: 'title', kick: 'TEMA 11', text: 'Biotecnología', sub: 'Microorganismos e ingeniería genética', d: 6, say: 'Tema once. Los microbios trabajan para nosotros.' },
  { t: 'steps', head: 'ADN recombinante', items: ['Cortar (restricción)', 'Pegar (ligasa)', 'Meter (vector)', 'Elegir (marcador)'], d: 12, try: 1, tryq: '¿Qué enzima une los fragmentos?' },
  { t: 'table', head: 'PCR', rows: [['95 °C', 'separar'], ['55 °C', 'cebadores'], ['72 °C', 'copiar', 'c4']], d: 12 },
  { t: 'text', head: 'CRISPR', body: 'Francis Mojica estudió microbios de las salinas de Santa Pola. Su trabajo abrió el camino a la edición genética.', d: 11 },
  { t: 'end', items: ['Virus: no son células', 'Copias = 2 elevado a n', 'Insulina fabricada por bacterias'], d: 7 } ],
  { after: 2, q: 'Tras 10 ciclos de PCR, una molécula da…', o: ['1024', '20', '100', '512'], a: 0, why: '2¹⁰ = 1024.' }),
R('b-t12-inmunologia', 12, 'Inmunología', 'El ejército del cuerpo', [
  { t: 'title', kick: 'TEMA 12', text: 'Inmunidad', sub: 'Defensas innatas y adaptativas', d: 6, say: 'Tema doce. Cómo nos defendemos.' },
  { t: 'steps', head: 'Líneas de defensa', items: ['Barreras', 'Inflamación y fagocitos', 'Linfocitos B: anticuerpos', 'Linfocitos T: células infectadas'], d: 13, try: 2, tryq: '¿Qué células dan anticuerpos?' },
  { t: 'table', head: 'Respuesta', rows: [['primaria', 'lenta, débil'], ['secundaria', 'rápida, intensa', 'c4']], d: 10 },
  { t: 'text', head: 'Vacuna o suero', body: 'La vacuna enseña y deja memoria. El suero da anticuerpos hechos: actúa ya, pero no dura.', d: 11 },
  { t: 'end', items: ['Alergia: IgE e histamina', 'VIH: destruye los T CD4', 'Trasplantes: compatibilidad HLA'], d: 7 } ],
  { after: 2, q: 'Una vacuna da inmunidad…', o: ['artificial activa', 'artificial pasiva', 'natural pasiva', 'innata'], a: 0, why: 'El cuerpo fabrica sus anticuerpos.' })
];
})();
