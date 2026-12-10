from ej import *

E = {
    1: [
        opc('Puedes ir al cine (8 €) o a un concierto (20 €), y solo una cosa. Si eliges el concierto, tu coste de oportunidad es…', ['ir al cine', '20 €', '28 €'], 0, ['La mejor alternativa a la que renuncias.'], ['Renuncias al cine.']),
        rel('Punto respecto de la FPP.', [('dentro de la frontera', 'ineficiente'), ('sobre la frontera', 'eficiente'), ('fuera de la frontera', 'inalcanzable hoy')], ['La frontera marca el máximo.'], ['Dentro ineficiente; sobre eficiente; fuera inalcanzable.']),
        vf('Preguntas básicas de toda economía:', [('qué producir', True), ('cómo producir', True), ('para quién producir', True), ('cuándo cerrar el banco', False)], ['Tres preguntas.'], ['Qué, cómo y para quién.']),
    ],
    2: [
        opc('Pagaste 10 € por una entrada no reembolsable y te encuentras mal. Lo racional es…', ['decidir sin tener en cuenta los 10 € (coste hundido)', 'ir sí o sí porque ya pagaste', 'pedir otra entrada'], 0, ['El dinero ya no se recupera.'], ['Ignorar el coste hundido.']),
        rel('Une cada sesgo.', [('anclaje', 'dejarse guiar por la primera cifra que ves'), ('aversión a la pérdida', 'perder duele más que ganar lo mismo'), ('efecto rebaño', 'hacer lo que hacen los demás'), ('sesgo del presente', 'preferir lo inmediato aunque sea peor')], ['El precio «antes 99 €» es anclaje.'], ['Anclaje, aversión a la pérdida, rebaño y presente.']),
        opc('La utilidad marginal decreciente explica que…', ['la tercera pizza te satisface menos que la primera', 'cuanto más comes, más disfrutas', 'el precio sube'], 0, ['Cada unidad extra.'], ['Cada unidad extra satisface menos.']),
    ],
    3: [
        num('Un taller produce 400 piezas en 80 horas. Productividad (piezas/hora).', 5, ['Producción / horas.'], ['400/80 = 5.'], u='piezas/h'),
        num('CF = 6 000 €, precio 50 €, CV unitario 30 €. Umbral de rentabilidad (unidades).', 300, ['q* = CF/(p − CVu).'], ['6 000 / 20 = 300 unidades.']),
        num('CF = 1 000 €, CV = 2 000 €, q = 500. Coste medio (€).', 6, ['CMe = CT/q.'], ['3 000 / 500 = 6 €.'], u='€'),
    ],
    4: [
        num('Qd = 100 − 2p, Qo = 20 + 2p. Precio de equilibrio.', 20, ['Iguala Qd = Qo.'], ['100 − 2p = 20 + 2p → 4p = 80 → p = 20.'], u='€'),
        num('Con esas funciones, cantidad de equilibrio.', 60, ['Sustituye p = 20.'], ['100 − 40 = 60.']),
        rel('¿Qué curva se desplaza?', [('sube la renta de los consumidores (bien normal)', 'demanda a la derecha'), ('mejora la tecnología', 'oferta a la derecha'), ('sube el coste de las materias primas', 'oferta a la izquierda'), ('baja el precio de un sustitutivo', 'demanda a la izquierda')], ['Costes y tecnología: oferta.'], ['Renta y sustitutivos: demanda; tecnología y costes: oferta.']),
    ],
    5: [
        num('El precio sube un 10 % y la cantidad demandada baja un 20 %. |Elasticidad|.', 2, ['% ΔQ / % Δp.'], ['20/10 = 2: elástica.']),
        opc('Si la demanda es inelástica y sube el precio, el ingreso total…', ['sube', 'baja', 'no cambia'], 0, ['La cantidad apenas baja.'], ['Sube.']),
        opc('Los impuestos recaudan más en bienes…', ['inelásticos (tabaco, carburantes)', 'muy elásticos', 'gratuitos'], 0, ['La cantidad casi no cambia.'], ['Inelásticos.']),
    ],
    6: [
        rel('Tipo de mercado.', [('miles de agricultores de trigo', 'competencia perfecta'), ('una única red ferroviaria', 'monopolio'), ('tres compañías de telefonía', 'oligopolio')], ['Pocas empresas: oligopolio.'], ['Competencia perfecta, monopolio y oligopolio.']),
        rel('¿Externalidad positiva o negativa?', [('una fábrica que contamina un río', 'negativa'), ('vacunarse', 'positiva'), ('el ruido de un bar', 'negativa'), ('un vecino que arregla su fachada', 'positiva')], ['Efecto sobre terceros sin precio.'], ['Contaminación y ruido negativas; vacuna y fachada positivas.']),
        opc('Un faro es un bien público porque…', ['no es excluible ni rival', 'lo paga el Estado', 'es caro'], 0, ['Nadie puede ser excluido de su luz.'], ['No excluible y no rival.']),
    ],
    7: [
        num('C = 600, I = 200, G = 250, X = 300, M = 350. PIB.', 1000, ['C + I + G + X − M.'], ['600 + 200 + 250 + 300 − 350 = 1 000.']),
        num('El PIB real pasa de 1 000 a 1 030. Tasa de crecimiento (%).', 3, ['(nuevo − viejo)/viejo · 100.'], ['30/1 000 · 100 = 3 %.'], u='%'),
        opc('El IDH combina…', ['salud, educación e ingresos', 'solo el PIB', 'paro e inflación'], 0, ['Desarrollo humano.'], ['Salud, educación e ingresos.']),
    ],
    8: [
        num('20 millones de ocupados y 3 millones de parados. Tasa de paro (%, 2 decimales).', 13.04, ['Parados / activos.'], ['Activos = 23 M.', '3/23 · 100 ≈ 13,04 %.'], tol=0.02, u='%'),
        rel('Tipo de paro.', [('un camarero sin trabajo en invierno en la costa', 'estacional'), ('alguien que cambia de empleo y tarda un mes', 'friccional'), ('despidos por una recesión', 'cíclico'), ('cajeros sustituidos por máquinas', 'estructural')], ['Estacional: según la época del año.'], ['Estacional, friccional, cíclico y estructural.']),
        opc('Una jubilada que no busca empleo es…', ['inactiva', 'parada', 'ocupada'], 0, ['Ni trabaja ni busca.'], ['Inactiva.']),
    ],
    9: [
        num('Tipo de interés nominal 5 % e inflación 3 %. Tipo real aproximado (%).', 2, ['Nominal − inflación.'], ['5 − 3 = 2 %.'], u='%'),
        num('Objetivo de inflación del BCE (%).', 2, ['A medio plazo.'], ['2 %.'], u='%'),
        rel('Función del dinero.', [('pagar la compra', 'medio de cambio'), ('comparar precios en euros', 'unidad de cuenta'), ('ahorrar para el verano', 'depósito de valor')], ['Tres funciones.'], ['Medio de cambio, unidad de cuenta y depósito de valor.']),
    ],
    10: [
        num('Una persona gana 30 000 € y paga 6 000 € de impuesto. Tipo medio (%).', 20, ['Impuesto / renta.'], ['6 000 / 30 000 = 20 %.'], u='%'),
        opc('Un impuesto progresivo es aquel en que…', ['el tipo medio sube con la renta', 'todos pagan lo mismo', 'pagan más los que menos tienen'], 0, ['IRPF.'], ['El tipo medio sube con la renta.']),
        rel('¿Política fiscal expansiva o restrictiva?', [('bajar impuestos', 'expansiva'), ('aumentar el gasto público', 'expansiva'), ('recortar gasto', 'restrictiva'), ('subir el IVA', 'restrictiva')], ['Expansiva: estimula la demanda.'], ['Bajar impuestos y más gasto: expansiva.']),
    ],
    11: [
        opc('Si el euro se aprecia frente al dólar…', ['las exportaciones europeas se encarecen fuera', 'las exportaciones se abaratan', 'las importaciones se encarecen'], 0, ['Para un americano, el euro es más caro.'], ['Exportar es más difícil; importar, más barato.']),
        opc('Especializarse en lo que se produce con menor coste de oportunidad es la…', ['ventaja comparativa', 'ventaja absoluta', 'balanza comercial'], 0, ['Ricardo.'], ['Ventaja comparativa.']),
        vf('Medidas proteccionistas:', [('aranceles', True), ('cuotas de importación', True), ('barreras técnicas', True), ('eliminar aduanas', False)], ['Librecambio es lo contrario.'], ['Aranceles, cuotas y barreras técnicas.']),
    ],
    12: [
        num('Ingresos de 1 200 € al mes. Según la regla 50/30/20, ¿cuánto ahorrar?', 240, ['20 % para ahorro.'], ['1 200 · 0,2 = 240 €.'], u='€'),
        num('1 000 € al 4 % compuesto durante 3 años (€, 2 decimales).', 1124.86, ['C · (1 + i)ⁿ.'], ['1 000 · 1,04³ ≈ 1 124,86 €.'], tol=0.02, u='€'),
        opc('El triángulo de la inversión dice que…', ['no se puede tener a la vez máxima rentabilidad, mínimo riesgo y máxima liquidez', 'todo producto es seguro', 'la TAE no importa'], 0, ['Rentabilidad, riesgo, liquidez.'], ['No se pueden maximizar las tres.']),
    ],
}
