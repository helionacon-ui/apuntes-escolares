from ej import *

E = {
    1: [
        huecos('Ana escribe una carta a su abuelo. Ana es el [[emisor]], la carta es el [[mensaje]] y el abuelo es el [[receptor]].',
               ['El emisor envía; el receptor recibe.'], ['Quien escribe: emisor.', 'Lo que se dice: mensaje.', 'Quien lo recibe: receptor.'], sel=True),
        rel('¿Comunicación verbal o no verbal?', [('una señal de tráfico', 'no verbal'), ('una conversación', 'verbal'), ('un gesto de «ven»', 'no verbal'), ('una carta', 'verbal')],
            ['Verbal = con palabras.'], ['Señal y gesto: no verbal.', 'Conversación y carta: verbal (con palabras).']),
        opc('¿Cómo saludarías a la directora del colegio?', ['Buenos días, ¿cómo está usted?', '¡Qué pasa, tía!', 'Eh, tú.'], 0,
            ['No hablamos igual a un amigo que a una persona adulta que conocemos poco.'], ['Con la directora usamos un registro formal: «buenos días», «usted».']),
    ],
    2: [
        orden('Ordena las partes de una exposición oral.', ['Saludo y digo de qué voy a hablar', 'Explico las ideas en orden', 'Resumo y doy las gracias'],
              ['Una exposición tiene inicio, desarrollo y final.'], ['Inicio: saludo y tema.', 'Desarrollo: las ideas.', 'Final: resumen y gracias.']),
        vf('Para escuchar bien…', [('Miro a quien habla.', True), ('Interrumpo si se me ocurre algo.', False), ('Levanto la mano para pedir el turno.', True)],
           ['Escuchar es respetar.'], ['Miramos, no interrumpimos y pedimos turno.']),
        orden('Ordena las palabras que usamos para contar algo en orden.', ['Primero', 'Después', 'Al final'], ['¿Qué palabra abre la historia?'], ['Primero, después, al final.']),
    ],
    3: [
        opc('<p><i>Marta se puso el abrigo, cogió el paraguas y salió corriendo hacia el autobús.</i></p>¿Qué tiempo hacía probablemente?', ['Llovía y hacía frío', 'Hacía mucho calor', 'Era de noche en verano'], 0,
            ['Es una pregunta de inferencia: no lo dice, pero hay pistas.', '¿Para qué sirve un paraguas?'], ['Abrigo → frío. Paraguas → lluvia.', 'Deducimos que llovía y hacía frío.']),
        opc('<p><i>Los delfines son mamíferos marinos. Respiran aire, por eso suben a la superficie. Viven en grupo y se comunican con sonidos.</i></p>¿Cuál es la idea principal?', ['Cómo son y cómo viven los delfines', 'Los delfines hacen ruido', 'El mar es grande'], 0,
            ['La idea principal resume todo el texto.'], ['Todo el texto habla de cómo son y cómo viven los delfines.']),
        opc('¿Por qué los delfines suben a la superficie (mismo texto)?', ['Porque respiran aire', 'Porque tienen frío', 'Para jugar'], 0, ['Es una pregunta literal: está en el texto.'], ['«Respiran aire, por eso suben a la superficie».']),
    ],
    4: [
        rel('Une cada texto con su tipo.', [('Había una vez un gato que…', 'narración'), ('Mi perro es grande, peludo y marrón.', 'descripción'), ('1. Bate los huevos. 2. Añade la harina.', 'instrucciones')],
            ['Narrar = contar; describir = cómo es; instruir = pasos.'], ['Contar hechos: narración.', 'Cómo es: descripción.', 'Pasos: instrucciones.']),
        orden('Ordena los pasos para escribir un texto.', ['Planificar', 'Escribir un borrador', 'Revisar', 'Pasar a limpio'], ['Primero se piensa qué decir.'], ['Planificar, borrador, revisar y pasar a limpio.']),
        opc('En una descripción usamos sobre todo…', ['adjetivos', 'números', 'signos de pregunta'], 0, ['Dicen cómo es algo.'], ['Los adjetivos (grande, suave…) describen.']),
    ],
    5: [
        orden('Ordena las partes de una carta.', ['Fecha', 'Saludo', 'Cuerpo', 'Despedida', 'Firma'], ['Arriba va la fecha.'], ['Fecha, saludo, cuerpo, despedida y firma.']),
        rel('Une cada parte de la noticia.', [('titular', 'frase corta y llamativa'), ('entradilla', 'resumen de lo más importante'), ('cuerpo', 'todos los detalles')],
            ['El titular va en letras grandes.'], ['Titular: llama la atención.', 'Entradilla: resume.', 'Cuerpo: detalles.']),
        vf('En internet…', [('Doy mi dirección a cualquiera.', False), ('Pido ayuda a un adulto si algo me hace sentir mal.', True), ('No comparto mis contraseñas.', True)],
           ['Tus datos personales son tuyos.'], ['Nunca damos datos personales ni contraseñas.', 'Si algo nos preocupa, avisamos a un adulto.']),
    ],
    6: [
        rel('En «Mi hermano pequeño juega», ¿qué es cada palabra?', [('Mi', 'determinante'), ('hermano', 'sustantivo'), ('pequeño', 'adjetivo'), ('juega', 'verbo')],
            ['El determinante va delante del sustantivo.'], ['Mi: determinante posesivo.', 'hermano: sustantivo.', 'pequeño: adjetivo.', 'juega: verbo.']),
        opc('En «<b>Ella</b> canta muy bien», «ella» es…', ['un pronombre personal', 'un adjetivo', 'un verbo'], 0, ['Sustituye a un nombre.'], ['«Ella» sustituye al nombre de una chica: pronombre personal.']),
        huecos('Completa con el adjetivo concordando: «las flores [[rojas]]».', ['Femenino y plural, como «las flores».'], ['flores: femenino plural → rojas.']),
    ],
    7: [
        txt('Escribe el infinitivo de «<b>comíamos</b>».', ['comer'], ['El infinitivo acaba en -ar, -er o -ir.'], ['comíamos viene de comer (2.ª conjugación).']),
        rel('Une cada verbo con su tiempo.', [('cantaré', 'futuro'), ('canto', 'presente'), ('canté', 'pasado')], ['Piensa en ayer, hoy y mañana.'], ['cantaré: futuro.', 'canto: presente.', 'canté: pasado.']),
        opc('«Nosotros corremos»: ¿qué persona y número?', ['1.ª persona del plural', '3.ª persona del singular', '2.ª persona del plural'], 0, ['Nosotros = yo y otros.'], ['Nosotros: 1.ª persona, plural.']),
    ],
    8: [
        huecos('En «Los niños de 4.º preparan una obra», el sujeto es «[[Los niños de 4.º|los niños de 4º]]».', ['Pregunta al verbo: ¿quién prepara?'], ['¿Quién prepara una obra? Los niños de 4.º: es el sujeto.']),
        rel('Une cada oración con su clase.', [('¿Vienes mañana?', 'interrogativa'), ('¡Qué sorpresa!', 'exclamativa'), ('Cierra la puerta.', 'imperativa'), ('Hoy hace sol.', 'enunciativa')],
            ['Mira los signos y la intención.'], ['Pregunta: interrogativa.', 'Emoción: exclamativa.', 'Orden: imperativa.', 'Cuenta algo: enunciativa.']),
        opc('¿Qué oración tiene bien la concordancia?', ['Mis amigas juegan.', 'Mis amigas juega.', 'Mi amigas juegan.'], 0, ['Sujeto y verbo concuerdan en número.'], ['amigas (plural) → juegan (plural).']),
    ],
    9: [
        rel('Une cada palabra con su sinónimo.', [('contento', 'alegre'), ('empezar', 'comenzar'), ('rápido', 'veloz')], ['Sinónimo: significa lo mismo.'], ['contento = alegre.', 'empezar = comenzar.', 'rápido = veloz.']),
        txt('Escribe el antónimo de «<b>hacer</b>» usando el prefijo des-.', ['deshacer'], ['des- significa lo contrario.'], ['des + hacer = deshacer.']),
        orden('Ordena alfabéticamente.', ['abeja', 'árbol', 'barco', 'barro', 'cuna'], ['Si empiezan igual, mira la segunda letra (y la tercera…).'], ['abeja y árbol: b antes que r.', 'barco y barro: c antes que r.', 'Al final cuna.']),
    ],
    10: [
        rel('Clasifica cada palabra.', [('canción', 'aguda'), ('lápiz', 'llana'), ('pájaro', 'esdrújula')], ['Busca la sílaba que suena más fuerte.'], ['can-CIÓN: aguda.', 'LÁ-piz: llana.', 'PÁ-ja-ro: esdrújula.']),
        opc('¿Qué palabra debe llevar tilde?', ['murcielago → murciélago', 'mesa', 'reloj'], 0, ['Las esdrújulas siempre llevan tilde.'], ['mur-CIÉ-la-go es esdrújula: lleva tilde.']),
        huecos('Completa: «Ayer jug[[aba]]mos en el ca[[mp]]o».', ['-aba siempre con b.', 'Antes de p, m.'], ['jugábamos: -aba con b (y tilde por esdrújula).', 'campo: m antes de p.'], sel=True, extra=['ava', 'np']),
    ],
    11: [
        orden('Ordena las partes de un relato.', ['Planteamiento: se presentan los personajes', 'Nudo: aparece el problema', 'Desenlace: se resuelve'], ['Primero conocemos a los personajes.'], ['Planteamiento, nudo y desenlace.']),
        opc('Un relato corto con animales que hablan y termina con una enseñanza es…', ['una fábula', 'una leyenda', 'una noticia'], 0, ['La enseñanza se llama moraleja.'], ['Animales + moraleja: fábula.']),
        opc('El personaje principal de una historia se llama…', ['protagonista', 'narrador', 'lector'], 0, ['Es el más importante.'], ['Protagonista: el principal.']),
    ],
    12: [
        num('<p><i>En el mar azul<br>nada un pez feliz,<br>salta y salta al sol<br>y me hace reír.</i></p>¿Cuántos versos tiene?', 4, ['Cada línea es un verso.'], ['Hay 4 líneas: 4 versos (una estrofa).']),
        opc('En el poema anterior, ¿qué palabras riman?', ['feliz y reír', 'mar y sol', 'pez y salta'], 0, ['Mira el final de los versos 2 y 4.'], ['feliz / reír terminan con el sonido «-i»: riman.']),
        opc('En el teatro, las indicaciones entre paréntesis que dicen cómo actuar se llaman…', ['acotaciones', 'estrofas', 'rimas'], 0, ['No se dicen en voz alta.'], ['Son las acotaciones.']),
    ],
}
