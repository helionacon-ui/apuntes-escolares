from ej import *

E = {
    1: [
        orden('Ordena las etapas del método científico.', ['Observación', 'Pregunta', 'Hipótesis', 'Experimento', 'Análisis', 'Conclusión'], ['La hipótesis es una posible respuesta.'], ['Observación → pregunta → hipótesis → experimento → análisis → conclusión.']),
        num('Pasa <b>72 km/h</b> a m/s.', 20, ['1 km = 1000 m; 1 h = 3600 s.'], ['72 · 1000 / 3600 = 20 m/s.'], u='m/s'),
        num('Mides 9,8 cm y el valor verdadero es 10 cm. ¿Error absoluto (cm)?', 0.2, ['|medido − verdadero|.'], ['|9,8 − 10| = 0,2 cm.'], tol=0.001, u='cm'),
    ],
    2: [
        num('Densidad de un objeto de <b>60 g</b> y <b>20 cm³</b>.', 3, ['d = m / V.'], ['60 / 20 = 3 g/cm³.'], u='g/cm³'),
        rel('Une cada cambio de estado.', [('sólido → líquido', 'fusión'), ('líquido → gas', 'vaporización'), ('gas → líquido', 'condensación'), ('sólido → gas', 'sublimación')], ['Condensar: el vapor en el espejo.'], ['Fusión, vaporización, condensación y sublimación.']),
        num('Un gas ocupa 4 L a 1 atm. A temperatura constante, ¿qué volumen ocupa a 2 atm?', 2, ['P · V = constante.'], ['1 · 4 = 2 · V → V = 2 L.'], u='L'),
    ],
    3: [
        rel('Clasifica.', [('agua del grifo con sal disuelta', 'mezcla homogénea'), ('arena con piedras', 'mezcla heterogénea'), ('oro', 'sustancia pura (elemento)'), ('agua destilada', 'sustancia pura (compuesto)')], ['¿Se distinguen los componentes?'], ['Disolución, heterogénea, elemento y compuesto.']),
        num('Disuelves <b>20 g</b> de azúcar hasta <b>0,5 L</b> de disolución. Concentración en g/L.', 40, ['c = m soluto / V disolución.'], ['20 / 0,5 = 40 g/L.'], u='g/L'),
        rel('¿Qué método de separación usarías?', [('limaduras de hierro y arena', 'imantación'), ('agua y arena', 'filtración'), ('agua y aceite', 'decantación'), ('sal disuelta en agua', 'cristalización')], ['El imán atrae el hierro.'], ['Imantación, filtración, decantación y cristalización.']),
    ],
    7: [
        num('Peso de una persona de <b>50 kg</b> en la Tierra (g = 9,8 m/s²).', 490, ['P = m · g.'], ['50 · 9,8 = 490 N.'], u='N'),
        num('Un muelle de k = 200 N/m se estira 0,05 m. ¿Fuerza?', 10, ['F = k · Δl.'], ['200 · 0,05 = 10 N.'], u='N'),
        num('Dos fuerzas de 30 N y 12 N en la misma dirección y sentido contrario. ¿Resultante?', 18, ['Se restan.'], ['30 − 12 = 18 N, en el sentido de la mayor.'], u='N'),
    ],
    9: [
        num('Un rayo incide en un espejo con 35°. ¿Ángulo de reflexión?', 35, ['Ley de la reflexión.'], ['Igual al de incidencia: 35°.'], u='°'),
        rel('¿Reflexión, refracción o dispersión?', [('ver tu cara en un espejo', 'reflexión'), ('el lápiz que parece roto en un vaso de agua', 'refracción'), ('el arcoíris', 'dispersión')], ['Refracción: cambio de medio.'], ['Reflexión, refracción y dispersión.']),
        opc('Una camiseta verde iluminada con luz blanca…', ['refleja el verde y absorbe los demás colores', 'absorbe el verde', 'emite luz verde'], 0, ['Lo que vemos es lo que refleja.'], ['Refleja el verde.']),
    ],
    10: [
        num('Gritas frente a una pared y oyes el eco a los <b>2 s</b>. ¿A qué distancia está? (v = 340 m/s)', 340, ['d = v · t / 2.'], ['340 · 2 / 2 = 340 m.'], u='m'),
        rel('Une cada cualidad con su magnitud.', [('tono', 'frecuencia (Hz)'), ('intensidad', 'amplitud (dB)'), ('timbre', 'forma de la onda')], ['Agudo o grave: tono.'], ['Tono, intensidad y timbre.']),
        opc('¿Puede propagarse el sonido en el vacío?', ['No, necesita un medio', 'Sí, más rápido', 'Sí, igual'], 0, ['Onda mecánica.'], ['No: necesita un medio material.']),
    ],
    11: [
        num('Una resistencia de <b>20 Ω</b> con <b>0,5 A</b>. ¿Voltaje?', 10, ['V = I · R.'], ['0,5 · 20 = 10 V.'], u='V'),
        num('Resistencia equivalente de 6 Ω y 3 Ω en paralelo.', 2, ['1/R = 1/6 + 1/3.'], ['1/6 + 2/6 = 3/6 = 1/2.', 'R = 2 Ω.'], u='Ω'),
        num('Una estufa de 2 kW encendida 3 h. ¿Energía en kWh?', 6, ['E = P · t.'], ['2 · 3 = 6 kWh.'], u='kWh'),
    ],
}
