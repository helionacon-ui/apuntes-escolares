/* Reels de Empresa y Diseño de Modelos de Negocio. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('e-t1-empresa', 1, 'La empresa', 'Empresa y formas jurídicas', [
  { t: 'title', kick: 'TEMA 1', text: 'La empresa', sub: 'Elementos, funciones y formas jurídicas', d: 6, say: 'Tema uno. Qué es una empresa y qué forma jurídica elegir.' },
  { t: 'formula', label: 'Valor añadido', f: 'VA = ventas − compras externas', note: 'Con él se pagan salarios, intereses, impuestos y beneficio.', d: 10 },
  { t: 'table', head: 'El empresario', rows: [['Knight', 'riesgo'], ['Schumpeter', 'innovación'], ['Galbraith', 'tecnoestructura', 'c4']], d: 11 },
  { t: 'steps', head: 'Formas jurídicas', items: ['Autónomo: resp. ilimitada', 'S. L.: desde 1 €', 'S. A.: 60 000 €', 'Cooperativa: un socio, un voto'], d: 13, try: 2, tryq: '¿Cuál es el capital mínimo de una S. A.?' },
  { t: 'end', items: ['Empresa = organización', 'Crea valor añadido', 'S. L.: la más habitual'], d: 7 } ],
  { after: 3, q: '¿Quién responde con todos sus bienes?', o: ['Autónomo', 'Socio de S. L.', 'Accionista', 'Cooperativista'], a: 0, why: 'Responsabilidad ilimitada.' }),
R('e-t2-entorno', 2, 'Entorno', 'Entorno, DAFO y estrategia', [
  { t: 'title', kick: 'TEMA 2', text: 'El entorno', sub: 'PESTEL, Porter y DAFO', d: 6, say: 'Tema dos. Lo que rodea a la empresa y cómo responder.' },
  { t: 'text', head: 'PESTEL', body: 'Político, económico, social, tecnológico, ecológico y legal: el entorno general.', d: 10 },
  { t: 'steps', head: 'Cinco fuerzas', items: ['Rivalidad', 'Nuevos competidores', 'Sustitutivos', 'Proveedores', 'Clientes'], d: 13, try: 2, tryq: '¿Qué reduce la amenaza de nuevos competidores?' },
  { t: 'table', head: 'DAFO', rows: [['Fortalezas', 'internas +'], ['Debilidades', 'internas −'], ['Oportunidades', 'externas +'], ['Amenazas', 'externas −', 'c4']], d: 12 },
  { t: 'end', items: ['Costes, diferenciación o enfoque', 'RSC: más allá de la ley', 'Ojo al greenwashing'], d: 7 } ],
  { after: 3, q: 'Una deuda alta en un DAFO es…', o: ['Debilidad', 'Amenaza', 'Oportunidad', 'Fortaleza'], a: 0, why: 'Interna y negativa.' }),
R('e-t3-crecimiento', 3, 'Crecimiento', 'Localización y crecimiento', [
  { t: 'title', kick: 'TEMA 3', text: 'Crecer', sub: 'Dónde, cuánto y cómo', d: 6, say: 'Tema tres. Localización, tamaño y crecimiento de la empresa.' },
  { t: 'text', head: 'Localización', body: 'Costes, mercado, mano de obra, infraestructuras y ayudas. Una decisión a largo plazo.', d: 10 },
  { t: 'table', head: 'Crecimiento', rows: [['Interno', 'con inversión propia'], ['Fusión', 'A + B = C'], ['Absorción', 'A + B = A'], ['Cooperación', 'joint venture, franquicia', 'c4']], d: 13 },
  { t: 'steps', head: 'Ansoff', items: ['Penetración', 'Desarrollo de mercados', 'Desarrollo de productos', 'Diversificación'], d: 12, try: 3, tryq: '¿Producto nuevo y mercado nuevo?' },
  { t: 'end', items: ['Vertical: proveedor o cliente', 'Horizontal: competidor', 'Pyme: menos de 250'], d: 7 } ],
  { after: 2, q: 'En una fusión pura…', o: ['Nace una empresa nueva', 'Sobrevive una', 'No desaparece ninguna', 'Se compra el 51 %'], a: 0, why: 'Las dos desaparecen.' }),
R('e-t4-innovacion', 4, 'Innovación', 'Innovar y validar', [
  { t: 'title', kick: 'TEMA 4', text: 'Innovación', sub: 'De la idea al cliente', d: 6, say: 'Tema cuatro. Cómo convertir una idea en un negocio validado.' },
  { t: 'table', head: 'Grados', rows: [['Incremental', 'mejora'], ['Radical', 'algo nuevo'], ['Disruptiva', 'cambia el mercado', 'c4']], d: 11 },
  { t: 'steps', head: 'Design thinking', items: ['Empatizar', 'Definir', 'Idear', 'Prototipar', 'Testear'], d: 12 },
  { t: 'steps', head: 'Lean Startup', items: ['Crear un PMV', 'Medir', 'Aprender', 'Pivotar o seguir'], d: 12, try: 3, tryq: '¿Qué es pivotar?' },
  { t: 'end', items: ['Innovar = llegar al mercado', 'PMV para aprender', 'Pitch de 30-60 s'], d: 7 } ],
  { after: 1, q: 'El streaming frente al videoclub fue una innovación…', o: ['disruptiva', 'incremental', 'de proceso', 'social'], a: 0, why: 'Cambió quién gana en el mercado.' }),
R('e-t5-canvas', 5, 'Canvas', 'El lienzo de nueve bloques', [
  { t: 'title', kick: 'TEMA 5', text: 'Modelo de negocio', sub: 'El lienzo Canvas', d: 6, say: 'Tema cinco. Cómo crea, entrega y captura valor una empresa.' },
  { t: 'steps', head: 'Lado del cliente', items: ['Segmentos', 'Propuesta de valor', 'Canales', 'Relaciones', 'Ingresos'], d: 13, try: 2, tryq: '¿Por dónde se empieza el lienzo?' },
  { t: 'steps', head: 'Lado de la eficiencia', items: ['Recursos clave', 'Actividades clave', 'Socios clave', 'Costes'], d: 12 },
  { t: 'table', head: 'Patrones', rows: [['Freemium', 'gratis + premium'], ['Suscripción', 'cuota'], ['Plataforma', 'dos lados'], ['Cebo y anzuelo', 'consumibles', 'c4']], d: 12 },
  { t: 'end', items: ['9 bloques', 'Coherencia entre ellos', 'Cada bloque es una hipótesis'], d: 7 } ],
  { after: 2, q: 'Un proveedor estratégico va en…', o: ['Socios clave', 'Recursos clave', 'Canales', 'Segmentos'], a: 0, why: 'Alianzas.' }),
R('e-t6-valor', 6, 'Propuesta de valor', 'Cliente y mercado', [
  { t: 'title', kick: 'TEMA 6', text: 'Propuesta de valor', sub: 'Encajar con el cliente', d: 6, say: 'Tema seis. Entender al cliente y medir el mercado.' },
  { t: 'table', head: 'Encaje', rows: [['Trabajos', 'productos'], ['Frustraciones', 'aliviadores'], ['Alegrías', 'creadores de alegrías', 'c4']], d: 12 },
  { t: 'formula', label: 'Cuota de mercado', f: 'cuota = mis ventas / ventas totales × 100', note: 'Mercado = clientes × frecuencia × precio.', d: 10 },
  { t: 'steps', head: 'Segmentar', items: ['Geográfico', 'Demográfico', 'Psicográfico', 'Conductual'], d: 12, try: 2, tryq: '¿Qué criterio es el estilo de vida?' },
  { t: 'end', items: ['Indiferenciada, diferenciada, concentrada', 'Fuentes primarias y secundarias', 'Validar con clientes'], d: 7 } ],
  { after: 2, q: 'Ventas de 50 000 € en un mercado de 1 000 000 €: cuota…', o: ['5 %', '50 %', '0,5 %', '20 %'], a: 0, why: '50 000 / 1 000 000 × 100.' }),
R('e-t7-marketing', 7, 'Marketing', 'Las cuatro P', [
  { t: 'title', kick: 'TEMA 7', text: 'Marketing', sub: 'Producto, precio, distribución, comunicación', d: 6, say: 'Tema siete. El marketing mix.' },
  { t: 'steps', head: 'Ciclo de vida', items: ['Introducción', 'Crecimiento', 'Madurez', 'Declive'], d: 12, try: 2, tryq: '¿En qué fase hay más competencia y ventas estables?' },
  { t: 'formula', label: 'Precio por coste', f: 'p = c · (1 + margen)', note: 'Margen sobre precio: p = c / (1 − margen).', d: 10 },
  { t: 'table', head: 'Estrategias de precio', rows: [['Descremado', 'alto y luego baja'], ['Penetración', 'bajo para ganar cuota'], ['Psicológico', '9,99 €', 'c4']], d: 12 },
  { t: 'end', items: ['Canal directo, corto o largo', 'Publicidad ≠ promoción', 'Coherencia del mix'], d: 7 } ],
  { after: 2, q: 'Coste 20 € y margen del 40 % sobre coste: precio…', o: ['28 €', '33,33 €', '24 €', '40 €'], a: 0, why: '20 × 1,40.' }),
R('e-t8-personas', 8, 'Personas', 'Organización y coste laboral', [
  { t: 'title', kick: 'TEMA 8', text: 'Organización', sub: 'Estructura y personas', d: 6, say: 'Tema ocho. Cómo se organiza una empresa y cuánto cuesta un trabajador.' },
  { t: 'steps', head: 'Funciones directivas', items: ['Planificar', 'Organizar', 'Dirigir', 'Controlar'], d: 11 },
  { t: 'table', head: 'Estructuras', rows: [['Lineal', 'jerarquía'], ['Funcional', 'especialistas'], ['Staff', 'asesora'], ['Matricial', 'dos jefes', 'c4']], d: 12 },
  { t: 'formula', label: 'Coste laboral', f: 'bruto + cotizaciones de la empresa', note: 'Neto = bruto − retenciones del trabajador.', d: 11, try: 1, tryq: '¿Se suma el IRPF al coste laboral?' },
  { t: 'end', items: ['Maslow: pirámide', 'Herzberg: higiénicos y motivadores', 'Contratos: indefinido, temporal, formativo'], d: 7 } ],
  { after: 3, q: 'Para Herzberg, el salario es…', o: ['higiénico', 'motivador', 'autorrealización', 'staff'], a: 0, why: 'Su falta desmotiva.' }),
R('e-t9-produccion', 9, 'Producción', 'Punto muerto y productividad', [
  { t: 'title', kick: 'TEMA 9', text: 'Producción', sub: 'Costes y punto muerto', d: 6, say: 'Tema nueve. Cuánto hay que vender para no perder dinero.' },
  { t: 'formula', label: 'Productividad', f: 'producción / factor', note: 'Variación = (nuevo − viejo) / viejo × 100.', d: 10 },
  { t: 'formula', label: 'Punto muerto', f: 'Q* = CF / (p − cv)', note: 'Heladería: 18 000 / 1,80 = 10 000 helados.', d: 11, try: 1, tryq: 'CF = 6 000, p = 5, cv = 2. ¿Q*?' },
  { t: 'table', head: 'Costes', rows: [['Fijos', 'alquiler, seguros'], ['Variables', 'materias primas'], ['Medio', 'CT / Q', 'c4']], d: 11 },
  { t: 'end', items: ['Beneficio = (p − cv)·Q − CF', 'Producir o comprar', 'Just in time'], d: 7 } ],
  { after: 2, q: 'CF = 6 000, p = 5, cv = 2. Q* =', o: ['2 000', '1 200', '3 000', '1 500'], a: 0, why: '6 000 / 3.' }),
R('e-t10-inversion', 10, 'Inversión', 'VAN, TIR y financiación', [
  { t: 'title', kick: 'TEMA 10', text: 'Inversión', sub: 'Elegir y financiar', d: 6, say: 'Tema diez. Cómo decidir si una inversión merece la pena.' },
  { t: 'formula', label: 'VAN', f: '−D + ∑ Qₜ / (1 + k)ᵗ', note: 'Si VAN > 0, la inversión crea valor.', d: 11 },
  { t: 'text', head: 'TIR y payback', body: 'TIR: el tipo que hace VAN = 0; se acepta si TIR > k. Payback: cuánto tardo en recuperar el desembolso.', d: 11, try: 1, tryq: '¿Qué método no tiene en cuenta el valor del dinero en el tiempo?' },
  { t: 'table', head: 'Financiación', rows: [['Propia interna', 'reservas, amortizaciones'], ['Propia externa', 'capital, subvenciones'], ['Ajena largo', 'préstamo, leasing'], ['Ajena corto', 'proveedores, factoring', 'c4']], d: 13 },
  { t: 'end', items: ['Actualiza cada flujo', 'Mayor VAN, mejor', 'Largo plazo para el ANC'], d: 7 } ],
  { after: 2, q: 'El payback es un método…', o: ['estático', 'dinámico', 'contable', 'fiscal'], a: 0, why: 'No actualiza los flujos.' }),
R('e-t11-patrimonio', 11, 'Patrimonio', 'Balance y resultados', [
  { t: 'title', kick: 'TEMA 11', text: 'Patrimonio', sub: 'Balance y cuenta de resultados', d: 6, say: 'Tema once. La foto y la película de la empresa.' },
  { t: 'formula', label: 'Ecuación', f: 'Activo = PN + Pasivo', note: 'PN = lo que tiene − lo que debe.', d: 10 },
  { t: 'table', head: 'Masas', rows: [['ANC', 'inmovilizado'], ['AC', 'existencias, realizable, disponible'], ['PN', 'capital, reservas'], ['Pasivo', 'deudas a largo y corto', 'c4']], d: 13, try: 1, tryq: '¿Dónde van los clientes?' },
  { t: 'steps', head: 'Cuenta de PyG', items: ['Ingresos − gastos = BAII', '− intereses = BAI', '− impuesto = BN'], d: 11 },
  { t: 'end', items: ['Amortización: gasto sin pago', 'Acumulada resta en el activo', 'Comprueba que cuadra'], d: 7 } ],
  { after: 2, q: 'Los clientes son…', o: ['realizable', 'disponible', 'pasivo corriente', 'existencias'], a: 0, why: 'Derechos de cobro a corto.' }),
R('e-t12-analisis', 12, 'Análisis', 'Ratios y rentabilidad', [
  { t: 'title', kick: 'TEMA 12', text: 'Análisis', sub: 'El chequeo de la empresa', d: 6, say: 'Tema doce. Ratios, fondo de maniobra y rentabilidad.' },
  { t: 'formula', label: 'Fondo de maniobra', f: 'FM = AC − PC', note: 'Positivo: puede pagar sus deudas a corto.', d: 10 },
  { t: 'table', head: 'Ratios', rows: [['Liquidez', 'AC / PC'], ['Tesorería', '(R + D) / PC'], ['Garantía', 'A / pasivo'], ['Endeudamiento', 'pasivo / total', 'c4']], d: 13 },
  { t: 'formula', label: 'Rentabilidades', f: 'RE = BAII / A · RF = BN / PN', note: 'Si RE > coste de la deuda, apalancamiento positivo.', d: 11, try: 1, tryq: '¿Qué beneficio usa la RE?' },
  { t: 'end', items: ['Calcula, interpreta, propone', 'FM < 0: desequilibrio', 'PN < 0: quiebra técnica'], d: 7 } ],
  { after: 3, q: 'La rentabilidad financiera es…', o: ['BN / PN', 'BAII / A', 'AC / PC', 'A / pasivo'], a: 0, why: 'Para los socios.' })
];
})();
