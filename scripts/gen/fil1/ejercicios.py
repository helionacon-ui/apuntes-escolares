from ej import *

E = {
    1: [
        opc('«Filosofía» significa etimológicamente…', ['amor a la sabiduría', 'estudio de la naturaleza', 'ciencia de Dios'], 0, ['philo + sophía.'], ['Amor a la sabiduría.']),
        rel('Rama de la filosofía.', [('¿Qué es lo real?', 'metafísica'), ('¿Qué puedo conocer?', 'epistemología'), ('¿Qué debo hacer?', 'ética'), ('¿Qué es la belleza?', 'estética')], ['Kant hizo preguntas parecidas.'], ['Metafísica, epistemología, ética y estética.']),
        opc('El paso «del mito al logos» significa…', ['explicar el mundo con razones y no con relatos sobrenaturales', 'abandonar la escritura', 'creer en más dioses'], 0, ['Grecia, siglo VI a. C.'], ['Explicaciones racionales.']),
    ],
    2: [
        rel('Forma lógica.', [('p → q, p ⊢ q', 'modus ponens (válido)'), ('p → q, ¬q ⊢ ¬p', 'modus tollens (válido)'), ('p → q, q ⊢ p', 'afirmar el consecuente (falacia)')], ['El tercero no es válido.'], ['Ponens, tollens y falacia del consecuente.']),
        opc('«Si llueve, el suelo se moja. El suelo está mojado. Luego ha llovido.» Este argumento…', ['es inválido (afirmación del consecuente)', 'es válido', 'es un modus ponens'], 0, ['Pudieron regar.'], ['Inválido.']),
        opc('Un argumento es válido si…', ['no es posible que las premisas sean verdaderas y la conclusión falsa', 'la conclusión es verdadera', 'convence a todos'], 0, ['La validez es de la forma.'], ['La forma garantiza la conclusión.']),
    ],
    3: [
        opc('La definición clásica de conocimiento es…', ['creencia verdadera y justificada', 'opinión mayoritaria', 'lo que dicen los expertos'], 0, ['Platón, Teeteto.'], ['Creencia verdadera justificada.']),
        rel('¿Racionalismo o empirismo?', [('Descartes', 'racionalismo'), ('Hume', 'empirismo'), ('ideas innatas', 'racionalismo'), ('todo procede de impresiones', 'empirismo')], ['«Pienso, luego existo».'], ['Descartes e ideas innatas: racionalismo; Hume e impresiones: empirismo.']),
        opc('La posverdad es…', ['que las emociones pesen más que los hechos en la opinión pública', 'la verdad científica', 'un tipo de lógica'], 0, ['Bulos.'], ['Emociones por encima de los hechos.']),
    ],
    4: [
        orden('Ordena el método hipotético-deductivo.', ['Observación y problema', 'Hipótesis', 'Deducción de predicciones', 'Contrastación'], ['La hipótesis se pone a prueba.'], ['Problema → hipótesis → predicción → contrastación.']),
        opc('Para Popper, una teoría es científica si…', ['es falsable', 'está verificada siempre', 'la acepta la mayoría'], 0, ['Puede refutarse.'], ['Es falsable.']),
        opc('Según Kuhn, la ciencia avanza…', ['por revoluciones que cambian de paradigma', 'de forma lineal y acumulativa', 'por votación'], 0, ['Copérnico.'], ['Por revoluciones científicas.']),
    ],
    5: [
        rel('Une cada idea con su autor.', [('alegoría de la caverna', 'Platón'), ('acto y potencia', 'Aristóteles'), ('mundo de las Ideas', 'Platón'), ('sustancia = materia + forma', 'Aristóteles')], ['Hilemorfismo.'], ['Caverna e Ideas: Platón; acto-potencia y hilemorfismo: Aristóteles.']),
        rel('Argumento sobre Dios.', [('Dios es el ser mayor que el cual nada puede pensarse', 'ontológico'), ('todo tiene una causa; debe haber una primera', 'cosmológico'), ('el orden del universo exige un diseñador', 'del diseño')], ['Anselmo: ontológico.'], ['Ontológico, cosmológico y del diseño.']),
        opc('El compatibilismo sostiene que…', ['libertad y determinismo pueden ser compatibles', 'no hay libertad', 'no hay causas'], 0, ['Término medio.'], ['Libertad compatible con el determinismo.']),
    ],
    6: [
        rel('¿Hominización o humanización?', [('bipedismo', 'hominización'), ('lenguaje y cultura', 'humanización'), ('aumento del cerebro', 'hominización'), ('normas sociales', 'humanización')], ['Biológica frente a cultural.'], ['Bipedismo y cerebro: hominización; lenguaje y normas: humanización.']),
        opc('«Estamos condenados a ser libres» es de…', ['Sartre', 'Descartes', 'Platón'], 0, ['Existencialismo.'], ['Sartre.']),
        opc('El dualismo mente-cuerpo sostiene que…', ['mente y cuerpo son sustancias distintas', 'la mente es solo el cerebro', 'no hay mente'], 0, ['Descartes.'], ['Son sustancias distintas.']),
    ],
    7: [
        rel('Une cada idea.', [('test de Turing', 'criterio conductual de inteligencia'), ('habitación china', 'sintaxis no es semántica'), ('IA fuerte', 'tendría mente propia'), ('IA débil', 'solo simula inteligencia')], ['Searle: habitación china.'], ['Turing, Searle, IA fuerte y débil.']),
        opc('Para el segundo Wittgenstein, el significado de una palabra es…', ['su uso', 'la idea en la mente', 'el objeto'], 0, ['Juegos de lenguaje.'], ['Su uso.']),
        vf('Problemas éticos de la IA:', [('sesgos', True), ('privacidad', True), ('transparencia', True), ('el color de la pantalla', False)], ['Responsabilidad.'], ['Sesgos, privacidad, transparencia y responsabilidad.']),
    ],
    8: [
        opc('Para Aristóteles, la valentía es el término medio entre…', ['la cobardía y la temeridad', 'la cobardía y la prudencia', 'el miedo y el valor'], 0, ['Dos vicios.'], ['Cobardía y temeridad.']),
        rel('Teoría ética.', [('lo correcto maximiza la felicidad total', 'utilitarismo'), ('trata a las personas como fines, nunca solo como medios', 'Kant'), ('la virtud lleva a la felicidad', 'Aristóteles')], ['Bentham y Mill.'], ['Utilitarismo, Kant y Aristóteles.']),
        opc('El relativismo moral afirma que…', ['lo bueno depende de cada cultura o persona', 'hay normas universales', 'la ciencia decide lo bueno'], 0, ['Frente al universalismo.'], ['Depende de cada cultura.']),
    ],
    9: [
        vf('Principios de la bioética:', [('autonomía', True), ('beneficencia', True), ('no maleficencia', True), ('justicia', True), ('rentabilidad', False)], ['Cuatro principios.'], ['Autonomía, beneficencia, no maleficencia y justicia.']),
        rel('Une cada autor o autora.', [('Hans Jonas', 'responsabilidad con las generaciones futuras'), ('Peter Singer', 'el sufrimiento animal importa moralmente'), ('Carol Gilligan', 'ética del cuidado')], ['Gilligan frente a Kohlberg.'], ['Jonas, Singer y Gilligan.']),
        opc('El principio de autonomía en medicina exige…', ['respetar las decisiones informadas del paciente', 'que decida siempre el médico', 'curar a toda costa'], 0, ['Consentimiento informado.'], ['Respetar las decisiones del paciente.']),
    ],
    10: [
        rel('Une cada autor con su idea.', [('Hobbes', 'sin Estado, la vida sería brutal y breve'), ('Locke', 'el gobierno protege los derechos naturales'), ('Rousseau', 'voluntad general'), ('Aristóteles', 'animal político')], ['Leviatán: Hobbes.'], ['Hobbes, Locke, Rousseau y Aristóteles.']),
        num('¿Cuántos tipos de legitimidad distingue Weber?', 3, ['Tradicional, carismática…'], ['Tres: tradicional, carismática y legal-racional.']),
        opc('Para Locke, si el gobierno viola los derechos naturales…', ['el pueblo puede resistirse', 'hay que obedecer siempre', 'manda el más fuerte'], 0, ['Derecho de resistencia.'], ['Cabe la resistencia.']),
    ],
    11: [
        opc('El «velo de ignorancia» de Rawls sirve para…', ['elegir principios de justicia sin saber qué lugar ocuparemos', 'ocultar información al Estado', 'votar en secreto'], 0, ['Imparcialidad.'], ['Elegir principios imparciales.']),
        rel('¿Rawls o Nozick?', [('justicia como equidad', 'Rawls'), ('Estado mínimo', 'Nozick'), ('principio de diferencia', 'Rawls')], ['Nozick es libertario.'], ['Equidad y diferencia: Rawls; Estado mínimo: Nozick.']),
        num('Año de la Declaración Universal de Derechos Humanos.', 1948, ['ONU.'], ['1948.']),
    ],
    12: [
        opc('Para Kant, lo bello…', ['agrada sin interés', 'es lo útil', 'es lo que imita la naturaleza'], 0, ['Crítica del juicio.'], ['Agrada desinteresadamente.']),
        rel('Une cada concepto.', [('mímesis', 'el arte como imitación'), ('teoría institucional', 'el mundo del arte decide qué es arte'), ('industria cultural', 'el arte convertido en mercancía (Adorno)'), ('lo sublime', 'lo que sobrecoge por su grandeza')], ['Adorno: Escuela de Fráncfort.'], ['Mímesis, teoría institucional, industria cultural y sublime.']),
        opc('¿Quién desconfiaba del arte como imitación de una imitación?', ['Platón', 'Aristóteles', 'Kant'], 0, ['Copia de lo sensible.'], ['Platón.']),
    ],
}
