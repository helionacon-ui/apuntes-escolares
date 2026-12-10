from ej import *

E = {
    1: [
        num('¿Qué porcentaje aproximado de la materia viva forman los bioelementos primarios?', 96, ['C, H, O, N, P, S.'], ['≈ 96 %.'], tol=1, u='%'),
        opc('En la ósmosis, el agua pasa…', ['del medio hipotónico al hipertónico', 'del hipertónico al hipotónico', 'en ambos sentidos por igual'], 0, ['Hacia donde hay más soluto.'], ['Del hipotónico al hipertónico.']),
        opc('El principal tampón de la sangre es…', ['el bicarbonato', 'el fosfato', 'la glucosa'], 0, ['El fosfato actúa dentro de la célula.'], ['Bicarbonato.']),
    ],
    2: [
        rel('Une cada polisacárido.', [('almidón', 'reserva en plantas (enlaces α)'), ('glucógeno', 'reserva en animales (enlaces α)'), ('celulosa', 'estructural en plantas (enlaces β)'), ('quitina', 'estructural en artrópodos y hongos')], ['Reserva: α; estructura: β.'], ['Almidón, glucógeno, celulosa y quitina.']),
        vf('¿Es un disacárido?', [('maltosa', True), ('lactosa', True), ('sacarosa', True), ('glucosa', False)], ['La glucosa es monosacárido.'], ['Maltosa, lactosa y sacarosa.']),
        num('¿Cuántos ácidos grasos tiene un triglicérido?', 3, ['Tri-.'], ['Glicerina + 3 ácidos grasos.']),
    ],
    3: [
        num('¿Cuántos aminoácidos proteicos hay?', 20, ['Codificados por el código genético.'], ['20.']),
        num('¿Cuántos enlaces peptídicos tiene un pentapéptido lineal?', 4, ['n − 1.'], ['5 − 1 = 4.']),
        opc('En la inhibición competitiva…', ['aumenta Km y Vmáx no cambia', 'disminuye Vmáx', 'Km disminuye'], 0, ['Compite por el centro activo.'], ['Km aumenta; Vmáx igual.']),
    ],
    4: [
        num('ADN bicatenario con 30 % de adenina. ¿% de guanina?', 20, ['A = T; A + T + G + C = 100.'], ['A + T = 60 %.', 'G = C = 20 %.'], u='%'),
        num('Fragmento con 10 pares A–T y 5 pares G–C. ¿Cuántos puentes de hidrógeno?', 35, ['A=T 2; G≡C 3.'], ['10 · 2 + 5 · 3 = 35.']),
        opc('El ARN tiene…', ['ribosa y uracilo', 'desoxirribosa y timina', 'ribosa y timina'], 0, ['U en lugar de T.'], ['Ribosa y uracilo.']),
    ],
    5: [
        rel('Tipo de transporte.', [('O₂ atravesando la bicapa', 'difusión simple'), ('glucosa por una permeasa', 'difusión facilitada'), ('bomba Na⁺/K⁺', 'transporte activo'), ('fagocitosis', 'endocitosis')], ['Activo: gasta ATP.'], ['Difusión simple, facilitada, activo y endocitosis.']),
        opc('Los ribosomas de las células procariotas son…', ['70S', '80S', 'no tienen'], 0, ['Como los de mitocondrias.'], ['70S.']),
        opc('La teoría endosimbiótica dice que mitocondrias y cloroplastos…', ['fueron bacterias de vida libre', 'proceden del núcleo', 'son virus'], 0, ['Lynn Margulis.'], ['Proceden de bacterias.']),
    ],
    6: [
        num('Célula humana (2n = 46) tras una mitosis. Cromosomas de cada hija.', 46, ['La mitosis conserva el número.'], ['46.']),
        num('Y tras la meiosis completa, cada gameto tiene…', 23, ['Reduccional.'], ['23 (n).']),
        opc('¿En qué fase se replica el ADN?', ['S', 'G1', 'mitosis'], 0, ['Síntesis.'], ['Fase S de la interfase.']),
    ],
    7: [
        num('Balance neto de ATP en la glucólisis por glucosa.', 2, ['Gasta 2 y produce 4.'], ['4 − 2 = 2 ATP.']),
        rel('¿Qué fermentación?', [('yogur', 'láctica'), ('agujetas del músculo sin O₂', 'láctica'), ('vino', 'alcohólica'), ('pan', 'alcohólica')], ['Levaduras: alcohólica.'], ['Yogur y músculo láctica; vino y pan alcohólica.']),
        opc('El aceptor final de electrones en la respiración aerobia es…', ['el O₂', 'el NAD⁺', 'el CO₂'], 0, ['Se forma agua.'], ['El O₂.']),
    ],
    8: [
        num('Moléculas de CO₂ necesarias para una glucosa.', 6, ['C₆H₁₂O₆.'], ['6.']),
        num('ATP consumidos en el ciclo de Calvin por glucosa (3 por CO₂).', 18, ['6 CO₂.'], ['6 · 3 = 18 ATP.']),
        opc('El O₂ liberado en la fotosíntesis procede…', ['del agua (fotólisis)', 'del CO₂', 'de la glucosa'], 0, ['Fase luminosa.'], ['Del agua.']),
    ],
    9: [
        num('¿Cuántos codones tiene el código genético?', 64, ['4³.'], ['64 (61 con sentido).']),
        opc('Si la cadena molde de ADN es 3\'-TAC-5\', el ARNm es…', ['5\'-AUG-3\'', '5\'-UAC-3\'', '5\'-ATG-3\''], 0, ['Complementario y con U.'], ['5\'-AUG-3\' (inicio, metionina).']),
        opc('La replicación es semiconservativa porque…', ['cada ADN hijo tiene una cadena vieja y una nueva', 'se conserva la doble hélice original', 'se copian solo genes'], 0, ['Meselson y Stahl.'], ['Una cadena vieja y una nueva.']),
    ],
    10: [
        num('Aa × Aa. Probabilidad de descendiente aa (%).', 25, ['Cuadro de Punnett.'], ['1/4 = 25 %.'], u='%'),
        num('Madre portadora de hemofilia (XᴴXʰ) y padre sano. Probabilidad de que un hijo varón sea hemofílico (%).', 50, ['El X del hijo viene de la madre.'], ['La mitad de sus X llevan h: 50 %.'], u='%'),
        opc('Una deleción de una base en un gen…', ['desplaza el marco de lectura', 'no afecta a la proteína', 'solo cambia un aminoácido'], 0, ['Se leen tripletes.'], ['Cambia todos los aminoácidos siguientes.']),
    ],
    11: [
        num('Copias de un fragmento de ADN tras 10 ciclos de PCR.', 1024, ['2ⁿ.'], ['2¹⁰ = 1 024.']),
        rel('Une cada herramienta.', [('enzima de restricción', 'corta el ADN'), ('ligasa', 'une fragmentos de ADN'), ('plásmido', 'vector que lleva el gen'), ('Taq polimerasa', 'copia el ADN en la PCR')], ['Taq: termoestable.'], ['Restricción, ligasa, plásmido y Taq.']),
        opc('El VIH es un retrovirus porque…', ['usa transcriptasa inversa (ARN → ADN)', 'es una bacteria', 'no tiene ácido nucleico'], 0, ['Retro = al revés.'], ['Transcriptasa inversa.']),
    ],
    12: [
        rel('¿Inmunidad humoral o celular?', [('linfocitos B y anticuerpos', 'humoral'), ('linfocitos T citotóxicos', 'celular')], ['Humor = líquidos.'], ['B humoral; T celular.']),
        num('¿Cuántas cadenas polipeptídicas tiene un anticuerpo (forma de Y)?', 4, ['2 pesadas + 2 ligeras.'], ['4.']),
        opc('La respuesta secundaria es más rápida gracias a…', ['las células de memoria', 'la fiebre', 'la piel'], 0, ['Base de las vacunas.'], ['Las células de memoria.']),
    ],
}
