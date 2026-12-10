from ej import *

E = {
    2: [
        orden('Ordena los niveles de organización.', ['Célula', 'Tejido', 'Órgano', 'Aparato o sistema', 'Organismo'], ['De lo pequeño a lo grande.'], ['Célula → tejido → órgano → aparato → organismo.']),
        vf('¿Es uno de los cuatro tejidos animales?', [('epitelial', True), ('conectivo', True), ('muscular', True), ('nervioso', True), ('vegetal', False)], ['Son cuatro.'], ['Epitelial, conectivo, muscular y nervioso.']),
        opc('El orgánulo que obtiene energía de la glucosa es…', ['la mitocondria', 'el ribosoma', 'el núcleo'], 0, ['Respiración celular.'], ['La mitocondria.']),
    ],
    3: [
        num('Energía de una ración con <b>30 g de hidratos</b>, <b>10 g de proteínas</b> y <b>5 g de grasas</b> (kcal).', 205, ['Hidratos y proteínas 4 kcal/g; grasas 9.'], ['30·4 = 120; 10·4 = 40; 5·9 = 45.', '120 + 40 + 45 = 205 kcal.'], u='kcal'),
        opc('Alimentación y nutrición: ¿cuál es voluntaria?', ['la alimentación', 'la nutrición', 'las dos'], 0, ['Elegir qué comes.'], ['La alimentación.']),
        vf('Base de la dieta mediterránea:', [('aceite de oliva', True), ('legumbres', True), ('bollería industrial', False), ('fruta y verdura', True)], ['Lo de cada día.'], ['Aceite, verduras, legumbres, fruta, pescado y cereales.']),
    ],
    4: [
        orden('Ordena el recorrido del alimento.', ['Boca', 'Faringe', 'Esófago', 'Estómago', 'Intestino delgado', 'Intestino grueso'], ['El estómago va tras el esófago.'], ['Boca → faringe → esófago → estómago → intestino delgado → grueso.']),
        opc('La absorción de nutrientes ocurre sobre todo en…', ['el intestino delgado', 'el estómago', 'el esófago'], 0, ['Vellosidades.'], ['El intestino delgado.']),
        vf('¿Glándula aneja al tubo digestivo?', [('hígado', True), ('páncreas', True), ('glándulas salivales', True), ('riñón', False)], ['El riñón es del aparato urinario.'], ['Salivales, hígado y páncreas.']),
    ],
    5: [
        rel('Une cada componente de la sangre.', [('glóbulos rojos', 'transportan O₂'), ('glóbulos blancos', 'defensa'), ('plaquetas', 'coagulación'), ('plasma', 'parte líquida')], ['Hemoglobina en los rojos.'], ['Rojos O₂, blancos defensa, plaquetas coagulación, plasma líquido.']),
        opc('En la inspiración, el diafragma…', ['baja y entra aire', 'sube y sale aire', 'no se mueve'], 0, ['Aumenta el volumen del tórax.'], ['Baja y entra aire.']),
        num('¿Cuántas cavidades tiene el corazón humano?', 4, ['2 aurículas y…'], ['2 aurículas + 2 ventrículos = 4.']),
    ],
    6: [
        orden('Ordena el recorrido de la orina.', ['Riñones', 'Uréteres', 'Vejiga', 'Uretra'], ['La vejiga almacena.'], ['Riñones → uréteres → vejiga → uretra.']),
        orden('Ordena los procesos en la nefrona.', ['Filtración', 'Reabsorción', 'Secreción'], ['Primero se filtra.'], ['Filtración → reabsorción → secreción.']),
        num('Los riñones filtran unos 180 L al día y producen 1,5 L de orina. ¿Cuántos litros se reabsorben?', 178.5, ['Resta.'], ['180 − 1,5 = 178,5 L.'], tol=0.01, u='L'),
    ],
    7: [
        rel('Une cada parte de la neurona.', [('dendritas', 'reciben el impulso'), ('axón', 'conduce el impulso'), ('sinapsis', 'conexión entre neuronas')], ['El axón es la prolongación larga.'], ['Dendritas, axón y sinapsis.']),
        opc('Retirar la mano de algo que quema es un acto…', ['reflejo, controlado por la médula', 'voluntario, del cerebro', 'hormonal'], 0, ['Rápido e involuntario.'], ['Reflejo (médula espinal).']),
        rel('¿SNC o SNP?', [('encéfalo', 'SNC'), ('médula espinal', 'SNC'), ('nervios motores', 'SNP')], ['Central: protegido por huesos.'], ['Encéfalo y médula: SNC; nervios: SNP.']),
    ],
    8: [
        rel('Une cada hormona.', [('insulina', 'baja la glucosa en sangre'), ('adrenalina', 'prepara para luchar o huir'), ('hormona del crecimiento', 'crecimiento de huesos y tejidos')], ['Insulina: páncreas.'], ['Insulina, adrenalina, crecimiento.']),
        num('¿Cuántos huesos tiene el esqueleto adulto?', 206, ['Más de 200.'], ['206 huesos.']),
        opc('Bíceps y tríceps son músculos…', ['antagonistas', 'involuntarios', 'del corazón'], 0, ['Uno flexiona, el otro extiende.'], ['Antagonistas.']),
    ],
    9: [
        num('¿Cuántos cromosomas tiene un gameto humano?', 23, ['La mitad de 46.'], ['23.']),
        orden('Ordena.', ['Ovulación', 'Fecundación en la trompa', 'Cigoto', 'Implantación en el útero'], ['Cigoto: primera célula.'], ['Ovulación → fecundación → cigoto → implantación.']),
        opc('El único método que además previene las ITS es…', ['el preservativo', 'la píldora', 'el DIU'], 0, ['Barrera.'], ['El preservativo.']),
    ],
    10: [
        rel('¿Infecciosa o no infecciosa?', [('gripe', 'infecciosa'), ('diabetes tipo 1', 'no infecciosa'), ('tuberculosis', 'infecciosa'), ('infarto', 'no infecciosa')], ['¿La causa un patógeno?'], ['Gripe y tuberculosis infecciosas; diabetes e infarto no.']),
        opc('Una vacuna…', ['crea inmunidad sin pasar la enfermedad', 'cura infecciones de bacterias', 'es un antibiótico'], 0, ['Memoria inmunitaria.'], ['Inmunidad sin pasar la enfermedad.']),
        opc('Los anticuerpos forman parte de la respuesta…', ['específica', 'inespecífica', 'de barrera'], 0, ['Contra un antígeno concreto.'], ['Específica.']),
    ],
}
