/* Reels de Economía y Emprendimiento (4.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('ee4-t1-emprender', 1, 'Emprender', 'De un problema a una idea', [
  { t: 'title', kick: 'TEMA 1', text: 'La persona emprendedora', sub: 'y la creatividad', d: 6, say: 'Tema uno. Emprender y crear.' },
  { t: 'text', head: 'Emprender', body: 'Detectar una necesidad y organizar recursos para resolverla.', d: 8 },
  { t: 'table', head: 'Competencias', rows: [['Iniciativa', 'actuar'], ['Creatividad', 'idear', 'c5'], ['Resiliencia', 'aprender del error', 'c4']], d: 10, try: 1, tryq: '¿Qué es intraemprender?' },
  { t: 'text', head: 'SCAMPER', body: 'Sustituir, combinar, adaptar, modificar, otro uso, eliminar, reordenar.', d: 9 },
  E(['Problema real', 'Muchas ideas', 'Pregunta a clientes']) ],
  { after: 2, q: 'Intraemprender es…', o: ['emprender en otro país', 'innovar dentro de una organización', 'cerrar una empresa', 'montar una ONG'], a: 1, why: 'Como empleado.' }),
R('ee4-t2-escasez', 2, 'Escasez', 'Elegir es renunciar', [
  { t: 'title', kick: 'TEMA 2', text: 'Escasez y elección', sub: 'agentes económicos', d: 6, say: 'Tema dos. Elegir con recursos escasos.' },
  { t: 'text', head: 'Coste de oportunidad', body: 'Lo mejor a lo que renuncias al elegir.', d: 8, try: 1, tryq: '¿Dónde están los puntos eficientes de la frontera?' },
  { t: 'table', head: 'Agentes', rows: [['Familias', 'trabajan y consumen'], ['Empresas', 'producen', 'c4'], ['Sector público', 'impuestos y servicios', 'c5']], d: 10 },
  { t: 'text', head: 'Agua', body: 'En el Campo de Cartagena el agua es un recurso escaso que obliga a elegir.', d: 8 },
  E(['Escasez', 'Coste de oportunidad', 'Flujo circular']) ],
  { after: 1, q: 'Los puntos eficientes están…', o: ['dentro de la frontera', 'sobre la frontera', 'fuera de la frontera', 'en el origen'], a: 1, why: 'Usan todos los recursos.' }),
R('ee4-t3-mercado', 3, 'Mercado', 'Cómo se forman los precios', [
  { t: 'title', kick: 'TEMA 3', text: 'El mercado', sub: 'oferta y demanda', d: 6, say: 'Tema tres. Oferta, demanda y precios.' },
  { t: 'table', head: 'Si sube el precio', rows: [['Demanda', 'baja', 'c2'], ['Oferta', 'sube', 'c4']], d: 9 },
  { t: 'text', head: 'Equilibrio', body: 'El precio donde coinciden lo que se quiere comprar y vender.', d: 8, try: 1, tryq: '¿Qué pasa con el precio si hay una helada?' },
  { t: 'text', head: 'Helada', body: 'Menos limones: la oferta baja y el precio sube.', d: 8 },
  E(['Movimiento o desplazamiento', 'Equilibrio', 'Competencia']) ],
  { after: 2, q: 'Si baja la oferta, el precio…', o: ['baja', 'sube', 'no cambia', 'desaparece'], a: 1, why: 'Hay menos producto.' }),
R('ee4-t4-empresa', 4, 'Empresa', 'Funciones y formas', [
  { t: 'title', kick: 'TEMA 4', text: 'La empresa', sub: 'funciones y formas jurídicas', d: 6, say: 'Tema cuatro. La empresa.' },
  { t: 'table', head: 'Sectores', rows: [['Primario', 'huerta, pesca'], ['Secundario', 'conserveras', 'c4'], ['Terciario', 'turismo', 'c2']], d: 10 },
  { t: 'text', head: 'Responsabilidad', body: 'El autónomo responde con su patrimonio; en la SL, solo con lo aportado.', d: 9, try: 1, tryq: '¿Cuántos votos tiene cada socio de una cooperativa?' },
  { t: 'text', head: 'Cooperativas', body: 'Muy comunes en el campo murciano: un socio, un voto.', d: 7 },
  E(['Cinco áreas', 'Tres sectores', 'Elige la forma']) ],
  { after: 2, q: 'En una cooperativa cada socio tiene…', o: ['votos según el capital', 'un voto', 'ningún voto', 'dos votos'], a: 1, why: 'Gestión democrática.' }),
R('ee4-t5-empleo', 5, 'PIB y empleo', 'Medir la economía', [
  { t: 'title', kick: 'TEMA 5', text: 'PIB y empleo', sub: 'medir la economía', d: 6, say: 'Tema cinco. Producción y empleo.' },
  { t: 'text', head: 'PIB', body: 'El valor de lo producido en un año.', d: 7 },
  { t: 'table', head: 'Población', rows: [['Ocupados', 'trabajan'], ['Parados', 'buscan', 'c4'], ['Inactivos', 'no buscan']], d: 10, try: 1, tryq: '¿Un estudiante que no busca trabajo es parado?' },
  { t: 'text', head: 'Tasa de paro', body: 'Parados entre activos, por cien.', d: 7 },
  E(['PIB per cápita', 'Crecer no es desarrollarse', 'EPA']) ],
  { after: 2, q: 'Un estudiante que no busca trabajo es…', o: ['parado', 'inactivo', 'ocupado', 'activo'], a: 1, why: 'No está en el mercado laboral.' }),
R('ee4-t6-dinero', 6, 'Dinero', 'Lo que vale tu dinero', [
  { t: 'title', kick: 'TEMA 6', text: 'Dinero e inflación', sub: 'bancos y BCE', d: 6, say: 'Tema seis. El dinero y la inflación.' },
  { t: 'table', head: 'Funciones', rows: [['Pagar', 'medio de pago'], ['Contar', 'unidad de cuenta', 'c2'], ['Guardar', 'depósito de valor']], d: 9 },
  { t: 'text', head: 'Inflación', body: 'Si los precios suben, con el mismo dinero compras menos.', d: 8, try: 1, tryq: '¿Ganas si el banco te da un 1 % y la inflación es del 3 %?' },
  { t: 'text', head: 'BCE', body: 'Busca una inflación cercana al 2 %.', d: 7 },
  E(['IPC', 'Interés real', 'Poder adquisitivo']) ],
  { after: 2, q: 'Con un 1 % de interés y un 3 % de inflación…', o: ['ganas un 4 %', 'pierdes un 2 %', 'no cambia nada', 'ganas un 2 %'], a: 1, why: 'Interés real ≈ 1 − 3.' }),
R('ee4-t7-impuestos', 7, 'Impuestos', 'Lo que pagamos entre todos', [
  { t: 'title', kick: 'TEMA 7', text: 'El sector público', sub: 'impuestos y servicios', d: 6, say: 'Tema siete. Impuestos y servicios públicos.' },
  { t: 'table', head: 'Impuestos', rows: [['Directos', 'IRPF'], ['Indirectos', 'IVA', 'c2']], d: 9, try: 1, tryq: '¿Cuánto cuesta con IVA algo de 40 euros?' },
  { t: 'text', head: 'Progresivo', body: 'Quien más gana paga un porcentaje mayor.', d: 7 },
  { t: 'text', head: 'Bienestar', body: 'Sanidad, educación, pensiones y desempleo.', d: 7 },
  E(['IVA × 1,21', 'Tasas y cotizaciones', 'Fraude: perdemos todos']) ],
  { after: 1, q: '40 € más un IVA del 21 % son…', o: ['42,10 €', '48,40 €', '61 €', '40,21 €'], a: 1, why: '40 · 1,21.' }),
R('ee4-t8-presupuesto', 8, 'Presupuesto', 'Controla tu dinero', [
  { t: 'title', kick: 'TEMA 8', text: 'Presupuesto y ahorro', sub: 'finanzas personales', d: 6, say: 'Tema ocho. Tu presupuesto.' },
  { t: 'table', head: '50/30/20', rows: [['50 %', 'necesidades', 'c2'], ['30 %', 'caprichos', 'c5'], ['20 %', 'ahorro', 'c6']], d: 9 },
  { t: 'text', head: 'Pequeños gastos', body: 'Dos euros al día son más de setecientos al año.', d: 8, try: 1, tryq: '¿Cuánto ahorrar al mes para 240 euros en 8 meses?' },
  { t: 'text', head: 'Objetivo', body: 'Cuánto, para qué y cuándo.', d: 6 },
  E(['Apunta todo', 'Ahorra primero', 'Fondo de emergencia']) ],
  { after: 2, q: '240 € en 8 meses son al mes…', o: ['20 €', '30 €', '40 €', '24 €'], a: 1, why: '240 entre 8.' }),
R('ee4-t9-finanzas', 9, 'Finanzas', 'Interés, deuda y engaños', [
  { t: 'title', kick: 'TEMA 9', text: 'Productos financieros', sub: 'deuda y fraude', d: 6, say: 'Tema nueve. Productos financieros.' },
  { t: 'text', head: 'Compuesto', body: 'Los intereses generan nuevos intereses.', d: 7 },
  { t: 'table', head: 'Elige dos', rows: [['Rentabilidad', 'ganar'], ['Riesgo', 'poder perder', 'c4'], ['Liquidez', 'disponer']], d: 9, try: 1, tryq: '¿Qué indicador compara préstamos?' },
  { t: 'text', head: 'Fraude', body: 'Tu banco nunca te pedirá claves por mensaje.', d: 8 },
  E(['TAE', 'Seguros', 'Desconfía del dinero fácil']) ],
  { after: 2, q: 'Para comparar préstamos se usa…', o: ['el IPC', 'la TAE', 'el PIB', 'el IVA'], a: 1, why: 'Incluye intereses y comisiones.' }),
R('ee4-t10-lienzo', 10, 'Modelo de negocio', 'Todo en una página', [
  { t: 'title', kick: 'TEMA 10', text: 'Modelo de negocio', sub: 'el lienzo', d: 6, say: 'Tema diez. El modelo de negocio.' },
  { t: 'text', head: 'Cliente', body: 'Empieza por una persona concreta y su problema.', d: 8 },
  { t: 'table', head: 'Bloques clave', rows: [['Propuesta de valor', 'por qué tú'], ['Canales', 'cómo llegas', 'c2'], ['Ingresos', 'por qué pagan', 'c6']], d: 10, try: 1, tryq: '¿La competencia es fortaleza o amenaza?' },
  { t: 'text', head: 'DAFO', body: 'Lo interno y lo externo del proyecto.', d: 7 },
  E(['Nueve bloques', 'Cliente concreto', 'El lienzo cambia']) ],
  { after: 2, q: 'En un DAFO, la competencia es…', o: ['una fortaleza', 'una amenaza', 'una debilidad', 'una oportunidad'], a: 1, why: 'Externa y negativa.' }),
R('ee4-t11-plan', 11, 'Plan económico', 'Hacer números', [
  { t: 'title', kick: 'TEMA 11', text: 'El plan económico', sub: 'costes y financiación', d: 6, say: 'Tema once. Los números del proyecto.' },
  { t: 'table', head: 'Costes', rows: [['Fijos', 'alquiler, seguro'], ['Variables', 'materiales', 'c4']], d: 9 },
  { t: 'text', head: 'Umbral', body: 'Costes fijos entre el margen de cada unidad.', d: 8, try: 1, tryq: '¿Umbral con 600 € fijos y 12 € de margen?' },
  { t: 'text', head: 'Financiación', body: 'Ahorros, préstamos, subvenciones o micromecenazgo.', d: 8 },
  E(['Beneficio', 'Umbral', 'Propia y ajena']) ],
  { after: 2, q: '600 € fijos y 12 € de margen: umbral de…', o: ['12 unidades', '50 unidades', '600 unidades', '7 200 unidades'], a: 1, why: '600 entre 12.' }),
R('ee4-t12-pitch', 12, 'Validar', 'Probar, cuidar y contar', [
  { t: 'title', kick: 'TEMA 12', text: 'Prototipo y pitch', sub: 'emprender sostenible', d: 6, say: 'Tema doce. Probar, cuidar y contar.' },
  { t: 'text', head: 'Prototipo', body: 'La versión más sencilla que te permite aprender.', d: 8 },
  { t: 'table', head: 'Ciclo', rows: [['Construir', 'prototipo'], ['Medir', 'con clientes', 'c2'], ['Aprender', 'mejorar', 'c6']], d: 9, try: 1, tryq: '¿Qué es una externalidad negativa?' },
  { t: 'text', head: 'Impacto', body: 'Piensa en los ODS y en los efectos sobre otros.', d: 7 },
  E(['Prueba barato', 'Impacto positivo', 'Pitch breve']) ],
  { after: 2, q: 'Un vertido que perjudica a vecinos es…', o: ['una externalidad positiva', 'una externalidad negativa', 'un impuesto', 'un ingreso'], a: 1, why: 'Daña a terceros sin pagar por ello.' })
];
})();
