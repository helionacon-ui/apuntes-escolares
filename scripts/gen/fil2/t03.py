from svgs import *
from ._fig import tabla


def figs():
    rows = [('Material', 'de qué está hecho: el bronce', AC),
            ('Formal', 'qué es: la figura de la estatua', C4),
            ('Eficiente', 'quién lo hace: el escultor', C6),
            ('Final', 'para qué: honrar a un dios', C3)]
    f1 = tabla(rows, x2=110, size=12, label='Las cuatro causas de Aristóteles con el ejemplo de una estatua')
    W, H = 440, 150
    b = arrow_defs()
    xs = [(70, 'Vicio por defecto', 'cobardía', C5), (220, 'VIRTUD', 'valentía', AC), (370, 'Vicio por exceso', 'temeridad', C5)]
    b += line(20, 80, W - 20, 80, FG, 2)
    for x, a, e, c in xs:
        b += f'<circle cx="{x}" cy="80" r="7" fill="{c}"/>' + txt(x, 58, a, c, 12, 'middle', True) + txt(x, 106, e, FG, 12, 'middle')
    b += txt(W / 2, 138, 'El término medio lo fija la prudencia (phrónesis), relativo a cada persona', MU, 10.5, 'middle')
    f2 = svg(W, H, b, 'La virtud como término medio entre dos vicios')
    return [('Las cuatro causas', f1, 'Conocer algo es conocer sus causas. En la naturaleza, la causa final explica el movimiento: todo tiende a su fin.'),
            ('El término medio', f2, 'La virtud ética es un hábito de elegir el punto medio entre el exceso y el defecto.')]


