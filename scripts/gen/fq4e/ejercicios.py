from ej import *

E = {
    1: [
        num('Un átomo tiene Z = 17 y A = 35. ¿Cuántos neutrones tiene?', 18, ['Neutrones = A − Z.'], ['35 − 17 = 18.']),
        num('¿Cuántos electrones tiene el ion \\(\\mathrm{Mg^{2+}}\\) (Z = 12)?', 10, ['Catión 2+: ha perdido 2 electrones.'], ['12 − 2 = 10 electrones.']),
        txt('Escribe la configuración electrónica del sodio (Z = 11), p. ej. 1s2 2s2…', ['1s2 2s2 2p6 3s1', '1s22s22p63s1', '1s² 2s² 2p⁶ 3s¹'], ['Sigue el diagrama de Moeller.'], ['1s² 2s² 2p⁶ 3s¹ (2 + 2 + 6 + 1 = 11).']),
    ],
    2: [
        rel('Une cada sustancia con su enlace.', [('NaCl', 'iónico'), ('H₂O', 'covalente'), ('cobre', 'metálico'), ('diamante', 'covalente')], ['Metal + no metal: iónico.'], ['NaCl: iónico.', 'H₂O y diamante: covalente.', 'Cobre: metálico.']),
        txt('Nombra \\(\\mathrm{CO_2}\\) con prefijos.', ['dióxido de carbono', 'dioxido de carbono'], ['di- = 2.'], ['Dióxido de carbono.']),
        opc('Los metales conducen la electricidad porque…', ['tienen una nube de electrones libres', 'son duros', 'tienen iones fijos'], 0, ['Enlace metálico.'], ['Electrones deslocalizados.']),
    ],
    3: [
        num('Masa molar del agua \\(\\mathrm{H_2O}\\) (H = 1, O = 16).', 18, ['2 · 1 + 16.'], ['18 g/mol.'], u='g/mol'),
        num('¿Cuántos moles hay en <b>90 g</b> de agua?', 5, ['n = m / M.'], ['90 / 18 = 5 mol.'], u='mol'),
        num('Disuelves <b>0,5 mol</b> de NaCl en agua hasta <b>250 mL</b>. ¿Molaridad?', 2, ['M = n / V (en litros).'], ['250 mL = 0,25 L.', '0,5 / 0,25 = 2 mol/L.'], u='M'),
    ],
    4: [
        txt('Nombra \\(\\mathrm{CH_3-CH_2-CH_3}\\).', ['propano'], ['3 carbonos: prop-. Enlaces simples: -ano.'], ['Propano.']),
        rel('Une cada grupo funcional.', [('etanol', 'alcohol (-ol)'), ('propanona', 'cetona (-ona)'), ('ácido etanoico', 'ácido carboxílico'), ('eteno', 'alqueno (doble enlace)')], ['La terminación da la pista.'], ['etanol: alcohol.', 'propanona: cetona.', 'ácido etanoico: ácido.', 'eteno: alqueno.']),
        num('¿Cuántos átomos de carbono tiene el hexano?', 6, ['hex = 6.'], ['6.']),
    ],
    5: [
        num('Ajusta: \\(\\mathrm{N_2 + \\_\\,H_2 \\to \\_\\,NH_3}\\). Escribe los coeficientes de H₂ y de NH₃.', [3, 2], ['Empieza por el N: hay 2 a la izquierda.'], ['2 NH₃ para los 2 N.', '6 H a la derecha → 3 H₂.', 'N₂ + 3 H₂ → 2 NH₃.'], lab=['H₂', 'NH₃']),
        vf('Aumentan la velocidad de reacción…', [('subir la temperatura', True), ('triturar el sólido', True), ('un catalizador', True), ('diluir los reactivos', False)], ['Más choques eficaces.'], ['Temperatura, superficie y catalizador la aumentan; diluir la disminuye.']),
        opc('Una reacción que desprende calor es…', ['exotérmica', 'endotérmica', 'nuclear'], 0, ['Exo = fuera.'], ['Exotérmica.']),
    ],
    6: [
        num('\\(\\mathrm{CH_4 + 2O_2 \\to CO_2 + 2H_2O}\\). ¿Cuántos gramos de CO₂ se forman con <b>16 g</b> de metano? (C = 12, H = 1, O = 16)', 44,
            ['16 g de CH₄ = 1 mol.', 'Proporción 1:1 con el CO₂.'], ['n(CH₄) = 16/16 = 1 mol.', 'n(CO₂) = 1 mol.', 'm = 1 · 44 = 44 g.'], u='g'),
        num('Con la misma reacción, ¿cuántos moles de O₂ hacen falta para quemar <b>3 mol</b> de CH₄?', 6, ['La proporción es 1:2.'], ['3 · 2 = 6 mol de O₂.'], u='mol'),
        opc('El reactivo limitante es el que…', ['se acaba primero', 'está en mayor masa', 'es gaseoso'], 0, ['Decide cuánto producto sale.'], ['Se acaba primero.']),
    ],
    7: [
        rel('¿Ácido, básico o neutro?', [('pH 2 (zumo de limón)', 'ácido'), ('pH 7 (agua pura)', 'neutro'), ('pH 12 (lejía)', 'básico')], ['Menor que 7: ácido.'], ['pH 2: ácido.', 'pH 7: neutro.', 'pH 12: básico.']),
        opc('Ácido + base →', ['sal + agua', 'CO₂ + agua', 'oxígeno'], 0, ['Neutralización.'], ['Sal + agua.']),
        opc('Productos de la combustión completa de un hidrocarburo:', ['CO₂ y H₂O', 'O₂ y H₂', 'NaCl'], 0, ['El carbono se oxida.'], ['CO₂ + H₂O + energía.']),
    ],
    8: [
        num('Un coche va a <b>72 km/h</b>. ¿Velocidad en m/s?', 20, ['Divide entre 3,6.'], ['72 / 3,6 = 20 m/s.'], u='m/s'),
        num('Una moto parte del reposo con a = 3 m/s². ¿Velocidad a los 5 s?', 15, ['v = v₀ + a·t.'], ['v = 0 + 3 · 5 = 15 m/s.'], u='m/s'),
        num('Con la misma moto, ¿qué distancia recorre en esos 5 s?', 37.5, ['x = ½·a·t².'], ['x = ½ · 3 · 25 = 37,5 m.'], u='m'),
    ],
    9: [
        num('Dejas caer una piedra desde <b>20 m</b>. ¿Cuánto tarda en llegar al suelo? (g = 10 m/s²)', 2, ['h = ½·g·t².'], ['20 = 5·t² → t² = 4 → t = 2 s.'], u='s'),
        num('Una rueda da <b>4 vueltas por segundo</b>. ¿Cuál es su periodo?', 0.25, ['T = 1/f.'], ['T = 1/4 = 0,25 s.'], u='s'),
        num('Un astronauta de <b>70 kg</b> está en la Luna (g = 1,6 m/s²). ¿Cuál es su peso?', 112, ['P = m·g.'], ['70 · 1,6 = 112 N.', 'Su masa sigue siendo 70 kg.'], u='N'),
    ],
    10: [
        num('Una fuerza neta de <b>30 N</b> actúa sobre un cuerpo de <b>6 kg</b>. ¿Aceleración?', 5, ['F = m·a.'], ['a = 30/6 = 5 m/s².'], u='m/s²'),
        num('Empujas una caja con <b>50 N</b> y el rozamiento es de <b>20 N</b>. ¿Fuerza resultante?', 30, ['Fuerzas opuestas: se restan.'], ['50 − 20 = 30 N.'], u='N'),
        opc('Al remar, el bote avanza porque…', ['el remo empuja el agua hacia atrás y el agua empuja el bote hacia delante', 'el agua no hace nada', 'por la gravedad'], 0, ['3.ª ley de Newton.'], ['Acción y reacción.']),
    ],
    11: [
        num('Presión a <b>10 m</b> de profundidad en agua (d = 1 000 kg/m³, g = 10 m/s²), sin contar la atmosférica.', 100000, ['p = d·g·h.'], ['1 000 · 10 · 10 = 100 000 Pa.'], u='Pa'),
        num('Un bloque de <b>600 N</b> apoya sobre <b>0,2 m²</b>. ¿Presión?', 3000, ['p = F/S.'], ['600 / 0,2 = 3 000 Pa.'], u='Pa'),
        opc('Un objeto flota en agua si…', ['su densidad es menor que la del agua', 'pesa mucho', 'es de metal'], 0, ['Principio de Arquímedes.'], ['Densidad menor que la del líquido.']),
    ],
    12: [
        num('Energía cinética de una bici y ciclista de <b>80 kg</b> a <b>5 m/s</b>.', 1000, ['Ec = ½·m·v².'], ['½ · 80 · 25 = 1 000 J.'], u='J'),
        num('Sueltas un balón desde <b>5 m</b> sin rozamiento. ¿Con qué velocidad llega al suelo? (g = 10)', 10, ['m·g·h = ½·m·v².'], ['v² = 2·g·h = 100.', 'v = 10 m/s.'], u='m/s'),
        num('¿Cuánto calor necesitan <b>2 kg</b> de agua para subir <b>10 °C</b>? (c = 4 180 J/kg·°C)', 83600, ['Q = m·c·ΔT.'], ['2 · 4 180 · 10 = 83 600 J.'], u='J'),
    ],
}
