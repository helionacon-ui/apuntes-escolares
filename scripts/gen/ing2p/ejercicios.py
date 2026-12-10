from ej import *

E = {
    1: [
        rel('Une cada frase en inglés con lo que significa.', [('Hello!', '¡Hola!'), ('Goodbye!', '¡Adiós!'), ('How are you?', '¿Cómo estás?'), ("I'm fine.", 'Estoy bien.')],
            ['Hello y Goodbye son saludos.'], ['Hello = hola.', 'Goodbye = adiós.', 'How are you? = ¿cómo estás?', "I'm fine = estoy bien."]),
        opc("Te preguntan <b>«What's your name?»</b>. ¿Qué contestas?", ["I'm Pablo.", "I'm fine.", "I'm seven."], 0,
            ['«name» quiere decir nombre.'], ["What's your name? = ¿cómo te llamas?", "Respondes con tu nombre: I'm Pablo."]),
        opc('«How old are you?» pregunta…', ['tu edad', 'tu nombre', 'tu color favorito'], 0,
            ['«old» tiene que ver con los años.'], ['How old are you? = ¿cuántos años tienes?', "Se responde: I'm seven (tengo siete)."]),
    ],
    2: [
        txt('Escribe en inglés el número <b>3</b>.', ['three'], ['Empieza por th…'], ['one, two, three: 3 = three.']),
        rel('Une cada número con su nombre en inglés.', [('5', 'five'), ('10', 'ten'), ('12', 'twelve'), ('20', 'twenty')],
            ['Los del 13 al 19 acaban en -teen; 20 es twenty.'], ['5 = five.', '10 = ten.', '12 = twelve.', '20 = twenty.']),
        orden('Ordena de menor a mayor.', ['one', 'four', 'seven', 'eleven', 'fifteen'],
              ['Pásalos a números: one = 1, four = 4…'], ['one 1, four 4, seven 7, eleven 11, fifteen 15.']),
    ],
    3: [
        rel('Une cada color con su nombre en inglés.', [('rojo', 'red'), ('azul', 'blue'), ('verde', 'green'), ('amarillo', 'yellow')],
            ['El cielo es blue; la hierba, green.'], ['rojo = red.', 'azul = blue.', 'verde = green.', 'amarillo = yellow.']),
        opc('¿Cómo se dice «una pelota roja»?', ['a red ball', 'a ball red', 'red a ball'], 0,
            ['En inglés el color va antes de la cosa.'], ['El color va delante: a red ball.']),
        txt('¿De qué color es la nieve? Escribe el color en inglés.', ['white'], ['Empieza por wh…'], ['La nieve es blanca: white.']),
    ],
    4: [
        rel('Une cada objeto con su nombre en inglés.', [('lápiz', 'pencil'), ('goma', 'rubber'), ('regla', 'ruler'), ('libro', 'book')],
            ['pencil se parece a «pincel».'], ['lápiz = pencil.', 'goma = rubber.', 'regla = ruler.', 'libro = book.']),
        opc('La profe dice <b>«Sit down!»</b>. ¿Qué haces?', ['Me siento', 'Me levanto', 'Escucho música'], 0,
            ['«down» es hacia abajo.'], ['Sit down = siéntate.', 'Stand up = levántate.']),
        opc('¿Qué es una <b>window</b>?', ['una ventana', 'una puerta', 'una silla'], 0, ['Por ella entra la luz.'], ['window = ventana; door = puerta; chair = silla.']),
    ],
    5: [
        rel('Une cada familiar con su nombre en inglés.', [('mamá', 'mum'), ('papá', 'dad'), ('hermano', 'brother'), ('abuela', 'grandma')],
            ['grand- se usa para los abuelos.'], ['mamá = mum.', 'papá = dad.', 'hermano = brother.', 'abuela = grandma.']),
        huecos('Para presentar a tu hermana dices: «This is my [[sister]]».', ['Hermana en inglés empieza por s.'], ['hermana = sister: This is my sister.'], sel=True, extra=['brother', 'dad']),
        opc('¿Quién es el <b>grandpa</b>?', ['el abuelo', 'el bebé', 'la madre'], 0, ['grandma es la abuela…'], ['grandpa = abuelo.']),
    ],
    6: [
        rel('Une cada parte del cuerpo con su nombre.', [('cabeza', 'head'), ('nariz', 'nose'), ('ojos', 'eyes'), ('manos', 'hands')],
            ['Touch your nose! = ¡Tócate la nariz!'], ['cabeza = head.', 'nariz = nose.', 'ojos = eyes.', 'manos = hands.']),
        opc('«Touch your ears!» ¿Qué te tocas?', ['las orejas', 'la boca', 'los pies'], 0, ['ears se parece a «oír».'], ['ears = orejas.']),
        num("«I've got two eyes». ¿Cuántos ojos son?", 2, ['two = …'], ['two = 2.']),
    ],
    7: [
        rel('Une cada animal con su nombre en inglés.', [('perro', 'dog'), ('gato', 'cat'), ('vaca', 'cow'), ('pez', 'fish')],
            ['Piensa en sus sonidos: the cow says moo.'], ['perro = dog.', 'gato = cat.', 'vaca = cow.', 'pez = fish.']),
        opc('¿Cómo se dice «un perro grande»?', ['a big dog', 'a dog big', 'big a dog'], 0, ['Cómo es va antes del animal.'], ['big va delante: a big dog.']),
        opc('¿Qué animal vive en el mar?', ['dolphin', 'horse', 'sheep'], 0, ['Nada y salta en el agua.'], ['dolphin = delfín, vive en el mar.']),
    ],
    8: [
        rel('Une cada alimento con su nombre.', [('manzana', 'apple'), ('plátano', 'banana'), ('pan', 'bread'), ('leche', 'milk')],
            ['banana es casi igual que en español.'], ['manzana = apple.', 'plátano = banana.', 'pan = bread.', 'leche = milk.']),
        opc('«I don\'t like carrots» quiere decir…', ['No me gustan las zanahorias', 'Me gustan las zanahorias', 'Como zanahorias'], 0,
            ["don't = no."], ["I like = me gusta; I don't like = no me gusta."]),
        huecos('Me gustan las manzanas: «I [[like]] apples».', ['Me gusta = I …'], ['I like apples.'], sel=True, extra=["don't"]),
    ],
    9: [
        rel('Une cada juguete con su nombre.', [('pelota', 'ball'), ('muñeca', 'doll'), ('cometa', 'kite'), ('bici', 'bike')],
            ['bike se parece a bici.'], ['pelota = ball.', 'muñeca = doll.', 'cometa = kite.', 'bici = bike.']),
        opc('«My favourite toy is my train». ¿Cuál es su juguete favorito?', ['el tren', 'la pelota', 'el osito'], 0, ['train…'], ['train = tren.']),
        opc('¿Qué es un <b>teddy bear</b>?', ['un osito de peluche', 'un coche', 'una cometa'], 0, ['bear = oso.'], ['teddy bear = osito de peluche.']),
    ],
    10: [
        rel('Une cada tiempo con su nombre.', [('soleado', 'sunny'), ('lluvioso', 'rainy'), ('ventoso', 'windy'), ('nevado', 'snowy')],
            ['sun = sol, rain = lluvia, wind = viento, snow = nieve.'], ['soleado = sunny.', 'lluvioso = rainy.', 'ventoso = windy.', 'nevado = snowy.']),
        opc('It\'s cold and snowy. ¿Qué te pones?', ['a coat', 'shorts', 'a T-shirt'], 0, ['cold = frío.'], ['Con frío y nieve te pones un abrigo: a coat.']),
        opc('It\'s hot and sunny. ¿Qué te pones para el sol?', ['a cap', 'a scarf', 'a coat'], 0, ['Se pone en la cabeza.'], ['Con calor, una gorra: a cap.']),
    ],
    11: [
        rel('Une cada habitación con su nombre.', [('cocina', 'kitchen'), ('dormitorio', 'bedroom'), ('baño', 'bathroom'), ('salón', 'living room')],
            ['bed = cama: bedroom es donde duermes.'], ['cocina = kitchen.', 'dormitorio = bedroom.', 'baño = bathroom.', 'salón = living room.']),
        opc("«Where's mum? — In the kitchen». ¿Dónde está mamá?", ['en la cocina', 'en el jardín', 'en el baño'], 0, ['kitchen…'], ['kitchen = cocina.']),
        opc('¿Dónde está la <b>bed</b>?', ['en el bedroom', 'en el kitchen', 'en el garden'], 0, ['bed = cama.'], ['La cama está en el dormitorio: bedroom.']),
    ],
    12: [
        orden('Ordena los días de la semana.', ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
              ['Empieza por Monday (lunes).'], ['Monday lunes, Tuesday martes, Wednesday miércoles, Thursday jueves, Friday viernes.']),
        rel('Une cada estación con su nombre.', [('primavera', 'spring'), ('verano', 'summer'), ('otoño', 'autumn'), ('invierno', 'winter')],
            ['summer es cuando hace calor.'], ['primavera = spring.', 'verano = summer.', 'otoño = autumn.', 'invierno = winter.']),
        opc('¿En qué fiesta hay calabazas y disfraces?', ['Halloween', 'Christmas', 'Easter'], 0, ['Es el 31 de octubre.'], ['Halloween: calabazas y disfraces.', 'Christmas es Navidad; Easter, Pascua.']),
    ],
}
