from ej import *

E = {
    1: [
        rel('Une cada tipo de emprendimiento.', [('montar tu propia tienda online', 'por cuenta propia'), ('proponer un proyecto nuevo dentro de tu empresa', 'intraemprendimiento'), ('crear una asociación que recoge alimentos', 'social')], ['Intra = dentro.'], ['Propia: tu negocio.', 'Intra: dentro de una empresa.', 'Social: resolver un problema social.']),
        rel('Une cada letra de SCAMPER.', [('S', 'Sustituir'), ('C', 'Combinar'), ('A', 'Adaptar'), ('E', 'Eliminar')], ['SCAMPER: sustituir, combinar, adaptar, modificar, proponer otros usos, eliminar, reordenar.'], ['S sustituir, C combinar, A adaptar, E eliminar.']),
        opc('La resiliencia es…', ['recuperarse de los fracasos y seguir', 'no equivocarse nunca', 'trabajar solo'], 0, ['Importante al emprender.'], ['Capacidad de recuperarse.']),
    ],
    2: [
        opc('Eliges ir al cine en vez de ir a un concierto (tu segunda opción). El coste de oportunidad es…', ['el concierto', 'la entrada del cine', 'nada'], 0, ['Lo mejor a lo que renuncias.'], ['El concierto, la mejor alternativa sacrificada.']),
        rel('Une cada factor productivo.', [('una parcela de cultivo', 'tierra'), ('el trabajo de una enfermera', 'trabajo'), ('una máquina de una fábrica', 'capital')], ['Capital: bienes para producir otros.'], ['Tierra, trabajo y capital.']),
        rel('Une cada agente con lo que aporta en el flujo circular.', [('familias', 'factores productivos'), ('empresas', 'bienes y servicios'), ('sector público', 'servicios públicos')], ['Las familias ofrecen su trabajo.'], ['Familias: factores.', 'Empresas: bienes.', 'Sector público: servicios.']),
    ],
    3: [
        opc('Si sube el precio de un producto, la cantidad demandada…', ['baja', 'sube', 'no cambia'], 0, ['Ley de la demanda.'], ['A más precio, menos demanda.']),
        opc('Si una moda hace que todos quieran unas zapatillas, la curva de demanda…', ['se desplaza a la derecha', 'se desplaza a la izquierda', 'no se mueve'], 0, ['Cambia un factor distinto del precio (los gustos).'], ['Aumenta la demanda a cualquier precio: desplazamiento a la derecha.']),
        num('Demanda: Q = 100 − 2P. Oferta: Q = 20 + 2P. ¿Precio de equilibrio?', 20, ['Iguala oferta y demanda.'], ['100 − 2P = 20 + 2P → 80 = 4P → P = 20.'], u='€'),
    ],
    4: [
        rel('Une cada empresa con su sector.', [('una granja de pollos', 'primario'), ('una fábrica de conservas', 'secundario'), ('un hotel', 'terciario')], ['Primario: obtiene de la naturaleza.'], ['Granja: primario.', 'Fábrica: secundario.', 'Hotel: terciario.']),
        opc('En una sociedad limitada (SL), los socios responden de las deudas…', ['solo con lo que aportaron', 'con todo su patrimonio personal', 'nunca'], 0, ['Limitada.'], ['Responsabilidad limitada al capital aportado.']),
        opc('Un autónomo tiene responsabilidad…', ['ilimitada', 'limitada', 'nula'], 0, ['Responde con sus bienes.'], ['Ilimitada: responde con su patrimonio personal.']),
    ],
    5: [
        num('En un país hay <b>20 millones de activos</b> y <b>2 millones de parados</b>. ¿Tasa de paro?', 10, ['parados / activos · 100.'], ['2 / 20 · 100 = 10 %.'], u='%'),
        num('Un país tiene un PIB de <b>1 200 000 millones de €</b> y <b>48 millones</b> de habitantes. ¿PIB per cápita en €?', 25000, ['PIB / población.'], ['1 200 000 / 48 = 25 000 €.'], u='€'),
        opc('¿Qué NO mide el PIB?', ['el trabajo doméstico no pagado', 'la producción de coches', 'los servicios de los bancos'], 0, ['Solo bienes y servicios de mercado.'], ['No incluye el trabajo doméstico ni el voluntariado.']),
    ],
    6: [
        rel('Une cada función del dinero.', [('pagar el pan', 'medio de pago'), ('decir que algo vale 3 €', 'unidad de cuenta'), ('guardar dinero para el verano', 'depósito de valor')], ['Tres funciones.'], ['Medio de pago, unidad de cuenta y depósito de valor.']),
        num('Una cesta costaba <b>200 €</b> y un año después <b>206 €</b>. ¿Inflación?', 3, ['(nuevo − viejo) / viejo · 100.'], ['6 / 200 · 100 = 3 %.'], u='%'),
        num('¿Qué inflación busca el BCE a medio plazo?', 2, ['Cercana a…'], ['Cerca del 2 %.'], u='%'),
    ],
    7: [
        rel('¿Impuesto directo o indirecto?', [('IRPF', 'directo'), ('IVA', 'indirecto'), ('impuesto de sociedades', 'directo'), ('impuesto sobre la gasolina', 'indirecto')], ['Directo: sobre la renta o el patrimonio.'], ['IRPF y sociedades: directos.', 'IVA y carburantes: indirectos.']),
        opc('Un impuesto progresivo es aquel en que…', ['paga un porcentaje mayor quien más gana', 'todos pagan lo mismo', 'pagan más los que menos tienen'], 0, ['El IRPF.'], ['Porcentaje creciente con la renta.']),
        opc('El fraude fiscal perjudica…', ['a todos, porque reduce los servicios públicos', 'solo a Hacienda', 'a nadie'], 0, ['Menos ingresos públicos.'], ['A todos.']),
    ],
    8: [
        num('Con la regla 50/30/20 y un ingreso de <b>1 500 €</b>, ¿cuánto deberías ahorrar?', 300, ['El 20 % es para ahorro.'], ['20 % de 1 500 = 300 €.'], u='€'),
        rel('¿Gasto fijo o variable?', [('alquiler', 'fijo'), ('ocio', 'variable'), ('cuota del gimnasio', 'fijo'), ('ropa', 'variable')], ['Fijo: la misma cantidad cada mes.'], ['Alquiler y cuota: fijos.', 'Ocio y ropa: variables.']),
        opc('«Págate a ti primero» significa…', ['apartar el ahorro antes de gastar', 'darte caprichos primero', 'no pagar facturas'], 0, ['Ahorro primero.'], ['Ahorrar al cobrar, gastar después.']),
    ],
    9: [
        num('Ahorras <b>1 000 €</b> al <b>4 %</b> de interés simple durante <b>3 años</b>. ¿Intereses?', 120, ['I = C·r·t/100.'], ['1 000 · 4 · 3 / 100 = 120 €.'], u='€'),
        opc('Un producto con mucha rentabilidad y garantizado sin riesgo y disponible al instante…', ['no existe: sospecha de fraude', 'es lo normal', 'es un depósito'], 0, ['Rentabilidad, riesgo y liquidez no van juntos al máximo.'], ['Desconfía: probablemente es un fraude.']),
        opc('Para comparar el coste real de dos préstamos miras…', ['la TAE', 'el color del banco', 'solo la cuota'], 0, ['Tasa anual equivalente.'], ['La TAE incluye intereses y comisiones.']),
    ],
    10: [
        num('¿Cuántos bloques tiene el lienzo de modelo de negocio (Canvas)?', 9, ['En una página.'], ['9 bloques.']),
        rel('Clasifica en el DAFO de una heladería.', [('el equipo no tiene experiencia', 'debilidad'), ('llega una cadena grande al barrio', 'amenaza'), ('receta artesanal única', 'fortaleza'), ('veranos cada vez más largos', 'oportunidad')], ['Interno: D y F. Externo: A y O.'], ['Debilidad, amenaza, fortaleza y oportunidad.']),
        opc('La propuesta de valor responde a…', ['por qué te elegirán a ti', 'cuánto cuesta el local', 'quién es el contable'], 0, ['Lo que te hace distinto.'], ['Por qué el cliente te elige.']),
    ],
    11: [
        num('Costes fijos <b>3 000 €</b>, precio <b>10 €</b> y coste variable <b>4 €</b> por unidad. ¿Umbral de rentabilidad (unidades)?', 500, ['CF / (P − CVu).'], ['3 000 / (10 − 4) = 500 unidades.'], u='unidades'),
        num('Con los mismos datos, ¿beneficio si vendes <b>800</b> unidades?', 1800, ['Ingresos − costes totales.'], ['Ingresos: 8 000 €.', 'Costes: 3 000 + 4·800 = 6 200 €.', 'Beneficio: 1 800 €.'], u='€'),
        rel('¿Financiación propia o ajena?', [('ahorros de los socios', 'propia'), ('préstamo bancario', 'ajena'), ('micromecenazgo', 'ajena')], ['Ajena: de terceros.'], ['Ahorros: propia.', 'Préstamo y micromecenazgo: ajena.']),
    ],
    12: [
        orden('Ordena un pitch.', ['Problema', 'Solución', 'Clientes', 'Números', 'Impacto y equipo'], ['Empieza por el problema.'], ['Problema, solución, clientes, números, impacto y equipo.']),
        opc('Una fábrica contamina un río y los pescadores pierden capturas. Es…', ['una externalidad negativa', 'una ventaja competitiva', 'un coste fijo'], 0, ['Efecto sobre terceros no recogido en el precio.'], ['Externalidad negativa.']),
        opc('Un prototipo sirve para…', ['probar la idea con usuarios reales antes de invertir mucho', 'venderlo como producto final', 'nada'], 0, ['Validar.'], ['Probar y aprender barato.']),
    ],
}
