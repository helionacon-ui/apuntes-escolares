/* Reels de Biología y Geología (3.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('bg3-t1-metodo', 1, 'Método', 'Piensa como científico', [
  { t: 'title', kick: 'TEMA 1', text: 'El trabajo científico', sub: 'preguntas y pruebas', d: 6, say: 'Tema uno. Cómo trabaja la ciencia.' },
  { t: 'text', head: 'Hipótesis', body: 'Una respuesta provisional que se puede comprobar con datos.', d: 9 },
  { t: 'table', head: 'Variables', rows: [['Independiente', 'la que cambio'], ['Dependiente', 'la que mido', 'c2'], ['Controladas', 'iguales']], d: 10, try: 1, tryq: '¿Para qué sirve el grupo control?' },
  { t: 'text', head: 'Repite', body: 'Muchos individuos y varias repeticiones: así el azar no engaña.', d: 8 },
  E(['Una variable cada vez', 'Grupo control', 'Correlación no es causa']) ],
  { after: 2, q: 'La variable que mido es la…', o: ['independiente', 'dependiente', 'controlada', 'aleatoria'], a: 1, why: 'Depende de la que cambio.' }),
R('bg3-t2-organizacion', 2, 'Organización', 'De célula a organismo', [
  { t: 'title', kick: 'TEMA 2', text: 'Organización', sub: 'Niveles y tejidos', d: 6, say: 'Tema dos. La organización del cuerpo humano.' },
  { t: 'table', head: 'Niveles', rows: [['1', 'célula'], ['2', 'tejido'], ['3', 'órgano'], ['4', 'aparato']], d: 10, try: 1, tryq: '¿El estómago es…?' },
  { t: 'text', head: 'Tejidos', body: 'Epitelial, conectivo, muscular y nervioso.', d: 8 },
  E(['Mitocondria: energía', 'Sangre: conectivo', 'Nutrición, relación, reproducción']) ],
  { after: 2, q: '¿El estómago es…?', o: ['un órgano', 'un tejido', 'una célula', 'un aparato'], a: 0, why: 'Tiene varios tejidos.' }),
R('bg3-t3-alimentacion', 3, 'Alimentación', 'Come variado', [
  { t: 'title', kick: 'TEMA 3', text: 'Alimentación', sub: 'Nutrientes y dieta', d: 6, say: 'Tema tres. Alimentación y nutrición.' },
  { t: 'table', head: 'kcal por gramo', rows: [['Hidratos', '4'], ['Proteínas', '4'], ['Grasas', '9']], d: 10, try: 1, tryq: '¿Más energía por gramo?' },
  { t: 'text', head: 'Etiquetas', body: 'Ingredientes de mayor a menor. Compara por 100 g.', d: 8 },
  E(['Plato saludable', 'Dieta mediterránea', 'Agua como bebida']) ],
  { after: 2, q: '¿Más energía por gramo?', o: ['grasas', 'proteínas', 'hidratos', 'vitaminas'], a: 0, why: '9 kcal/g.' }),
R('bg3-t4-digestivo', 4, 'Digestivo', 'Ocho metros de tubo', [
  { t: 'title', kick: 'TEMA 4', text: 'Digestivo', sub: 'Del bocado a la sangre', d: 6, say: 'Tema cuatro. El aparato digestivo.' },
  { t: 'table', head: 'Recorrido', rows: [['Boca', 'saliva'], ['Estómago', 'jugo gástrico'], ['Intestino delgado', 'absorción']], d: 10, try: 1, tryq: '¿Dónde se absorben los nutrientes?' },
  { t: 'text', head: 'Glándulas', body: 'Hígado (bilis), páncreas y salivales.', d: 8 },
  E(['Mecánica y química', 'Vellosidades', 'Fibra y agua']) ],
  { after: 2, q: '¿Dónde se absorben los nutrientes?', o: ['intestino delgado', 'estómago', 'esófago', 'boca'], a: 0, why: 'Vellosidades.' }),
R('bg3-t5-circulacion', 5, 'Circulación', 'Bomba y tuberías', [
  { t: 'title', kick: 'TEMA 5', text: 'Circulación', sub: 'Respiración y circulación', d: 6, say: 'Tema cinco. Respiración y circulación.' },
  { t: 'table', head: 'Vasos', rows: [['Arterias', 'salen del corazón'], ['Venas', 'vuelven'], ['Capilares', 'intercambio']], d: 10, try: 1, tryq: '¿Dónde se intercambian los gases?' },
  { t: 'text', head: 'Gasto cardíaco', body: '70 latidos por 70 mL: unos 5 L por minuto.', d: 8 },
  E(['Doble y completa', 'Diafragma', 'No fumar']) ],
  { after: 2, q: '¿Dónde se intercambian los gases?', o: ['alveolos', 'tráquea', 'corazón', 'laringe'], a: 0, why: 'Paredes finísimas.' }),
R('bg3-t6-excrecion', 6, 'Excreción', 'El filtro del cuerpo', [
  { t: 'title', kick: 'TEMA 6', text: 'Excreción', sub: 'Riñones y orina', d: 6, say: 'Tema seis. La excreción.' },
  { t: 'table', head: 'Recorrido', rows: [['Riñón', 'filtra'], ['Uréter', 'conduce'], ['Vejiga', 'almacena'], ['Uretra', 'expulsa']], d: 10, try: 1, tryq: '¿Qué no lleva la orina?' },
  { t: 'text', head: 'Nefrona', body: '180 L filtrados, 1,5 L de orina al día.', d: 8 },
  E(['Bebe agua', 'Egestión no es excreción', 'Donar órganos salva vidas']) ],
  { after: 2, q: '¿Qué no lleva la orina?', o: ['glucosa', 'agua', 'urea', 'sales'], a: 0, why: 'Se reabsorbe.' }),
R('bg3-t7-nervioso', 7, 'Nervioso', 'Cables y central', [
  { t: 'title', kick: 'TEMA 7', text: 'Nervioso', sub: 'Neuronas y sentidos', d: 6, say: 'Tema siete. El sistema nervioso y los sentidos.' },
  { t: 'table', head: 'Partes', rows: [['Cerebro', 'voluntario'], ['Cerebelo', 'equilibrio'], ['Médula', 'reflejos']], d: 10, try: 1, tryq: '¿Quién controla un reflejo?' },
  { t: 'text', head: 'Arco reflejo', body: 'Receptor, nervio sensitivo, médula, nervio motor, músculo.', d: 8 },
  E(['Sinapsis', 'Regla 60/60', 'Conos y bastones']) ],
  { after: 2, q: '¿Quién controla un reflejo?', o: ['la médula', 'la corteza', 'el corazón', 'el cerebelo'], a: 0, why: 'Respuesta rápida.' }),
R('bg3-t8-endocrino', 8, 'Hormonas', 'Mensajes químicos', [
  { t: 'title', kick: 'TEMA 8', text: 'Hormonas', sub: 'Hormonas y movimiento', d: 6, say: 'Tema ocho. El sistema endocrino y el aparato locomotor.' },
  { t: 'table', head: 'Glándulas', rows: [['Páncreas', 'insulina'], ['Tiroides', 'tiroxina'], ['Suprarrenal', 'adrenalina']], d: 10, try: 1, tryq: '¿Qué hormona baja la glucosa?' },
  { t: 'text', head: 'Locomotor', body: '206 huesos, más de 600 músculos.', d: 8 },
  E(['Tendón y ligamento', 'Antagonistas', 'Calcio y sol']) ],
  { after: 2, q: '¿Qué hormona baja la glucosa?', o: ['insulina', 'glucagón', 'adrenalina', 'tiroxina'], a: 0, why: 'Páncreas.' }),
R('bg3-t9-reproduccion', 9, 'Reproducción', 'Una nueva vida', [
  { t: 'title', kick: 'TEMA 9', text: 'Reproducción', sub: 'Pubertad y embarazo', d: 6, say: 'Tema nueve. La reproducción humana.' },
  { t: 'table', head: 'Cromosomas', rows: [['Óvulo', '23'], ['Espermatozoide', '23'], ['Cigoto', '46']], d: 10, try: 1, tryq: '¿Dónde ocurre la fecundación?' },
  { t: 'text', head: 'Embarazo', body: 'Unas 40 semanas; la placenta alimenta al feto.', d: 8 },
  E(['Respeto y consentimiento', 'Preservativo e ITS', 'Cada uno a su ritmo']) ],
  { after: 2, q: '¿Dónde ocurre la fecundación?', o: ['en la trompa', 'en el útero', 'en el ovario', 'en la vagina'], a: 0, why: 'Luego baja al útero.' }),
R('bg3-t10-salud', 10, 'Salud', 'Defensas en acción', [
  { t: 'title', kick: 'TEMA 10', text: 'Salud', sub: 'Inmunidad y vacunas', d: 6, say: 'Tema diez. Salud, enfermedad y sistema inmunitario.' },
  { t: 'table', head: 'Tratamientos', rows: [['Bacterias', 'antibióticos'], ['Virus', 'vacunas, antivirales']], d: 10, try: 1, tryq: '¿Contra qué sirven los antibióticos?' },
  { t: 'text', head: 'Inmunidad de grupo', body: 'Si casi todos se vacunan, el microbio no circula.', d: 8 },
  E(['Lávate las manos', 'Duerme 8-10 h', 'Pide ayuda si lo necesitas']) ],
  { after: 2, q: '¿Contra qué sirven los antibióticos?', o: ['bacterias', 'virus', 'alergias', 'todo'], a: 0, why: 'Solo bacterias.' }),
R('bg3-t11-relieve', 11, 'Relieve', 'Agua, viento y riesgo', [
  { t: 'title', kick: 'TEMA 11', text: 'El relieve', sub: 'y los riesgos', d: 6, say: 'Tema once. Cómo se modela el paisaje.' },
  { t: 'text', head: 'Procesos', body: 'Meteorización, erosión, transporte y sedimentación.', d: 8 },
  { t: 'text', head: 'Ramblas', body: 'Cauces secos que con lluvia intensa llevan avenidas en minutos.', d: 9, try: 1, tryq: '¿Qué factor baja si no construimos en zonas inundables?' },
  { t: 'table', head: 'Riesgo', rows: [['Peligrosidad', 'el fenómeno'], ['Exposición', 'lo que hay', 'c2'], ['Vulnerabilidad', 'cuánto se daña', 'c4']], d: 10 },
  E(['Internos construyen', 'Externos desgastan', 'Prevenir']) ],
  { after: 2, q: 'No construir en ramblas reduce…', o: ['la peligrosidad', 'la exposición', 'la lluvia', 'la erosión'], a: 1, why: 'Hay menos bienes en peligro.' }),
R('bg3-t12-ecologia', 12, 'Ecología', 'Energía, materia y Mar Menor', [
  { t: 'title', kick: 'TEMA 12', text: 'Ecosistemas', sub: 'y sostenibilidad', d: 6, say: 'Tema doce. Ecosistemas y sostenibilidad.' },
  { t: 'table', head: 'Niveles', rows: [['Productores', 'luz → materia'], ['Consumidores', 'comen a otros', 'c2'], ['Descomponedores', 'reciclan']], d: 10 },
  { t: 'text', head: '10 %', body: 'Solo una pequeña parte de la energía pasa al siguiente nivel.', d: 8, try: 1, tryq: '¿Qué causa la eutrofización?' },
  { t: 'text', head: 'Mar Menor', body: 'Exceso de nitratos, algas, falta de oxígeno y muerte de peces.', d: 9 },
  E(['Energía fluye', 'Materia circula', 'Actúa sostenible']) ],
  { after: 2, q: 'La eutrofización se debe a…', o: ['falta de sal', 'exceso de nutrientes', 'el frío', 'los terremotos'], a: 1, why: 'Sobre todo nitratos.' })
];
})();
