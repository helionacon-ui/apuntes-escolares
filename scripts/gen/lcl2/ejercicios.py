from ej import *

E = {
    1: [
        num('Hablantes de español en el mundo (millones, aprox.).', 600, ['Casi 500 nativos.'], ['≈ 600 millones.'], tol=30, u='millones'),
        rel('Tipo de variedad.', [('el español del siglo XV', 'diacrónica'), ('el habla de Murcia', 'diatópica'), ('el habla según el nivel cultural', 'diastrática'), ('hablar con un amigo o en una entrevista', 'diafásica')], ['Diafásica: situación.'], ['Diacrónica, diatópica, diastrática y diafásica.']),
        opc('La adecuación consiste en…', ['ajustar el texto a la situación comunicativa', 'usar siempre registro culto', 'no cometer faltas'], 0, ['No hay variedades «mejores».'], ['Ajustarse a la situación.']),
    ],
    2: [
        rel('Posición de la tesis.', [('al principio', 'estructura analizante (deductiva)'), ('al final', 'estructura sintetizante (inductiva)'), ('al principio y al final', 'estructura encuadrada')], ['Analizante: de la tesis a los argumentos.'], ['Analizante, sintetizante y encuadrada.']),
        vf('Un buen resumen…', [('ocupa entre ¼ y ⅓ del texto', True), ('va en tercera persona', True), ('empieza con «el autor dice»', False), ('copia frases del texto', False)], ['Objetivo y propio.'], ['¼–⅓, tercera persona, sin copiar.']),
        opc('El tema se formula como…', ['una frase nominal breve con asunto y enfoque', 'un resumen largo', 'una pregunta'], 0, ['10–15 palabras.'], ['Frase nominal breve.']),
    ],
    3: [
        rel('Tipo de argumento.', [('«Según la OMS…»', 'autoridad'), ('«El 40 % de los jóvenes…»', 'datos'), ('«Como un coche sin gasolina…»', 'analogía'), ('«Algunos dirán que…, pero…»', 'refutación')], ['Analogía: comparación.'], ['Autoridad, datos, analogía y refutación.']),
        rel('Falacia.', [('«No le hagas caso, es un ignorante»', 'ad hominem'), ('«O prohibimos los móviles o fracasa la educación»', 'falso dilema'), ('«Todo el mundo lo hace»', 'apelación a la mayoría')], ['Ad hominem: contra la persona.'], ['Ad hominem, falso dilema y mayoría.']),
        vf('Géneros periodísticos de opinión:', [('editorial', True), ('columna', True), ('carta al director', True), ('noticia', False)], ['La noticia informa.'], ['Editorial, artículo, columna y carta.']),
    ],
    4: [
        rel('Mecanismo de cohesión.', [('«Vi a Luis. Lo saludé.»', 'anáfora'), ('«Te diré esto: no vengas.»', 'catáfora'), ('«Aquí hace frío.»', 'deixis'), ('«Ana estudia Derecho; Pedro, Medicina.»', 'elipsis')], ['Catáfora: anticipa.'], ['Anáfora, catáfora, deixis y elipsis.']),
        rel('Sustitución léxica.', [('perro → animal', 'hiperónimo'), ('automóvil → coche', 'sinónimo'), ('flor → rosa', 'hipónimo')], ['Hiperónimo: más general.'], ['Hiperónimo, sinónimo e hipónimo.']),
        rel('Tipo de marcador.', [('además', 'adición'), ('sin embargo', 'oposición'), ('por tanto', 'consecuencia'), ('porque', 'causa')], ['Conectores.'], ['Adición, oposición, consecuencia y causa.']),
    ],
    5: [
        rel('Procedimiento de formación.', [('marino', 'derivación'), ('sacacorchos', 'composición'), ('enrojecer', 'parasíntesis'), ('ovni', 'acrónimo')], ['Parasíntesis: prefijo y sufijo a la vez.'], ['Derivación, composición, parasíntesis y acrónimo.']),
        rel('¿Préstamo o calco?', [('wifi', 'préstamo'), ('rascacielos', 'calco')], ['Calco: se traduce la estructura (skyscraper).'], ['wifi préstamo; rascacielos calco.']),
        opc('Al definir un verbo en contexto, la definición debe…', ['empezar por un infinitivo', 'empezar por un sustantivo', 'usar la misma palabra'], 0, ['Misma categoría.'], ['Infinitivo.']),
    ],
    6: [
        opc('En «El libro que me dejaste», «que» es…', ['pronombre relativo', 'conjunción', 'interrogativo'], 0, ['Sustituible por «el cual».'], ['Pronombre relativo.']),
        opc('En «Dijo que vendría», «que» es…', ['conjunción', 'pronombre relativo', 'determinante'], 0, ['No tiene antecedente ni función.'], ['Conjunción completiva.']),
        vf('Formas no personales del verbo:', [('infinitivo', True), ('gerundio', True), ('participio', True), ('imperativo', False)], ['No marcan persona.'], ['Infinitivo, gerundio y participio.']),
    ],
    7: [
        rel('Función de lo subrayado.', [('«Regalé flores <b>a mi madre</b>»', 'CI'), ('«Confío <b>en ti</b>»', 'C. de régimen'), ('«Llegó <b>cansado</b>»', 'complemento predicativo'), ('«Es <b>médico</b>»', 'atributo')], ['El predicativo concuerda con el sujeto.'], ['CI, CRég, CPvo y atributo.']),
        rel('Valor de «se».', [('«Se peina.»', 'reflexivo (CD)'), ('«Se venden pisos.»', 'pasiva refleja'), ('«Se vive bien aquí.»', 'impersonal'), ('«Se lo di.»', 'variante de «le» (CI)')], ['Pasiva refleja: el verbo concuerda.'], ['Reflexivo, pasiva refleja, impersonal y variante de le.']),
        opc('«Ayer llovió mucho» es una oración…', ['impersonal', 'pasiva', 'reflexiva'], 0, ['Verbo meteorológico.'], ['Impersonal.']),
    ],
    8: [
        rel('Función de la subordinada sustantiva.', [('«Me gusta <b>que vengas</b>»', 'sujeto'), ('«Quiero <b>que vengas</b>»', 'CD'), ('«Me alegro <b>de que vengas</b>»', 'C. de régimen'), ('«Tengo ganas <b>de que vengas</b>»', 'CN')], ['Prueba: sustituir por «eso».'], ['Sujeto, CD, CRég y CN.']),
        rel('Coordinada.', [('«Estudia y trabaja.»', 'copulativa'), ('«¿Vienes o te quedas?»', 'disyuntiva'), ('«Quise ir, pero no pude.»', 'adversativa'), ('«Unos ríen, otros lloran.»', 'distributiva')], ['Fíjate en el nexo.'], ['Copulativa, disyuntiva, adversativa y distributiva.']),
        opc('En «Preguntó si había clase», la subordinada es…', ['sustantiva de CD (interrogativa indirecta)', 'condicional', 'de relativo'], 0, ['«si» interrogativo.'], ['Sustantiva de CD.']),
    ],
    9: [
        opc('«Los alumnos, que estaban cansados, se fueron» es una relativa…', ['explicativa (entre comas)', 'especificativa', 'sustantivada'], 0, ['Afecta a todos los alumnos.'], ['Explicativa.']),
        opc('En «Quien avisa no es traidor», la relativa funciona como…', ['sujeto (relativa sin antecedente)', 'CN', 'CD'], 0, ['Relativa libre.'], ['Sujeto.']),
        rel('Construcción adverbial.', [('«Aunque llueva, iré.»', 'concesiva'), ('«Si estudias, aprobarás.»', 'condicional'), ('«Vine para verte.»', 'final'), ('«Habló tanto que se quedó afónico.»', 'consecutiva')], ['tanto… que.'], ['Concesiva, condicional, final y consecutiva.']),
    ],
    10: [
        rel('Une cada libro de Miguel Hernández con su tema.', [('El rayo que no cesa (1936)', 'amor y pena'), ('Vientos del pueblo (1937)', 'poesía de guerra comprometida')], ['Sonetos en El rayo.'], ['El rayo: amor y pena; Vientos: guerra.']),
        num('¿Cuántos versos tiene un soneto?', 14, ['Dos cuartetos y dos tercetos.'], ['14 endecasílabos.']),
        opc('Miguel Hernández nació en…', ['Orihuela', 'Granada', 'Murcia'], 0, ['Alicante.'], ['Orihuela (1910).']),
    ],
    11: [
        rel('Símbolo en La casa de Bernarda Alba.', [('bastón', 'autoridad de Bernarda'), ('verde (vestido de Adela)', 'rebeldía y deseo'), ('agua y sed', 'deseo reprimido'), ('caballo', 'fuerza sexual, masculina')], ['Adela rompe el bastón.'], ['Bastón, verde, agua y caballo.']),
        num('¿Cuántos actos tiene la obra?', 3, ['Drama rural.'], ['Tres.']),
        opc('El subtítulo de la obra es…', ['Drama de mujeres en los pueblos de España', 'Tragedia en tres actos y seis cuadros', 'Comedia de costumbres'], 0, ['Solo personajes femeninos en escena.'], ['Drama de mujeres en los pueblos de España.']),
    ],
    12: [
        rel('Une cada novela con su autor y rasgo.', [('Nada (1945)', 'Carmen Laforet, premio Nadal'), ('Crónica de una muerte anunciada (1981)', 'García Márquez, estructura circular')], ['Andrea en Barcelona.'], ['Laforet y García Márquez.']),
        opc('En Crónica de una muerte anunciada, el final se conoce…', ['desde la primera línea (prolepsis)', 'en el último capítulo', 'nunca'], 0, ['Estructura circular.'], ['Desde el principio.']),
        opc('En Nada, la narradora es…', ['Andrea, en primera persona', 'un narrador omnisciente', 'la abuela'], 0, ['Recuerda su año en Barcelona.'], ['Andrea, en primera persona.']),
    ],
}