T = dict(
    n=3, id='aristoteles', titulo='Aristóteles: sustancia, causas, felicidad y política', bloque='Filosofía antigua', saberes=['A3', 'D1'],
    objetivo='Explicar la crítica de Aristóteles a Platón, su teoría de la sustancia, el cambio y las causas, su ética de la felicidad y la virtud, y su concepción del ser humano como animal político.',
    flash=[
        'Crítica a Platón: las Ideas no existen separadas; la forma está en las cosas. Lo real es la sustancia (materia + forma = hilemorfismo).',
        'Cambio: paso de la potencia al acto. Cuatro causas: material, formal, eficiente, final. Motor inmóvil como causa final del universo.',
        'Conocimiento: empieza por los sentidos y llega a lo universal por abstracción (empirismo moderado).',
        'Ética: el fin último es la felicidad (eudaimonía), actividad conforme a la virtud. Virtud ética = hábito del término medio fijado por la prudencia.',
        'Política: el ser humano es animal político (zoon politikón) y tiene lenguaje (logos); la polis es natural y busca el bien común.',
    ],
    cero=[
        'Aristóteles estudió veinte años con Platón, pero no aceptó que hubiera otro mundo. Para él, la esencia del caballo está en los caballos.',
        'Era un gran observador de la naturaleza: clasificó animales, estudió el movimiento y pensó que todo tiende hacia un fin, como la bellota hacia la encina.',
        'En ética no busca una verdad matemática, sino cómo vivir bien: con buenos hábitos, amigos y en una ciudad justa.',
    ],
    fondo=[
        ('Vida, obra y crítica a Platón', r'''<p>Aristóteles (384-322 a. C.), nacido en Estagira, estudió en la Academia de Platón, fue preceptor de Alejandro Magno y fundó el <b>Liceo</b> en Atenas. Sus obras principales son la <i>Metafísica</i>, la <i>Física</i>, <i>Acerca del alma</i>, la <i>Ética a Nicómaco</i> y la <i>Política</i>. Critica la teoría de las Ideas porque <b>duplica</b> la realidad sin explicarla, no explica el movimiento y lleva al argumento del «tercer hombre». Para Aristóteles, lo universal existe, pero <b>en</b> las cosas.</p>'''),
        ('Metafísica y física', r'''<p>Lo que existe en sentido pleno es la <b>sustancia</b> (cada ser individual: Sócrates, este olivo), compuesta de <b>materia</b> (aquello de lo que está hecho) y <b>forma</b> (lo que es, su esencia): es el <b>hilemorfismo</b>. Lo demás son <b>accidentes</b> (color, tamaño, lugar), que existen en la sustancia. El <b>cambio</b> se explica como paso de la <b>potencia</b> al <b>acto</b>: la semilla es árbol en potencia. Para explicar algo hay que conocer sus <b>cuatro causas</b>. La naturaleza es <b>teleológica</b>: todo tiende a su fin. El universo es eterno y finito, dividido en mundo sublunar (cuatro elementos, cambio) y supralunar (éter, movimiento circular perfecto). Todo movimiento remite a un <b>primer motor inmóvil</b>, acto puro, que mueve como objeto de deseo.</p>'''),
        ('Ser humano, ética y política', r'''<p>El <b>alma</b> es la forma del cuerpo vivo; no está separada de él. Hay alma vegetativa, sensitiva y racional; solo el ser humano tiene la tercera. Conocemos a partir de la <b>sensación</b>: el <b>entendimiento agente</b> abstrae la forma universal de las imágenes. En ética, todas las acciones buscan un fin y el fin último es la <b>felicidad</b>, que consiste en realizar la función propia del ser humano: la actividad racional. Requiere <b>virtudes</b>: <b>dianoéticas</b> (del intelecto: sabiduría, prudencia), que se aprenden por enseñanza, y <b>éticas</b> (del carácter: valentía, templanza, justicia), que se adquieren por <b>hábito</b> y consisten en un <b>término medio</b> relativo a nosotros fijado por la <b>prudencia</b>. La vida más feliz es la <b>contemplativa</b>, aunque también hacen falta bienes externos y amigos. La ética se completa en la <b>política</b>: el ser humano es <b>animal político</b> porque tiene lenguaje para deliberar sobre lo justo; quien vive fuera de la polis «o es una bestia o un dios». La polis es natural y anterior al individuo. Clasifica las constituciones en <b>rectas</b> (monarquía, aristocracia, politeia) y <b>desviadas</b> (tiranía, oligarquía, democracia) y prefiere una mezcla con una amplia clase media.</p>
<div class="box trap"><b>Cuidado</b> En Aristóteles «democracia» es una forma desviada (gobierno de los pobres en su propio interés); la forma recta del gobierno de muchos se llama <i>politeia</i>.</div>'''),
    ],
    reel='f-t3-aristoteles', sim=('termino-medio', 'Buscador del término medio', 'Elige una virtud y mueve el deslizador entre el defecto y el exceso: el simulador te indica qué vicio aparece y por qué la prudencia sitúa el medio de forma distinta para cada persona.'),
    ejemplos=[
        dict(t='Compara', enun=r'''<p>Compara la ontología de Platón y la de Aristóteles.</p>''',
             sol=r'''<p><b>Platón</b>: dualismo; lo verdaderamente real son las Ideas, separadas de las cosas; lo sensible es copia. <b>Aristóteles</b>: monismo de la sustancia; lo real son los individuos concretos, compuestos de materia y forma; lo universal (la forma) está en las cosas. Platón explica el cambio como imperfección del mundo sensible; Aristóteles lo explica racionalmente con potencia y acto. Para conocer, Platón aconseja apartarse de los sentidos; Aristóteles parte de ellos.</p>'''),
        dict(t='Aplica', enun=r'''<p>Aplica las cuatro causas a un barco del puerto de Cartagena.</p>''',
             sol=r'''<p><b>Material</b>: acero, madera, pintura. <b>Formal</b>: el diseño o plano que lo hace ser barco y no otra cosa. <b>Eficiente</b>: los trabajadores del astillero que lo construyen. <b>Final</b>: navegar, transportar personas o mercancías. Según Aristóteles, la causa final es la más importante porque explica las demás: se elige el acero y la forma en función de para qué sirve.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Es la felicidad cuestión de suerte o de hábitos?</p>''',
             sol=r'''<p>Esquema: Aristóteles sostiene que la felicidad depende sobre todo de una <b>actividad virtuosa sostenida</b> en el tiempo («una golondrina no hace verano»), que se forja con hábitos. Admite que la suerte cuenta: hacen falta salud, amigos y algunos bienes. <b>Contraargumento</b>: hay personas que sufren desgracias graves sin culpa. <b>Postura</b>: la felicidad no se garantiza, pero los hábitos la hacen mucho más probable y permiten afrontar la mala suerte. Relaciona con Nietzsche o con el utilitarismo si te lo piden.</p>'''),
    ],
    test=[
        dict(q='El hilemorfismo sostiene que la sustancia es…', o=[
            ('Compuesto de materia y forma', True, 'Hyle (materia) y morphé (forma).'),
            ('Una copia de una Idea', False, 'Eso es Platón.'),
            ('Un haz de impresiones', False, 'Eso es Hume.'),
            ('Pura extensión', False, 'Eso es la res extensa de Descartes.')]),
        dict(q='La virtud ética se adquiere…', o=[
            ('Por hábito', True, 'Repitiendo actos se forma el carácter.'),
            ('Recordando las Ideas', False, 'Platón.'),
            ('Por la gracia divina', False, 'Agustín.'),
            ('Por naturaleza, sin esfuerzo', False, 'No.')]),
        dict(q='Para Aristóteles, la polis es…', o=[
            ('Natural y anterior al individuo', True, 'El todo es anterior a la parte.'),
            ('Un contrato artificial', False, 'Eso es contractualismo moderno.'),
            ('Un mal necesario', False, 'No.'),
            ('Una copia de la ciudad celestial', False, 'Agustín habla de dos ciudades.')]),
        dict(q='¿Cuál es una forma de gobierno recta según Aristóteles?', o=[
            ('Politeia', True, 'Gobierno de muchos buscando el bien común.'),
            ('Democracia', False, 'Para él es la forma desviada.'),
            ('Tiranía', False, 'Desviada.'),
            ('Oligarquía', False, 'Desviada.')]),
    ],
    trucos=['Potencia/acto y las cuatro causas te sirven para explicar el cambio; materia/forma para explicar qué es algo.', 'Eudaimonía no es placer: es una actividad.', 'Relación muy útil: Tomás de Aquino adapta a Aristóteles al cristianismo.'],
    errores=['Decir que Aristóteles niega los universales: los sitúa en las cosas.', 'Confundir el motor inmóvil con un Dios creador: no crea, atrae.', 'Pensar que el término medio es la mediocridad o una media matemática.'],
    videos=[('zOWYbv5KsS8', 'Aristóteles para 2.º de Bachillerato', 'Academia Nuevo Futuro')],
    mas=r'''<p>La <i>Ética a Nicómaco</i> está en la <a href="https://www.cervantesvirtual.com/" rel="noopener" target="_blank">Biblioteca Virtual Miguel de Cervantes</a>. Lee los primeros capítulos del libro I: son la base de muchas preguntas de examen.</p>''',
)
