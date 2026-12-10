from ej import *

E = {
    1: [
        rel('Une cada elemento de la comunicación.', [('canal', 'el medio por el que viaja el mensaje'), ('código', 'el idioma o las señales que se usan'), ('emisor', 'quien envía el mensaje'), ('receptor', 'quien lo recibe')],
            ['El canal puede ser el aire o el papel.'], ['Canal: el medio.', 'Código: el idioma.', 'Emisor: envía.', 'Receptor: recibe.']),
        rel('¿Registro formal o informal?', [('Estimado señor director:', 'formal'), ('¡Qué pasa, tío!', 'informal'), ('Le ruego que me disculpe.', 'formal'), ('Nos vemos luego, ¿vale?', 'informal')],
            ['Formal: con desconocidos o por escrito oficial.'], ['«Estimado», «le ruego»: formal.', '«tío», «vale»: informal.']),
        vf('Las lenguas de España…', [('Además del castellano hay otras lenguas oficiales.', True), ('El acento de Murcia es peor que otros.', False), ('El catalán, el gallego y el euskera son lenguas de España.', True)],
           ['Ningún acento es mejor que otro.'], ['Hay varias lenguas oficiales.', 'Todos los acentos valen lo mismo.']),
    ],
    2: [
        orden('Ordena las partes de una exposición oral.', ['Introducción', 'Desarrollo', 'Conclusión'], ['Presenta, explica, cierra.'], ['Introducción, desarrollo y conclusión.']),
        opc('En un debate, ¿qué intervención está mejor construida?', ['Creo que hay que reciclar porque ahorramos materiales; por ejemplo, el vidrio se puede fundir muchas veces.', 'Reciclar mola.', 'Tú no tienes razón.'], 0,
            ['Opinión + razón + ejemplo.'], ['La primera da opinión, razón y ejemplo.']),
        vf('La escucha activa consiste en…', [('mirar a quien habla', True), ('preparar mi respuesta sin atender', False), ('hacer preguntas sobre lo que dice', True)], ['Escuchar de verdad.'], ['Mirar, atender y preguntar.']),
    ],
    3: [
        opc('<p><i>Las abejas son imprescindibles. Polinizan muchas plantas que comemos. Además, producen miel y cera. Sin ellas, habría menos frutas y verduras.</i></p>¿Cuál es la idea principal?', ['Las abejas son imprescindibles', 'Las abejas producen cera', 'Hay frutas y verduras'], 0,
            ['La principal es la más general; las demás la explican.'], ['La primera frase resume el texto; las otras son ideas secundarias.']),
        opc('<p><i>Lucas miró el cielo gris, suspiró y guardó el balón en el armario.</i></p>¿Qué podemos inferir?', ['Que no podrá jugar porque va a llover', 'Que Lucas odia el fútbol', 'Que es de noche'], 0,
            ['Une las pistas: cielo gris + guarda el balón.'], ['El cielo gris sugiere lluvia y guardar el balón, que no jugará.']),
        opc('Un buen resumen…', ['cuenta lo esencial con tus palabras y es más corto', 'copia frases del texto', 'añade tu opinión'], 0, ['Resumir no es copiar.'], ['Lo esencial, con tus palabras y breve.']),
    ],
    4: [
        orden('Ordena los conectores de un texto.', ['Primero', 'Después', 'Además', 'Por último'], ['¿Cuál cierra el texto?'], ['Primero, después, además, por último.']),
        rel('Une cada texto con su rasgo.', [('instructivo', 'pasos numerados'), ('descriptivo', 'muchos adjetivos'), ('narrativo', 'planteamiento, nudo y desenlace'), ('expositivo', 'explica un tema con datos')],
            ['Instruir = dar instrucciones.'], ['Instructivo: pasos.', 'Descriptivo: adjetivos.', 'Narrativo: partes del relato.', 'Expositivo: explica datos.']),
        opc('El conector «sin embargo» sirve para…', ['oponer una idea a otra', 'añadir una idea', 'ordenar en el tiempo'], 0, ['Es como «pero».'], ['Expresa oposición.']),
    ],
    5: [
        rel('¿Información, opinión o publicidad?', [('El ayuntamiento abrirá la biblioteca el lunes.', 'información'), ('Creo que la biblioteca debería abrir más horas.', 'opinión'), ('¡Compra ya la mochila más chula del mundo!', 'publicidad')],
            ['La publicidad quiere que compres.'], ['Hecho comprobable: información.', '«Creo que»: opinión.', 'Quiere vender: publicidad.']),
        vf('Una fuente fiable…', [('tiene autor conocido', True), ('tiene fecha', True), ('dice algo que ninguna otra fuente confirma', False)], ['Compara con otras fuentes.'], ['Autor, fecha y otras fuentes que lo confirman.']),
        opc('Una noticia responde a…', ['qué, quién, cuándo, dónde, cómo y por qué', 'solo quién', 'tu opinión'], 0, ['Las 6 preguntas.'], ['Las seis preguntas del periodismo.']),
    ],
    6: [
        rel('En «Ayer compré estos libros muy bonitos», ¿qué es cada palabra?', [('Ayer', 'adverbio'), ('estos', 'determinante demostrativo'), ('libros', 'sustantivo'), ('bonitos', 'adjetivo')],
            ['El adverbio no cambia de forma.'], ['Ayer: adverbio de tiempo.', 'estos: demostrativo.', 'libros: sustantivo.', 'bonitos: adjetivo.']),
        opc('«Felicidad» es un sustantivo…', ['abstracto', 'concreto', 'propio'], 0, ['No se puede ver ni tocar.'], ['No se percibe con los sentidos: abstracto.']),
        vf('¿Es una palabra invariable?', [('y (conjunción)', True), ('con (preposición)', True), ('casa', False), ('lejos (adverbio)', True)], ['Invariable: no cambia de género ni número.'], ['Conjunción, preposición y adverbio no cambian.', 'casa → casas: variable.']),
    ],
    7: [
        huecos('En «cantábamos», la raíz es [[cant]] y la desinencia es [[ábamos|abamos]].', ['Quita la terminación del infinitivo cantar.'], ['cant- es la raíz; -ábamos, la desinencia.']),
        rel('Une cada forma con su modo.', [('canto', 'indicativo'), ('ojalá cante', 'subjuntivo'), ('¡canta!', 'imperativo')], ['Indicativo: hechos; subjuntivo: deseos.'], ['canto: indicativo.', 'ojalá cante: subjuntivo.', '¡canta!: imperativo.']),
        rel('Une cada forma no personal.', [('cantar', 'infinitivo'), ('cantando', 'gerundio'), ('cantado', 'participio')], ['-ndo: gerundio.'], ['cantar: infinitivo.', 'cantando: gerundio.', 'cantado: participio.']),
    ],
    8: [
        huecos('En «Mañana iremos al museo de Cartagena», el sujeto omitido es [[nosotros|nosotras]].', ['Mira la persona del verbo «iremos».'], ['iremos: 1.ª persona del plural → nosotros.']),
        opc('En «A mi prima le encantan los perros», el sujeto es…', ['los perros', 'mi prima', 'le'], 0, ['¿Qué encanta? Concuerda con el verbo (encantan, plural).'], ['Lo que encanta son «los perros»: sujeto (plural como encantan).']),
        opc('¿Qué enunciado NO es una oración?', ['¡Buenos días!', 'Hace frío.', 'Juan estudia.'], 0, ['Una oración tiene verbo.'], ['«¡Buenos días!» no tiene verbo: es una frase.']),
    ],
    9: [
        opc('«Banco» (para sentarse / para guardar dinero) es una palabra…', ['polisémica', 'antónima', 'compuesta'], 0, ['Una palabra, varios significados.'], ['Polisémica.']),
        rel('Une cada palabra con su prefijo o sufijo.', [('deshacer', 'prefijo des-'), ('panadero', 'sufijo -ero'), ('releer', 'prefijo re-'), ('casita', 'sufijo -ita')], ['Prefijo delante, sufijo detrás.'], ['des- y re-: prefijos.', '-ero e -ita: sufijos.']),
        opc('¿Qué palabra NO es de la familia de «mar»?', ['marrón', 'marinero', 'marítimo'], 0, ['Comparten el lexema mar- con el mismo significado.'], ['marrón empieza igual pero no tiene que ver con el mar.']),
    ],
    10: [
        rel('¿Por qué lleva tilde?', [('camión', 'aguda acabada en n'), ('árbol', 'llana no acabada en vocal, n ni s'), ('música', 'esdrújula')], ['Busca la sílaba tónica.'], ['ca-MIÓN: aguda en n.', 'ÁR-bol: llana en l.', 'MÚ-si-ca: esdrújula.']),
        opc('¿Cuál está mal escrita?', ['examén', 'examen', 'exámenes'], 0, ['«examen» es llana acabada en n.'], ['e-XA-men: llana acabada en n → sin tilde.', 'exámenes es esdrújula: con tilde.']),
        opc('¿Dónde va bien la coma?', ['Compré pan, leche, huevos y fruta.', 'Compré, pan leche huevos y fruta.', 'Compré pan leche, huevos, y, fruta.'], 0, ['La coma separa los elementos de una lista.'], ['Coma entre elementos y «y» antes del último.']),
    ],
    11: [
        opc('«Yo nunca había visto el mar hasta aquel verano…» Está contado por un narrador en…', ['primera persona', 'tercera persona', 'segunda persona'], 0, ['Usa «yo».'], ['Narrador protagonista, 1.ª persona.']),
        rel('Une cada tipo de relato.', [('fábula', 'animales y moraleja'), ('leyenda', 'relato tradicional ligado a un lugar'), ('novela', 'relato largo con muchos capítulos')], ['La leyenda tiene algo de verdad y mucho de fantasía.'], ['Fábula: moraleja.', 'Leyenda: lugar real.', 'Novela: larga.']),
        opc('En un texto teatral, cada vez que entra o sale un personaje empieza una nueva…', ['escena', 'estrofa', 'rima'], 0, ['Los actos se dividen en…'], ['Escena.']),
    ],
    12: [
        num('¿Cuántas sílabas métricas tiene el verso «<i>la luna vino a la fragua</i>»? (en «vino a» hay sinalefa)', 8,
            ['Cuenta: la-lu-na-vi-noa-la-fra-gua.', 'Llana: no se suma ni se resta.'], ['la-lu-na-vi-no a-la-fra-gua.', 'Con la sinalefa «no a» son 8 sílabas.']),
        opc('«El viento cantaba entre los pinos» es una…', ['personificación', 'comparación', 'rima'], 0, ['El viento hace algo propio de personas.'], ['Cantar es de personas: personificación.']),
        rel('¿Qué rima tienen?', [('luna / cuna', 'consonante'), ('casa / mapa', 'asonante')], ['Consonante: coinciden vocales y consonantes desde la vocal tónica.'], ['l-UNA / c-UNA: coinciden todas las letras → consonante.', 'c-A-s-A / m-A-p-A: solo coinciden las vocales → asonante.']),
    ],
}
