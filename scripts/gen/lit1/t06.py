from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Acción', ['una sola trama'], AC), ('Tiempo', ['un día como', 'máximo'], C3), ('Lugar', ['un solo espacio'], C6)],
               label='Las tres unidades clásicas', bw=124, gap=30, h=60, size=11.5)
    rows = [('Molière', 'comedia de caracteres: Tartufo, El avaro, El misántropo', AC), ('Racine', 'tragedia de pasiones: Fedra', C2),
            ('Defoe', 'Robinson Crusoe (1719): supervivencia y trabajo', C3), ('Swift', 'Los viajes de Gulliver (1726): sátira política', C4),
            ('Voltaire', 'Cándido (1759): crítica del optimismo y del fanatismo', C5), ('Rousseau', 'naturaleza, educación y sentimiento', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Clasicismo e Ilustración')
    return [('Las tres unidades', f1, 'El teatro clásico francés buscaba la verosimilitud y el orden siguiendo una lectura estricta de Aristóteles.'),
            ('Autores clave', f2, 'La Ilustración usó la literatura para criticar los abusos, la superstición y la intolerancia.')]


T = dict(
    n=6, id='ilustracion', titulo='Clasicismo francés e Ilustración', bloque='Siglos XVII-XVIII', saberes=['B2', 'B4', 'B5'],
    objetivo='Explicar los principios del clasicismo francés con Molière y Racine, conocer la literatura de la Ilustración y la sátira de Voltaire y Swift, y analizar el nacimiento de la novela moderna en inglés.',
    flash=[
        'Clasicismo francés (s. XVII): razón, orden, verosimilitud, tres unidades.',
        'Molière: comedia de caracteres (Tartufo, El avaro).',
        'Ilustración (s. XVIII): razón, crítica, progreso, tolerancia; la Enciclopedia.',
        'Voltaire, Cándido: sátira del optimismo y del fanatismo.',
        'Novela inglesa: Defoe (Robinson Crusoe), Swift (Gulliver), Richardson, Fielding.',
    ],
    cero=[
        'En los siglos XVII y XVIII se confiaba mucho en la razón.',
        'Los escritores se burlaban de la hipocresía y de los abusos del poder.',
        'Robinson Crusoe y Gulliver son de esta época.',
    ],
    fondo=[
        ('El clasicismo francés', r'''<p>En la Francia de Luis XIV, la literatura siguió normas estrictas inspiradas en una lectura de Aristóteles: <b>razón</b>, <b>orden</b>, <b>verosimilitud</b>, decoro y las <b>tres unidades</b> (una acción, un día, un lugar). <b>Racine</b> escribió tragedias concentradas en pasiones devastadoras, como <b>Fedra</b>, enamorada de su hijastro. <b>Molière</b> creó la <b>comedia de caracteres</b>: cada obra ridiculiza un vicio encarnado en un personaje (la hipocresía religiosa en <b>Tartufo</b>, la tacañería en <b>El avaro</b>, los falsos médicos, los nuevos ricos) con el lema de «corregir las costumbres riendo».</p>'''),
        ('La Ilustración', r'''<p>En el siglo XVIII, la <b>Ilustración</b> defendió la <b>razón</b> frente a la superstición y la autoridad, la <b>tolerancia</b>, la ciencia y el progreso. La <b>Enciclopedia</b> de Diderot y D'Alembert quiso reunir todo el saber. <b>Voltaire</b> escribió cuentos filosóficos como <b>Cándido</b>: un joven ingenuo, educado en la idea de que vive en «el mejor de los mundos posibles», sufre guerras, terremotos e injusticias que desmienten ese optimismo; al final concluye que hay que «cultivar nuestro jardín», es decir, trabajar en lo concreto. <b>Rousseau</b> exaltó la naturaleza y el sentimiento, anunciando el Romanticismo.</p>'''),
        ('La novela inglesa', r'''<p>En Inglaterra nació la <b>novela moderna</b>, leída por una clase media creciente. <b>Daniel Defoe</b> publicó <b>Robinson Crusoe</b> (1719), el náufrago que sobrevive en una isla gracias a su trabajo y su ingenio. <b>Jonathan Swift</b>, en <b>Los viajes de Gulliver</b> (1726), usó viajes fantásticos a países de diminutos liliputienses y de gigantes para satirizar la política y la vanidad humana. Richardson y Fielding desarrollaron la novela de costumbres y de personajes.</p>
<div class="box trap"><b>Cuidado</b> Los viajes de Gulliver no es un libro infantil: es una sátira feroz de la sociedad de su tiempo, aunque se haya adaptado para niños.</div>'''),
        ('Sátira y crítica', r'''<p>La <b>sátira</b> fue el arma de esta época: exagerar, ridiculizar o mirar desde fuera (un viajero, un extranjero, un ingenuo) para mostrar lo absurdo de lo que parece normal. Montesquieu, en las <i>Cartas persas</i>, hizo que dos persas describieran París con extrañeza. Esa técnica de la mirada extranjera sigue funcionando hoy en el humor y en la crítica social.</p>'''),
    ],
    reel='lit1-t6-ilustracion', sim=('ilustrados', '¿Clasicismo o Ilustración?', 'Lee cada rasgo, obra o idea y decide a qué época o autor corresponde.'),
    ejemplos=[
        dict(t='Comedia de caracteres', enun=r'''<p>¿Qué critica Molière en Tartufo?</p>''',
             sol=r'''<p>La <b>hipocresía religiosa</b>: Tartufo finge ser un hombre devoto para engañar a Orgón, quedarse con sus bienes y seducir a su esposa. Molière muestra cómo la falsa piedad sirve para manipular. La obra fue prohibida durante años por las protestas que provocó.</p>'''),
        dict(t='Sátira', enun=r'''<p>¿Cómo usa Swift a los liliputienses para criticar la política?</p>''',
             sol=r'''<p>Los liliputienses, de quince centímetros, se toman muy en serio guerras y disputas ridículas (como por qué extremo hay que romper los huevos). Al ver esas peleas en tamaño diminuto, el lector descubre lo <b>absurdas</b> que son las rivalidades políticas y religiosas de su propio país.</p>'''),
        dict(t='Tesis de Cándido', enun=r'''<p>¿Qué significa la conclusión de Cándido de que hay que cultivar nuestro jardín?</p>''',
             sol=r'''<p>Que, en lugar de especular sobre si el mundo es perfecto, hay que <b>actuar</b> en lo que está a nuestro alcance: trabajar, mejorar la vida concreta. Es una crítica al optimismo filosófico y una propuesta práctica y modesta.</p>'''),
    ],
    test=[
        dict(q='Las tres unidades son de…', o=[
            ('Acción, tiempo y lugar', True, 'Clasicismo.'),
            ('Verso, prosa y canto', False, 'No.'),
            ('Autor, obra y lector', False, 'No.'),
            ('Planteamiento, nudo y desenlace', False, 'Eso es la estructura.')]),
        dict(q='Cándido es obra de…', o=[
            ('Voltaire', True, '1759.'),
            ('Rousseau', False, 'No.'),
            ('Molière', False, 'No.'),
            ('Swift', False, 'Escribió Gulliver.')]),
        dict(q='Robinson Crusoe la escribió…', o=[
            ('Daniel Defoe', True, '1719.'),
            ('Jonathan Swift', False, 'Escribió Gulliver.'),
            ('Shakespeare', False, 'No.'),
            ('Voltaire', False, 'No.')]),
        dict(q='La comedia de Molière busca…', o=[
            ('Corregir las costumbres por medio de la risa', True, 'Comedia de caracteres.'),
            ('Provocar la catarsis', False, 'Eso es la tragedia.'),
            ('Exaltar a los héroes', False, 'No.'),
            ('Defender la superstición', False, 'No.')]),
    ],
    trucos=['XVII = reglas (clasicismo); XVIII = crítica (Ilustración).', 'Une cada sátira a su blanco: Tartufo, hipocresía; Gulliver, política; Cándido, optimismo.', 'Busca la mirada extranjera o ingenua.'],
    errores=['Considerar Gulliver un cuento infantil.', 'Confundir el clasicismo del XVII con el Romanticismo.', 'Atribuir Robinson a Swift.'],
    videos=[('G25Q4c8VhIU', 'La literatura de la Ilustración en menos de 10 minutos', 'Estudio rápido')],
    mas=r'''<p>Escribe una carta breve como si fueras un viajero de otro planeta describiendo un día en tu instituto. Usa la mirada extranjera de Montesquieu y Swift para mostrar lo extraño de lo cotidiano.</p>''',
)
