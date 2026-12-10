from ej import *

E = {
    1: [
        orden('Ordena los pasos de una investigación.', ['Hacer una pregunta', 'Hacer una predicción', 'Hacer el experimento', 'Anotar los resultados', 'Sacar una conclusión'],
              ['La predicción es lo que crees que va a pasar.'], ['Pregunta → predicción → experimento → resultados → conclusión.']),
        opc('Quieres saber si la luz ayuda a crecer a una planta. ¿Qué cambias?', ['Solo la luz: una planta al sol y otra a oscuras', 'La luz, el agua y la maceta a la vez', 'Nada'], 0,
            ['Cambia solo una cosa cada vez.'], ['Si cambias varias cosas, no sabrás cuál ha influido.', 'Mismo agua y maceta; solo cambia la luz.']),
        rel('Une cada instrumento con lo que mide.', [('termómetro', 'la temperatura'), ('regla', 'la longitud'), ('balanza', 'la masa'), ('lupa', 'ver cosas pequeñas')],
            ['Termo- es calor.'], ['Termómetro: temperatura.', 'Regla: longitud.', 'Balanza: masa.', 'Lupa: aumenta lo pequeño.']),
    ],
    2: [
        rel('Une cada vertebrado con su grupo.', [('delfín', 'mamífero'), ('águila', 'ave'), ('lagarto', 'reptil'), ('rana', 'anfibio'), ('sardina', 'pez')],
            ['El delfín tiene pelo al nacer y toma leche: mamífero.'], ['Delfín: mamífero.', 'Águila: ave.', 'Lagarto: reptil.', 'Rana: anfibio.', 'Sardina: pez.']),
        vf('¿Es invertebrado?', [('la mariposa', True), ('el caracol', True), ('el gato', False), ('la araña', True)],
           ['Invertebrado: sin columna vertebral.'], ['Mariposa (insecto), caracol (molusco) y araña (arácnido) son invertebrados.', 'El gato tiene columna: vertebrado.']),
        opc('Los animales que nacen de huevos son…', ['ovíparos', 'vivíparos', 'herbívoros'], 0, ['Ovo = huevo.'], ['Ovíparos: de huevos. Vivíparos: de la madre.']),
    ],
    3: [
        opc('¿Qué parte de la planta hace la fotosíntesis?', ['las hojas', 'la raíz', 'la flor'], 0, ['Necesita luz.'], ['Las hojas captan la luz y fabrican el alimento.']),
        orden('Ordena el ciclo de la planta.', ['flor', 'fruto', 'semilla', 'nueva planta'], ['La flor se convierte en fruto.'], ['Flor → fruto → semilla → nueva planta.']),
        vf('En la fotosíntesis…', [('La planta usa la luz del sol.', True), ('La planta produce oxígeno.', True), ('La planta come tierra.', False)],
           ['Las plantas fabrican su alimento.'], ['Usan luz, agua y aire, y sueltan oxígeno.', 'No comen tierra: toman agua y sales.']),
    ],
    4: [
        orden('Ordena la cadena alimentaria.', ['hierba', 'conejo', 'zorro'], ['La cadena empieza por el productor.'], ['La hierba (productor) la come el conejo, y al conejo el zorro.']),
        rel('Une cada ser vivo con su papel.', [('plantas', 'productores'), ('animales', 'consumidores'), ('hongos y bacterias', 'descomponedores')],
            ['Productor: fabrica su alimento.'], ['Plantas: productores.', 'Animales: consumidores.', 'Hongos y bacterias: descomponedores.']),
        opc('Si desaparecen los conejos, ¿qué les pasa a los zorros?', ['Tienen menos comida', 'Tienen más comida', 'Nada'], 0, ['Si falta un eslabón…'], ['Los zorros se quedan sin parte de su alimento: la cadena se altera.']),
    ],
    5: [
        rel('Une cada parte con su función.', [('cerebro', 'recibe información y da órdenes'), ('huesos', 'sostienen y protegen'), ('músculos', 'mueven los huesos'), ('articulaciones', 'permiten doblar')],
            ['El cerebro es el jefe.'], ['Cerebro: manda.', 'Huesos: sostienen.', 'Músculos: mueven.', 'Articulaciones: doblan.']),
        opc('¿Qué hueso protege el cerebro?', ['el cráneo', 'el fémur', 'las costillas'], 0, ['Está en la cabeza.'], ['El cráneo protege el cerebro.']),
        opc('La rodilla es…', ['una articulación', 'un músculo', 'un órgano de los sentidos'], 0, ['Ahí se dobla la pierna.'], ['Es una articulación.']),
    ],
    6: [
        huecos('En el plato saludable, la mitad son [[verduras y fruta]], un cuarto [[cereales]] y otro cuarto [[proteínas]].',
               ['Lo que más hay son verduras y fruta.'], ['Mitad: verduras y fruta.', 'Un cuarto: cereales.', 'Un cuarto: proteínas.'], sel=True, extra=['dulces']),
        opc('La dieta mediterránea usa sobre todo…', ['aceite de oliva, fruta, verdura y legumbres', 'bollos y refrescos', 'solo carne'], 0, ['Es la de nuestra tierra.'], ['Aceite de oliva, fruta, verdura, legumbres, pescado.']),
        num('¿Cuántas horas debe dormir más o menos un niño de tu edad?', 10, ['Más de las que duerme un adulto.'], ['Unas 10 horas cada noche.'], tol=1, u='horas'),
    ],
    7: [
        rel('Une cada cambio del agua.', [('hielo que se derrite', 'fusión'), ('agua que se hace vapor', 'evaporación'), ('agua que se congela', 'solidificación')],
            ['Fusión: de sólido a líquido.'], ['Derretir: fusión.', 'Hacerse vapor: evaporación.', 'Congelar: solidificación.']),
        vf('¿Es energía renovable?', [('el Sol', True), ('el viento', True), ('el petróleo', False), ('el agua de los ríos', True)],
           ['Renovable: no se acaba.'], ['Sol, viento y agua no se acaban.', 'El petróleo se acaba: no renovable.']),
        opc('La materia es todo lo que…', ['tiene masa y ocupa un lugar', 'se puede comer', 'brilla'], 0, ['Una piedra, el aire, el agua…'], ['Todo lo que tiene masa y ocupa lugar.']),
    ],
    8: [
        rel('Une cada máquina simple con un ejemplo.', [('palanca', 'balancín'), ('polea', 'pozo con cuerda'), ('plano inclinado', 'rampa'), ('rueda', 'carretilla')],
            ['Un balancín se apoya en el centro.'], ['Palanca: balancín.', 'Polea: pozo.', 'Plano inclinado: rampa.', 'Rueda: carretilla.']),
        vf('Una fuerza puede…', [('mover un objeto', True), ('frenarlo', True), ('deformarlo', True), ('hacerlo invisible', False)],
           ['Piensa en una pelota y una plastilina.'], ['Mover, frenar o deformar.']),
        opc('¿Qué fuerza hace que caigan las cosas?', ['la gravedad', 'el imán', 'el viento'], 0, ['Nos atrae hacia la Tierra.'], ['La gravedad.']),
    ],
    9: [
        opc('Un algoritmo es…', ['una serie de pasos ordenados para resolver algo', 'un tipo de ordenador', 'un juego de mesa'], 0, ['Como una receta.'], ['Pasos ordenados, como una receta.']),
        orden('Ordena el algoritmo para lavarse las manos.', ['Abrir el grifo', 'Mojar las manos', 'Echar jabón y frotar', 'Aclarar', 'Cerrar el grifo y secar'], ['¿Qué necesitas primero?'], ['Grifo, mojar, jabón, aclarar, cerrar y secar.']),
        opc('Buscar y arreglar un error en un programa se llama…', ['depurar', 'borrar', 'imprimir'], 0, ['En inglés, «debug».'], ['Depurar.']),
    ],
    10: [
        rel('Une cada movimiento con lo que produce.', [('rotación', 'el día y la noche'), ('traslación', 'el año y las estaciones')],
            ['Rotar = girar sobre sí misma.'], ['Rotación: día y noche (24 h).', 'Traslación: el año (365 días).']),
        orden('Ordena el ciclo del agua.', ['evaporación', 'condensación', 'precipitación'], ['Primero el agua sube como vapor.'], ['Evaporación → condensación (nubes) → precipitación (lluvia).']),
        rel('Une cada instrumento del tiempo.', [('termómetro', 'temperatura'), ('pluviómetro', 'lluvia'), ('veleta', 'dirección del viento')], ['Pluvia = lluvia.'], ['Termómetro: temperatura.', 'Pluviómetro: lluvia.', 'Veleta: viento.']),
    ],
    11: [
        opc('¿Cuál es el río principal de la Región de Murcia?', ['el Segura', 'el Ebro', 'el Tajo'], 0, ['Pasa por la ciudad de Murcia.'], ['El Segura.']),
        num('¿Cuántos municipios tiene la Región de Murcia?', 45, ['Es un número entre 40 y 50.'], ['La Región tiene 45 municipios.']),
        opc('¿Quién dirige un ayuntamiento?', ['el alcalde o la alcaldesa', 'el rey', 'el director del cole'], 0, ['Con ayuda de los concejales.'], ['El alcalde o alcaldesa y los concejales.']),
    ],
    12: [
        orden('Ordena las etapas de la Prehistoria.', ['Paleolítico', 'Neolítico', 'Edad de los Metales'], ['Paleo = antiguo.'], ['Paleolítico (piedra tallada), Neolítico (agricultura), Metales.']),
        opc('¿Qué marca el final de la Prehistoria?', ['la invención de la escritura', 'el fuego', 'la rueda'], 0, ['Con ella empieza la historia escrita.'], ['La escritura.']),
        opc('¿Cómo llamaron los romanos a Cartagena?', ['Carthago Nova', 'Qart Hadasht', 'Mursiya'], 0, ['Nova = nueva.'], ['Los cartagineses: Qart Hadasht. Los romanos: Carthago Nova.']),
    ],
}
