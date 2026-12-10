from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Forma', 'Ejemplos de subgéneros'],
                 [('Narrativa', ['cuenta una historia', 'mito, leyenda, cuento, novela']), ('Lírica', ['expresa sentimientos', 'canción, oda, soneto']), ('Teatro', ['se representa', 'tragedia, comedia, drama'])],
                 w0=96, cw=190, rh=32, size=12.5, label='Los géneros literarios')
    rows = [('1.ª persona', 'protagonista o testigo', AC), ('3.ª persona', 'omnisciente u observador', C2),
            ('Personajes', 'principales y secundarios', C3), ('Espacio', 'real o imaginario', C4), ('Tiempo', 'lineal o con saltos', C5)]
    f2 = tabla(rows, x2=120, size=13, label='Elementos de la narración')
    return [('Tres grandes géneros', f1, 'La literatura usa la lengua con intención artística.'),
            ('Elementos', f2, 'El narrador no es el autor: es una voz inventada.')]


T = dict(
    n=9, id='narrativa', titulo='Los géneros literarios y la narrativa', bloque='Educación literaria', saberes=['C2', 'C1'],
    objetivo='Distinguir la lengua literaria de la cotidiana, reconocer los géneros literarios y los subgéneros narrativos (mito, leyenda, fábula, cuento y novela) y analizar el narrador, los personajes, el espacio y el tiempo de un relato.',
    flash=[
        'Géneros: narrativa, lírica y teatro (o dramático).',
        'Mito: dioses y héroes; leyenda: hecho con base real y elementos fantásticos.',
        'Cuento: breve, pocos personajes; novela: larga y compleja.',
        'Narrador interno (1.ª persona) o externo (3.ª persona).',
        'El narrador no es el autor.',
    ],
    cero=[
        'La literatura cuenta, emociona y hace pensar con palabras bien elegidas.',
        'Leemos narrativa desde pequeños: cuentos, cómics, novelas.',
        'Toda historia tiene alguien que la cuenta.',
    ],
    fondo=[
        ('La lengua literaria', r'''<p>En la literatura el lenguaje busca la <b>belleza</b> y la expresividad (función poética): se eligen las palabras por su sonido y su sentido, se usan figuras y el texto crea un mundo de <b>ficción</b>. Los textos se agrupan en <b>géneros</b>: <b>narrativo</b> (cuenta una historia mediante un narrador), <b>lírico</b> (expresa sentimientos, normalmente en verso) y <b>dramático</b> o teatral (se escribe para ser representado).</p>'''),
        ('Subgéneros narrativos', r'''<p><b>Mito</b>: relato antiguo sobre dioses y héroes que explica el origen del mundo (Prometeo, Hércules). <b>Leyenda</b>: relato tradicional con una base real o un lugar concreto y elementos maravillosos. <b>Fábula</b>: animales que actúan como personas y una moraleja. <b>Cuento</b>: breve, pocos personajes, una sola acción (popular o literario). <b>Novela</b>: extensa, con muchos personajes y acciones (de aventuras, policiaca, de ciencia ficción, juvenil, histórica…).</p>'''),
        ('Elementos del relato', r'''<p><b>Narrador</b>: interno, en 1.ª persona (protagonista o testigo), o externo, en 3.ª persona (omnisciente, que conoce hasta los pensamientos, u observador). <b>Personajes</b>: protagonista, antagonista, secundarios; planos o redondos. <b>Espacio</b>: real o imaginario. <b>Tiempo</b>: época en que ocurre y orden de los hechos (lineal, con saltos atrás o <i>flashback</i>).</p>
<div class="box"><b>Para leer</b> Las bibliotecas municipales de la Región (y la Biblioteca Regional en Murcia) prestan novelas juveniles gratis; pregunta allí por la sección juvenil.</div>'''),
    ],
    reel='l1e-t9-narrativa', sim=('narrador', '¿Quién lo cuenta?', 'Lee el fragmento inventado y decide qué tipo de narrador tiene.'),
    ejemplos=[
        dict(t='Género', enun='¿A qué género pertenece cada obra? a) una obra escrita en diálogos con acotaciones; b) un poema que habla del amor; c) una historia de piratas en prosa.',
             sol='<p>Mira la forma y la intención.</p><p class="sol-ok">a) teatro; b) lírica; c) narrativa (novela o cuento de aventuras).</p>'),
        dict(t='Narrador', enun='«Abrí la puerta despacio y no vi a nadie.» ¿Qué narrador es?',
             sol='<p>Primera persona y protagonista.</p><p class="sol-ok">Narrador interno protagonista.</p>'),
        dict(t='Leyenda o mito', enun='Un relato cuenta que en Caravaca, en el siglo XIII, dos ángeles trajeron una cruz durante una misa. ¿Mito o leyenda?',
             sol='<p>Lugar y época concretos con elementos maravillosos.</p><p class="sol-ok">Leyenda (la tradición de la Vera Cruz de Caravaca).</p>'),
    ],
    test=[
        dict(q='Un relato breve con animales y moraleja es…', o=[
            ('una fábula', True, 'Animales personificados y enseñanza.'),
            ('una novela', False, 'Es extensa.'),
            ('una leyenda', False, 'No tiene por qué tener moraleja.'),
            ('una oda', False, 'Es lírica.')]),
        dict(q='El narrador que conoce los pensamientos de todos es…', o=[
            ('omnisciente', True, 'Lo sabe todo.'),
            ('testigo', False, 'Solo cuenta lo que vio.'),
            ('protagonista', False, 'Cuenta lo suyo.'),
            ('observador', False, 'Solo lo externo.')]),
        dict(q='El mito explica…', o=[
            ('el origen del mundo o de los fenómenos mediante dioses y héroes', True, 'Relatos fundacionales.'),
            ('una receta tradicional', False, 'No.'),
            ('la vida del autor', False, 'No.'),
            ('una noticia actual', False, 'No.')]),
        dict(q='Una novela que salta al pasado usa…', o=[
            ('un flashback o analepsis', True, 'Salto atrás.'),
            ('un orden lineal', False, 'No.'),
            ('una acotación', False, 'Es del teatro.'),
            ('una rima', False, 'Es del verso.')]),
    ],
    trucos=['Narrativa cuenta, lírica siente, teatro representa.', 'Yo → narrador interno; él/ella → externo.', 'Leyenda = lugar concreto + maravilla.'],
    errores=['Confundir narrador y autor.', 'Llamar «novela» a cualquier libro.', 'Pensar que la leyenda es historia verdadera.'],
    videos=[('35qEijy0Obo', 'Los géneros literarios: lírico, narrativo y dramático', 'Las clases de la profe Nathy')],
    mas=r'''<p>Reescribe un cuento popular que conozcas cambiando el narrador: si estaba en 3.ª persona, cuéntalo desde el punto de vista del lobo, de la bruja o de un personaje secundario.</p>''',
)
