from ej import *

E = {
    1: [
        rel('Responsabilidad de los socios.', [('empresario individual (autónomo)', 'ilimitada'), ('comunidad de bienes', 'ilimitada'), ('sociedad limitada', 'limitada al capital aportado'), ('sociedad anónima', 'limitada al capital aportado')], ['En las sociedades de capital se responde con lo aportado.'], ['Autónomo y comunidad de bienes: ilimitada; S. L. y S. A.: limitada.']),
        num('Ventas de 500 000 € y compras externas de 300 000 €. Valor añadido (€).', 200000, ['Ventas − compras externas.'], ['500 000 − 300 000 = 200 000 €.'], u='€'),
        rel('Une cada teoría del empresario.', [('Knight', 'asume el riesgo'), ('Schumpeter', 'innovador'), ('Galbraith', 'tecnoestructura')], ['Schumpeter: destrucción creativa.'], ['Knight riesgo, Schumpeter innovación, Galbraith tecnoestructura.']),
    ],
    2: [
        rel('¿Interno o externo en el DAFO?', [('fortalezas', 'interno'), ('debilidades', 'interno'), ('oportunidades', 'externo'), ('amenazas', 'externo')], ['F y D dependen de la empresa.'], ['F y D internas; O y A externas.']),
        rel('Estrategia competitiva de Porter.', [('vender lo más barato del sector', 'liderazgo en costes'), ('producto único por el que se paga más', 'diferenciación'), ('centrarse en un nicho concreto', 'enfoque')], ['Tres estrategias genéricas.'], ['Costes, diferenciación y enfoque.']),
        num('¿Cuántos factores analiza el PESTEL?', 6, ['Político, económico, social, tecnológico…'], ['6 (+ ecológico y legal).']),
    ],
    3: [
        rel('Dirección de crecimiento (Ansoff).', [('vender más del mismo producto en el mismo mercado', 'penetración'), ('llevar el producto a otro país', 'desarrollo de mercados'), ('lanzar un producto nuevo a los clientes actuales', 'desarrollo de productos'), ('producto nuevo en mercado nuevo', 'diversificación')], ['Matriz producto-mercado.'], ['Penetración, desarrollo de mercados, de productos y diversificación.']),
        num('Límite de trabajadores de una pyme según la UE (menos de…).', 250, ['Mediana empresa.'], ['Menos de 250.']),
        opc('Comprar otra empresa es crecimiento…', ['externo', 'interno', 'vertical siempre'], 0, ['No se invierte dentro.'], ['Externo (adquisición).']),
    ],
    4: [
        rel('Grado de innovación.', [('una versión mejorada del móvil', 'incremental'), ('el primer automóvil', 'radical'), ('el streaming frente al videoclub', 'disruptiva')], ['Disruptiva: cambia las reglas.'], ['Incremental, radical y disruptiva.']),
        orden('Ordena las fases del design thinking.', ['Empatizar', 'Definir', 'Idear', 'Prototipar', 'Testear'], ['El usuario en el centro.'], ['Empatizar → definir → idear → prototipar → testear.']),
        opc('En Lean Startup, el PMV sirve para…', ['aprender del cliente con el mínimo esfuerzo', 'vender el producto final', 'pedir un préstamo'], 0, ['Construir, medir, aprender.'], ['Validar hipótesis con clientes reales.']),
    ],
    5: [
        num('¿Cuántos bloques tiene el lienzo Canvas?', 9, ['Osterwalder.'], ['9.']),
        rel('Patrón de modelo de negocio.', [('versión básica gratis y premium de pago', 'freemium'), ('cuota mensual', 'suscripción'), ('impresora barata y tinta cara', 'cebo y anzuelo'), ('conecta compradores y vendedores', 'plataforma de dos lados')], ['Cebo y anzuelo: el negocio está en el recambio.'], ['Freemium, suscripción, cebo y anzuelo, plataforma.']),
        opc('El Canvas se empieza a rellenar por…', ['segmentos de clientes y propuesta de valor', 'estructura de costes', 'socios clave'], 0, ['Lado derecho, el cliente.'], ['Segmentos y propuesta de valor.']),
    ],
    6: [
        num('Una empresa vende 2 M€ en un mercado de 10 M€. Cuota de mercado (%).', 20, ['Ventas propias / totales.'], ['2/10 = 20 %.'], u='%'),
        rel('Estrategia de segmentación.', [('la misma oferta para todos', 'indiferenciada'), ('una oferta para cada segmento', 'diferenciada'), ('un solo segmento', 'concentrada')], ['Concentrada: nicho.'], ['Indiferenciada, diferenciada y concentrada.']),
        rel('¿Fuente primaria o secundaria?', [('encuesta propia', 'primaria'), ('datos del INE', 'secundaria'), ('entrevistas a clientes', 'primaria'), ('informe sectorial publicado', 'secundaria')], ['Primaria: la generas tú.'], ['Encuesta y entrevistas primarias; INE e informes secundarias.']),
    ],
    7: [
        orden('Ordena el ciclo de vida del producto.', ['Introducción', 'Crecimiento', 'Madurez', 'Declive'], ['Las ventas se estancan en la madurez.'], ['Introducción → crecimiento → madurez → declive.']),
        num('Coste unitario de 40 € y margen del 50 % sobre el coste. Precio (€).', 60, ['Coste + margen.'], ['40 · 1,5 = 60 €.'], u='€'),
        rel('Estrategia de precio.', [('precio alto al lanzar un móvil innovador', 'descremado'), ('precio bajo para entrar rápido', 'penetración'), ('9,99 € en lugar de 10 €', 'psicológico')], ['Descremado: «la crema» de clientes.'], ['Descremado, penetración y psicológico.']),
    ],
    8: [
        orden('Ordena la pirámide de Maslow de la base a la cima.', ['Fisiológicas', 'Seguridad', 'Afiliación', 'Reconocimiento', 'Autorrealización'], ['La base: comer, dormir.'], ['Fisiológicas → seguridad → afiliación → reconocimiento → autorrealización.']),
        num('Salario bruto de 2 000 € y cotizaciones de la empresa del 30 %. Coste laboral (€).', 2600, ['Bruto + cotizaciones empresa.'], ['2 000 · 1,3 = 2 600 €.'], u='€'),
        rel('Herzberg: ¿higiénico o motivador?', [('salario', 'higiénico'), ('condiciones del puesto', 'higiénico'), ('reconocimiento', 'motivador'), ('responsabilidad', 'motivador')], ['Los higiénicos evitan la insatisfacción.'], ['Salario y condiciones higiénicos; reconocimiento y responsabilidad motivadores.']),
    ],
    9: [
        num('1 200 unidades con 300 horas de trabajo. Productividad (u/h).', 4, ['Producción / horas.'], ['4 u/h.'], u='u/h'),
        num('CF = 20 000 €, p = 25 €, cv = 15 €. Umbral de rentabilidad (unidades).', 2000, ['Q* = CF/(p − cv).'], ['20 000 / 10 = 2 000.']),
        num('Con esos datos, beneficio si vende 3 000 unidades (€).', 10000, ['(p − cv)·Q − CF.'], ['10 · 3 000 − 20 000 = 10 000 €.'], u='€'),
    ],
    10: [
        num('D = 1 000 €, flujos de 600 € en los años 1 y 2, k = 10 %. VAN (€, 2 decimales).', 41.32, ['Descuenta cada flujo.'], ['600/1,1 = 545,45.', '600/1,1² = 495,87.', '−1 000 + 545,45 + 495,87 = 41,32 €.'], tol=0.05, u='€'),
        num('D = 1 000 €, flujos de 300, 400 y 500 €. Plazo de recuperación (años, 1 decimal).', 2.6, ['Suma flujos hasta llegar a 1 000.'], ['Tras 2 años: 700.', 'Faltan 300 de 500: 0,6 años.', '2,6 años.'], tol=0.05, u='años'),
        opc('Una inversión se acepta por el criterio TIR si…', ['TIR > coste del dinero (k)', 'TIR < k', 'TIR = 0'], 0, ['Rinde más de lo que cuesta.'], ['TIR > k.']),
    ],
    11: [
        num('Activo de 500 000 € y pasivo exigible de 200 000 €. Patrimonio neto (€).', 300000, ['Activo = PN + pasivo.'], ['500 000 − 200 000 = 300 000 €.'], u='€'),
        num('Máquina de 10 000 €, sin valor residual, vida útil 5 años. Amortización lineal anual (€).', 2000, ['Valor / años.'], ['2 000 €/año.'], u='€'),
        rel('Clasifica en el balance.', [('maquinaria', 'activo no corriente'), ('existencias', 'activo corriente'), ('capital social', 'patrimonio neto'), ('préstamo a 5 años', 'pasivo no corriente')], ['Más o menos de un año.'], ['Maquinaria ANC; existencias AC; capital PN; préstamo PNC.']),
    ],
    12: [
        num('AC = 300 000 €, PC = 200 000 €. Fondo de maniobra (€).', 100000, ['AC − PC.'], ['100 000 €.'], u='€'),
        num('Con esos datos, ratio de liquidez.', 1.5, ['AC / PC.'], ['1,5.'], tol=0.001),
        num('BAII = 50 000 €, activo = 500 000 €. Rentabilidad económica (%).', 10, ['BAII / activo · 100.'], ['10 %.'], u='%'),
    ],
}
