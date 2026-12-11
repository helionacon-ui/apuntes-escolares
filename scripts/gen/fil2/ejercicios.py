from ej import *

E = {
    1: [
        rel('Une cada presocrático con su arjé o tesis.', [('Tales', 'el agua'), ('Anaxímenes', 'el aire'), ('Demócrito', 'átomos y vacío'), ('Empédocles', 'cuatro elementos')], ['Anaximandro: ápeiron.'], ['Tales agua, Anaxímenes aire, Demócrito átomos, Empédocles 4 elementos.']),
        rel('¿Heráclito o Parménides?', [('todo cambia, pero con un logos', 'Heráclito'), ('el ser es uno e inmutable; el cambio es apariencia', 'Parménides')], ['«No te bañarás dos veces…».'], ['Heráclito cambio; Parménides inmutabilidad.']),
        opc('El intelectualismo moral de Sócrates sostiene que…', ['quien conoce el bien lo practica; el mal nace de la ignorancia', 'la moral es convención', 'el placer es el bien'], 0, ['Virtud = saber.'], ['Conocer el bien lleva a obrar bien.']),
    ],
    2: [
        orden('Ordena los grados de conocimiento de Platón, de menor a mayor.', ['Imaginación', 'Creencia', 'Razonamiento matemático', 'Inteligencia (dialéctica)'], ['Doxa y episteme.'], ['Imaginación → creencia → razonamiento → inteligencia.']),
        rel('Partes del alma y clase social de la ciudad justa.', [('racional', 'gobernantes filósofos'), ('irascible', 'guardianes'), ('concupiscible', 'productores')], ['Cada parte con su virtud.'], ['Racional-gobernantes; irascible-guardianes; concupiscible-productores.']),
        opc('La Idea suprema para Platón es…', ['el Bien', 'la Belleza', 'el Ser humano'], 0, ['El sol de la caverna.'], ['El Bien.']),
    ],
    3: [
        rel('Causa en una estatua de bronce.', [('el bronce', 'material'), ('la figura', 'formal'), ('el escultor', 'eficiente'), ('honrar a un héroe', 'final')], ['Cuatro causas.'], ['Material, formal, eficiente y final.']),
        opc('Para Aristóteles, la virtud ética es…', ['un hábito que consiste en el término medio entre dos vicios', 'el conocimiento de las Ideas', 'el placer'], 0, ['Valentía entre cobardía y temeridad.'], ['Término medio, hábito.']),
        opc('El cambio es, para Aristóteles, el paso de…', ['la potencia al acto', 'el ser al no ser', 'lo sensible a lo inteligible'], 0, ['La semilla es árbol en potencia.'], ['Potencia → acto.']),
    ],
    4: [
        opc('«Si fallor, sum» significa…', ['si me engaño, existo', 'pienso, luego existo', 'creo para comprender'], 0, ['Contra el escepticismo.'], ['Si me engaño, existo.']),
        opc('Para Agustín, el mal es…', ['privación de bien', 'una sustancia creada por Dios', 'una ilusión'], 0, ['Contra el maniqueísmo.'], ['Privación de bien.']),
        rel('Las dos ciudades.', [('ciudad de Dios', 'amor a Dios'), ('ciudad terrena', 'amor a sí mismo')], ['Sentido de la historia.'], ['Ciudad de Dios: amor a Dios; terrena: amor a sí.']),
    ],
    5: [
        num('¿Cuántas vías propone Tomás de Aquino para demostrar la existencia de Dios?', 5, ['A posteriori.'], ['Cinco.']),
        orden('Ordena la jerarquía de leyes.', ['Ley eterna', 'Ley natural', 'Ley humana (positiva)'], ['La natural participa de la eterna.'], ['Eterna → natural → humana.']),
        opc('Para Tomás, en las criaturas esencia y existencia…', ['son distintas; solo en Dios coinciden', 'son lo mismo', 'no existen'], 0, ['Distinción real.'], ['Son distintas.']),
    ],
    6: [
        orden('Ordena los niveles de la duda metódica.', ['Los sentidos engañan', 'No distinguimos sueño y vigilia', 'Genio maligno'], ['De menos a más radical.'], ['Sentidos → sueño → genio maligno.']),
        rel('Tipos de ideas en Descartes.', [('adventicias', 'parecen venir de fuera'), ('facticias', 'las construye la imaginación'), ('innatas', 'nacen con el pensamiento')], ['Sirena: facticia.'], ['Adventicias, facticias e innatas.']),
        vf('Reglas del método cartesiano:', [('evidencia', True), ('análisis', True), ('síntesis', True), ('enumeración', True), ('autoridad', False)], ['Discurso del método.'], ['Evidencia, análisis, síntesis y enumeración.']),
    ],
    7: [
        rel('¿Relación de ideas o cuestión de hecho?', [('2 + 2 = 4', 'relación de ideas'), ('mañana saldrá el sol', 'cuestión de hecho'), ('el triángulo tiene tres lados', 'relación de ideas'), ('el agua hierve a 100 °C', 'cuestión de hecho')], ['Las cuestiones de hecho son contingentes.'], ['Matemáticas: relaciones de ideas; mundo: cuestiones de hecho.']),
        opc('Para Hume, la idea de causalidad nace de…', ['la costumbre ante una conjunción constante', 'una conexión necesaria que vemos', 'una idea innata'], 0, ['No percibimos la necesidad.'], ['Costumbre o hábito.']),
        opc('La falacia naturalista consiste en…', ['pasar del «es» al «debe»', 'confundir causa y efecto', 'atacar a la persona'], 0, ['Guillotina de Hume.'], ['Deducir un deber de un hecho.']),
    ],
    8: [
        opc('El imperativo categórico manda…', ['de forma incondicionada: obra según una máxima universalizable', 'si quieres algo, haz esto', 'busca la felicidad'], 0, ['No hipotético.'], ['Mandato universal e incondicionado.']),
        rel('Facultad y elementos a priori.', [('sensibilidad', 'espacio y tiempo'), ('entendimiento', '12 categorías'), ('razón', 'ideas de alma, mundo y Dios')], ['Crítica de la razón pura.'], ['Sensibilidad, entendimiento y razón.']),
        opc('«Sapere aude» significa…', ['atrévete a saber', 'conócete a ti mismo', 'pienso, luego existo'], 0, ['Lema ilustrado.'], ['Atrévete a saber.']),
    ],
    9: [
        rel('¿Infraestructura o superestructura?', [('fuerzas productivas', 'infraestructura'), ('relaciones de producción', 'infraestructura'), ('derecho y Estado', 'superestructura'), ('religión', 'superestructura')], ['La base económica condiciona.'], ['Fuerzas y relaciones: infraestructura; derecho y religión: superestructura.']),
        opc('La plusvalía es…', ['el valor que crea el obrero y se apropia el capitalista', 'el salario', 'el precio de mercado'], 0, ['Explotación.'], ['Valor no pagado al trabajador.']),
        opc('Marx llama a la religión…', ['«el opio del pueblo»', '«la voluntad general»', '«el motor inmóvil»'], 0, ['Consuela y adormece.'], ['El opio del pueblo.']),
    ],
    10: [
        rel('¿Apolíneo o dionisíaco?', [('orden y razón', 'apolíneo'), ('vida e instinto', 'dionisíaco')], ['El nacimiento de la tragedia.'], ['Apolíneo orden; dionisíaco vida.']),
        vf('Propuestas de Nietzsche:', [('transmutación de los valores', True), ('voluntad de poder', True), ('eterno retorno', True), ('imperativo categórico', False)], ['El imperativo es de Kant.'], ['Transmutación, voluntad de poder, eterno retorno y superhombre.']),
        opc('«Dios ha muerto» significa…', ['la crisis de los valores absolutos de Occidente', 'una tesis científica', 'que hay que fundar otra religión'], 0, ['Nihilismo.'], ['Crisis de los valores absolutos.']),
    ],
    11: [
        opc('«Yo soy yo y mi circunstancia» es de…', ['Ortega y Gasset', 'Hannah Arendt', 'Unamuno'], 0, ['Meditaciones del Quijote.'], ['Ortega.']),
        rel('Une cada concepto.', [('raciovitalismo', 'Ortega'), ('banalidad del mal', 'Arendt'), ('perspectivismo', 'Ortega'), ('labor, trabajo y acción', 'Arendt')], ['Eichmann en Jerusalén.'], ['Raciovitalismo y perspectivismo: Ortega; banalidad del mal y acción: Arendt.']),
        opc('Para Ortega, la verdad es…', ['la suma de las perspectivas', 'una sola perspectiva privilegiada', 'inexistente'], 0, ['Perspectivismo.'], ['La suma de perspectivas.']),
    ],
    12: [
        rel('Une cada autora con su obra o idea.', [('Mary Wollstonecraft', 'Vindicación de los derechos de la mujer (1792)'), ('Olympe de Gouges', 'Declaración de los derechos de la mujer y la ciudadana (1791)'), ('Simone de Beauvoir', 'El segundo sexo (1949)')], ['Gouges, durante la Revolución francesa.'], ['Wollstonecraft, Gouges y Beauvoir.']),
        opc('Beauvoir sostiene que la mujer…', ['no nace, sino que llega a serlo (construcción social)', 'tiene una esencia fija', 'es inferior por naturaleza'], 0, ['Existencialismo.'], ['Se llega a ser mujer: no hay esencia fija.']),
        opc('Para Wollstonecraft, la aparente inferioridad de las mujeres se debe a…', ['una educación que las mantiene dependientes', 'la naturaleza', 'la religión exclusivamente'], 0, ['Misma razón.'], ['A la educación recibida.']),
    ],
}
