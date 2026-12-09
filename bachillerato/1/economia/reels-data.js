/* Reels de Economía (1.º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('eco1-t1-escasez', 1, 'Escasez', 'Elegir es renunciar', [
  { t: 'title', kick: 'TEMA 1', text: 'Escasez y elección', sub: 'El coste de oportunidad', d: 6, say: 'Tema uno. Por qué la economía empieza con la escasez.' },
  { t: 'text', head: 'Coste de oportunidad', body: 'El valor de la mejor alternativa a la que renuncias. No siempre son euros.', d: 9, try: 1, tryq: 'Trabajas 6 h a 8 € o vas a una excursión de 15 €: ¿coste de la excursión?' },
  { t: 'table', head: 'La frontera (FPP)', rows: [['Dentro', 'ineficiente'], ['Sobre', 'eficiente'], ['Fuera', 'inalcanzable', 'c4']], d: 10 },
  { t: 'text', head: 'Sistemas', body: 'Mercado, planificación o mixta: quién decide qué, cómo y para quién producir.', d: 9 },
  E(['Elegir es renunciar', 'FPP cóncava', 'Economías mixtas']) ],
  { after: 1, q: 'Coste de ir a una excursión de 15 € en vez de trabajar 6 h a 8 €…', o: ['15 €', '48 €', '63 €', '33 €'], a: 2, why: '48 + 15.' }),
R('eco1-t2-decisiones', 2, 'Decisiones', 'Tu cerebro y tu dinero', [
  { t: 'title', kick: 'TEMA 2', text: 'Cómo decidimos', sub: 'Margen, incentivos y sesgos', d: 6, say: 'Tema dos. Cómo tomamos decisiones económicas, y cómo nos equivocamos.' },
  { t: 'text', head: 'Pensar en el margen', body: '¿Y una más? Sigue mientras el beneficio extra supere al coste extra.', d: 9 },
  { t: 'table', head: 'Sesgos', rows: [['Anclaje', '«antes 120 €»'], ['Coste hundido', '«ya lo he pagado»'], ['Rebaño', '«lo hace todo el mundo»'], ['Presente', '«mañana ahorro»', 'c4']], d: 12, try: 1, tryq: '¿Debe influir una entrada ya pagada y no reembolsable?' },
  E(['Analiza el margen', 'Ignora lo ya gastado', 'Desconfía de las prisas']) ],
  { after: 2, q: 'Un coste hundido…', o: ['debe pesar mucho', 'no debe influir', 'se recupera', 'es un incentivo'], a: 1, why: 'Ya no se puede recuperar.' }),
R('eco1-t3-produccion', 3, 'Producción', 'Cuándo empieza a ganar una empresa', [
  { t: 'title', kick: 'TEMA 3', text: 'Producción y costes', sub: 'Productividad y umbral', d: 6, say: 'Tema tres. Producción, costes y beneficio.' },
  { t: 'table', head: 'Costes', rows: [['Fijos', 'alquiler, seguros'], ['Variables', 'materiales'], ['Medio', 'CT / q'], ['Marginal', 'una unidad más', 'c4']], d: 11 },
  { t: 'formula', label: 'Umbral de rentabilidad', f: 'q* = CF / (p − CVu)', note: '3000 / (2,80 − 0,80) = 1500 helados.', d: 10, try: 1, tryq: 'CF 2000 €, p 15 €, CVu 5 €: ¿umbral?' },
  E(['Productividad = producción / factor', 'Rendimientos decrecientes', 'Umbral con CV unitario']) ],
  { after: 2, q: 'CF 2000 €, p 15 €, CVu 5 €: umbral…', o: ['133', '200', '400', '100'], a: 1, why: '2000 / 10.' }),
R('eco1-t4-mercado', 4, 'Mercado', 'Oferta y demanda', [
  { t: 'title', kick: 'TEMA 4', text: 'El mercado', sub: 'Oferta, demanda y equilibrio', d: 6, say: 'Tema cuatro. Cómo se forman los precios.' },
  { t: 'formula', label: 'Equilibrio', f: 'Qd = Qo', note: '100 − 2p = −20 + 2p → p = 30, q = 40.', d: 10 },
  { t: 'text', head: 'Desplazar o moverse', body: 'Cambia el precio del bien: te mueves por la curva. Cambia otra cosa: la curva se desplaza.', d: 10, try: 1, tryq: '¿Qué provoca un precio máximo por debajo del equilibrio?' },
  { t: 'table', head: 'Intervención', rows: [['Precio máximo', 'escasez'], ['Precio mínimo', 'excedentes', 'c4']], d: 9 },
  E(['Iguala Qd y Qo', 'Demanda o oferta', 'Topes con efectos']) ],
  { after: 2, q: 'Un precio máximo por debajo del equilibrio provoca…', o: ['excedentes', 'escasez', 'nada', 'deflación'], a: 1, why: 'Exceso de demanda.' }),
R('eco1-t5-elasticidad', 5, 'Elasticidad', 'Sensibles al precio', [
  { t: 'title', kick: 'TEMA 5', text: 'Elasticidad', sub: 'Cuánto reaccionamos', d: 6, say: 'Tema cinco. La elasticidad.' },
  { t: 'formula', label: 'Elasticidad precio', f: 'E = %ΔQ / %Δp', note: '+20 % de precio y −25 % de cantidad: E = −1,25.', d: 10 },
  { t: 'table', head: 'Ingreso total', rows: [['Inelástica', 'subir precio → más ingreso'], ['Elástica', 'subir precio → menos ingreso', 'c4']], d: 10, try: 1, tryq: 'Sube el precio un 10 % y la cantidad baja un 4 %: ¿elástica?' },
  E(['Porcentajes siempre', '|E| frente a 1', 'Renta y cruzada']) ],
  { after: 2, q: '+10 % de precio, −4 % de cantidad: la demanda es…', o: ['elástica', 'inelástica', 'unitaria', 'infinita'], a: 1, why: '|E| = 0,4.' }),
R('eco1-t6-fallos', 6, 'Fallos del mercado', 'Cuando el mercado falla', [
  { t: 'title', kick: 'TEMA 6', text: 'Competencia y fallos', sub: 'Monopolio y externalidades', d: 6, say: 'Tema seis. Competencia y fallos del mercado.' },
  { t: 'table', head: 'Estructuras', rows: [['Competencia perfecta', 'muchas, igual'], ['Monopolística', 'muchas, distintas'], ['Oligopolio', 'pocas'], ['Monopolio', 'una', 'c4']], d: 12 },
  { t: 'text', head: 'Externalidad', body: 'Efecto sobre terceros sin precio. Si es negativa, se produce de más: un impuesto lo corrige.', d: 10, try: 1, tryq: '¿El alumbrado de una calle es excluible?' },
  E(['Cuenta empresas', 'Quien contamina paga', 'No excluible, no rival']) ],
  { after: 2, q: 'El alumbrado de una calle es…', o: ['bien privado', 'bien público', 'monopolio', 'externalidad'], a: 1, why: 'No excluible y no rival.' }),
R('eco1-t7-pib', 7, 'PIB', 'Medir una economía', [
  { t: 'title', kick: 'TEMA 7', text: 'El PIB', sub: 'Producción, renta y crecimiento', d: 6, say: 'Tema siete. El producto interior bruto.' },
  { t: 'formula', label: 'Por el gasto', f: 'PIB = C + I + G + X − M', note: 'Solo bienes y servicios finales.', d: 10 },
  { t: 'formula', label: 'Real', f: 'PIB real = nominal / deflactor × 100', note: '+8 % nominal con +4 % de precios ≈ +3,85 % real.', d: 10, try: 1, tryq: '¿Por qué no se suma la harina al pan?' },
  { t: 'text', head: 'Más que PIB', body: 'El IDH suma salud y educación a la renta.', d: 8 },
  E(['Finales o valor añadido', 'Crecimiento real', 'Per cápita para comparar']) ],
  { after: 2, q: 'No se suma la harina al pan porque…', o: ['se importa', 'se contaría dos veces', 'no vale nada', 'es un servicio'], a: 1, why: 'Es un bien intermedio.' }),
R('eco1-t8-trabajo', 8, 'Trabajo', 'Contar el paro', [
  { t: 'title', kick: 'TEMA 8', text: 'Mercado de trabajo', sub: 'Empleo y paro', d: 6, say: 'Tema ocho. Cómo se mide el empleo y el paro.' },
  { t: 'table', head: 'Población de 16 o más', rows: [['Ocupados', 'trabajan'], ['Parados', 'buscan y están disponibles'], ['Inactivos', 'ni trabajan ni buscan', 'c4']], d: 11 },
  { t: 'formula', label: 'Tasa de paro', f: 'parados / activos × 100', note: '8000 / 60 000 = 13,3 %.', d: 10, try: 1, tryq: 'Un estudiante que no busca empleo, ¿es parado?' },
  E(['Activos = ocupados + parados', 'Desanimados = inactivos', 'Formación protege']) ],
  { after: 2, q: 'Un estudiante que no busca empleo es…', o: ['parado', 'ocupado', 'inactivo', 'activo'], a: 2, why: 'Ni trabaja ni busca.' }),
R('eco1-t9-dinero', 9, 'Dinero', 'Por qué suben los precios', [
  { t: 'title', kick: 'TEMA 9', text: 'Dinero e inflación', sub: 'Y el Banco Central Europeo', d: 6, say: 'Tema nueve. El dinero, la inflación y el BCE.' },
  { t: 'table', head: 'Funciones del dinero', rows: [['Medio de cambio', 'pagar'], ['Unidad de cuenta', 'comparar'], ['Depósito de valor', 'guardar', 'c4']], d: 10 },
  { t: 'formula', label: 'Interés real', f: 'r ≈ nominal − inflación', note: '2,5 % − 3,5 % = −1 %: pierdes poder de compra.', d: 10, try: 1, tryq: 'Si el BCE sube los tipos, ¿qué pasa con la inflación?' },
  E(['IPC mide la inflación', 'Objetivo BCE: 2 %', 'Potencias para varios años']) ],
  { after: 2, q: 'Si el BCE sube los tipos, la inflación tiende a…', o: ['subir', 'bajar', 'no cambiar', 'desaparecer'], a: 1, why: 'Se gasta menos.' }),
R('eco1-t10-fiscal', 10, 'Sector público', 'Impuestos y gasto', [
  { t: 'title', kick: 'TEMA 10', text: 'Sector público', sub: 'Impuestos y política fiscal', d: 6, say: 'Tema diez. El sector público y la política fiscal.' },
  { t: 'table', head: 'Impuestos', rows: [['Directos', 'IRPF, sociedades'], ['Indirectos', 'IVA 21, 10, 4 %'], ['Progresivo', 'más renta, más porcentaje', 'c4']], d: 11 },
  { t: 'text', head: 'Tramos', body: 'Cada tipo se aplica solo a la parte de la renta de su tramo. Tipo medio < marginal.', d: 10, try: 1, tryq: '¿Bajar impuestos en una recesión es política expansiva o restrictiva?' },
  E(['Calcula por tramos', 'Déficit ≠ deuda', 'Expansiva en recesión']) ],
  { after: 2, q: 'Bajar impuestos en una recesión es política…', o: ['restrictiva', 'expansiva', 'monetaria', 'neutral'], a: 1, why: 'Estimula la demanda.' }),
R('eco1-t11-global', 11, 'Economía abierta', 'Por qué comerciamos', [
  { t: 'title', kick: 'TEMA 11', text: 'Comercio y globalización', sub: 'Y los grandes retos', d: 6, say: 'Tema once. Comercio internacional, globalización y retos.' },
  { t: 'text', head: 'Ventaja comparativa', body: 'Especialízate en lo que te cuesta menos en términos de lo que dejas de hacer.', d: 10 },
  { t: 'text', head: 'Tipo de cambio', body: 'Euro fuerte: exportar es más difícil y viajar fuera, más barato.', d: 9, try: 1, tryq: '¿El turismo extranjero es exportación o importación?' },
  { t: 'table', head: 'Retos', rows: [['Desigualdad', 'índice de Gini'], ['Sostenibilidad', 'economía circular'], ['Murcia', 'agua, Mar Menor, renovables', 'c4']], d: 11 },
  E(['Coste de oportunidad', 'Turismo = exportación', 'Crecer sin agotar']) ],
  { after: 3, q: 'Un turista extranjero en La Manga es, para España,…', o: ['importación', 'exportación de servicios', 'inversión', 'no cuenta'], a: 1, why: 'Entra dinero del exterior.' }),
R('eco1-t12-finanzas', 12, 'Finanzas personales', 'Tu dinero, tus reglas', [
  { t: 'title', kick: 'TEMA 12', text: 'Finanzas personales', sub: 'Ahorro, interés y deuda', d: 6, say: 'Tema doce. Cómo gestionar tu propio dinero.' },
  { t: 'formula', label: 'Interés compuesto', f: 'Cₙ = C · (1 + i)ⁿ', note: '1000 € al 5 % durante 30 años ≈ 4322 €.', d: 10 },
  { t: 'text', head: 'Regla del 72', body: 'El capital se duplica en unos 72 / interés años.', d: 8, try: 1, tryq: 'Al 6 %, ¿en cuántos años se duplica?' },
  { t: 'text', head: 'Ojo', body: 'Compara préstamos por la TAE. Huye de ganancias «garantizadas» altas.', d: 9 },
  E(['Presupuesto 50/30/20', 'Empieza pronto', 'Si suena demasiado bien…']) ],
  { after: 2, q: 'Al 6 %, el capital se duplica en unos…', o: ['6 años', '12 años', '20 años', '72 años'], a: 1, why: '72 / 6.' })
];
})();
