from svgs import *
from ._fig import tabla


def figs():
    partes = [('Introduction', 'presenta el tema · (opinión: tu postura)', 'In recent years, … / Nowadays, …', AC, 30),
              ('Body 1', 'idea principal + explicación + ejemplo', 'On the one hand, … For example, …', C6, 50),
              ('Body 2', 'idea contraria o segundo argumento', 'On the other hand, … However, …', C4, 50),
              ('Conclusion', 'resume y da tu opinión final', 'In conclusion, … / All in all, …', C3, 30)]
    b = ''
    y = 8
    for n, e, f, c, wds in partes:
        h = 58
        b += f'<rect x="8" y="{y}" width="404" height="{h}" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>'
        b += txt(16, y + 18, n, c, 13, 'start', True) + txt(404, y + 18, f'≈ {wds} palabras', MU, 11, 'end')
        b += txt(16, y + 35, e, FG, 11.5, 'start') + txt(16, y + 51, f, MU, 11, 'start', italic=True)
        y += h + 6
    f1 = svg(420, y + 4, b, 'Estructura de un ensayo de opinión o de ventajas e inconvenientes en cuatro párrafos')
    rows = [('Opinion essay', 'tu postura desde la introducción', AC), ('For and against', 'las dos caras; tu opinión al final', C4),
            ('Contracciones', "no: do not, it is (no don't, it's)", C5), ('Personas', "evita you/I en exceso: it can be argued that", C3),
            ('Generalizar', 'many people, some experts (no everybody)', C6), ('Longitud PAU', '150–175 palabras', MU)]
    f2 = tabla(rows, x2=150, size=12, label='Tipos de ensayo y normas de registro formal')
    return [('Cuatro párrafos', f1, 'Una idea por párrafo, cada una apoyada con un ejemplo concreto. Las palabras son orientativas para un texto de unas 160.'),
            ('Tipo de ensayo y registro', f2, 'El ensayo es formal: sin contracciones ni expresiones coloquiales.')]


T = dict(
    n=11, id='essay', titulo='Writing: opinion and for-and-against essays', bloque='Writing', saberes=['A7', 'A2', 'A6', 'B2'],
    objetivo='Planificar y escribir un ensayo de opinión o de ventajas e inconvenientes de 150–175 palabras, bien organizado en párrafos, con conectores variados y registro formal.',
    flash=[
        'Redacción de la PAU: se elige entre dos temas, 150–175 palabras, y vale 4 de los 10 puntos.',
        'Cuatro párrafos: introducción, dos de desarrollo, conclusión.',
        'Opinion essay: tu postura desde el principio. For and against: equilibrio y opinión al final.',
        'Registro formal: sin contracciones, sin abreviaturas, sin exclamaciones.',
        'Varía los conectores y usa estructuras de nivel: condicionales, pasivas, relativos.',
    ],
    cero=[
        'La redacción es la pregunta que más vale. Escribir bien no es usar palabras difíciles: es ordenar las ideas y conectarlas con claridad.',
        'Antes de escribir, dedica cinco minutos a un esquema: dos ideas a favor, dos en contra (o dos razones de tu opinión) y un ejemplo para cada una.',
        'Al final, guarda tiempo para contar palabras y revisar errores típicos: <i>people is</i>, <i>the most of</i>, la -s de la tercera persona.',
    ],
    fondo=[
        ('Un ensayo modelo', r'''<p><i>Should mobile phones be banned in secondary schools?</i> (for and against, 155 palabras)</p>
<blockquote class="texto"><p>Nowadays, almost every teenager owns a smartphone, and many schools are debating whether these devices should be allowed in class.</p>
<p>On the one hand, banning phones has clear advantages. Students who are not checking notifications can concentrate better, and break times become more social. Moreover, a ban reduces the risk of cyberbullying during school hours, since students cannot take photos of classmates or share them online without permission.</p>
<p>On the other hand, phones can be useful learning tools. For example, students can look up information, use dictionaries or record experiments in science lessons. In addition, many parents feel safer if they can contact their children in an emergency, especially when they travel to school alone.</p>
<p>In conclusion, although phones have some educational uses, I believe that they should be kept in lockers during lessons and used only when the teacher decides. In this way, schools would protect students' attention without ignoring the benefits of technology.</p></blockquote>'''),
        ('Lenguaje que puntúa', r'''<ul><li>Opinión: <i>In my opinion / I strongly believe that / It seems to me that</i>.</li><li>Distancia: <i>It could be argued that… / Some people claim that…</i>.</li><li>Ejemplos: <i>For instance, … / such as…</i>.</li><li>Estructuras: <i>If schools banned phones, students would…</i> (2.º condicional); <i>Phones should be kept…</i> (pasiva).</li></ul>
<div class="box trap"><b>Cuidado</b> Un texto con menos de 150 palabras o muy por encima de 175 pierde puntos de adecuación. Ajusta la extensión.</div>'''),
        ('Revisión final (checklist)', r'''<ol><li>¿Responde exactamente a la pregunta?</li><li>¿Cuatro párrafos con una idea cada uno?</li><li>¿Al menos cinco conectores distintos?</li><li>¿Sin contracciones?</li><li>¿Concordancia sujeto-verbo y -s de tercera persona?</li><li>¿Entre 150 y 175 palabras?</li></ol>'''),
    ],
    reel='i-t11-essay', sim=('essay', 'Essay checker', 'Escribe o pega tu redacción: el simulador cuenta palabras y párrafos, detecta conectores, contracciones y expresiones informales y te da una lista de mejoras.'),
    ejemplos=[
        dict(t='Introducción', enun=r'''<p>Write an introduction for an opinion essay: <i>«Tourism does more harm than good to coastal towns like La Manga.»</i></p>''',
             sol=r'''<p><i>Every summer, coastal towns such as La Manga receive thousands of visitors. Although tourism creates jobs, I firmly believe that, in its current form, it causes more problems than benefits.</i> Presenta el tema y da la postura (opinion essay).</p>'''),
        dict(t='Párrafo de desarrollo', enun=r'''<p>Write a body paragraph with one argument and an example: <i>«Teenagers should do voluntary work.»</i></p>''',
             sol=r'''<p><i>Firstly, volunteering helps young people develop skills that schools do not always teach. For example, a student who helps at a food bank in Cartagena learns to work in a team and to deal with people from different backgrounds. These experiences are also valued by employers.</i> Idea + explicación + ejemplo concreto + consecuencia.</p>'''),
        dict(t='Corregir registro', enun=r'''<p>Make it formal: <i>«I think kids shouldn't use their phones so much 'cause it's really bad for them!!»</i></p>''',
             sol=r'''<p><i>In my opinion, young people should not use their mobile phones so frequently, as excessive use can be harmful to their health.</i> Sin contracciones, <i>kids</i> → <i>young people</i>, <i>'cause</i> → <i>as</i>, sin exclamaciones.</p>'''),
    ],
    test=[
        dict(q='En un for-and-against essay, tu opinión va…', o=[
            ('En la conclusión', True, 'Primero las dos caras, al final tu postura.'),
            ('En cada párrafo', False, 'Se presentan las dos caras de forma equilibrada.'),
            ('No se da nunca', False, 'Sí se da, al final.'),
            ('Solo en el título', False, 'No.')]),
        dict(q='¿Qué frase es adecuada para un ensayo formal?', o=[
            ('It could be argued that cars should be banned from the old town.', True, 'Registro formal y distancia.'),
            ("Cars are gonna be banned, I guess.", False, 'Gonna y I guess son coloquiales.'),
            ("I don't like cars!!!", False, 'Contracción y exclamaciones.'),
            ('Cars r bad.', False, 'Abreviatura de chat.')]),
        dict(q='La extensión de la redacción en la PAU de Murcia es…', o=[
            ('150–175 palabras', True, 'Es la que indica el enunciado.'),
            ('50–80 palabras', False, 'Es demasiado corta.'),
            ('300 palabras o más', False, 'Excedería el límite.'),
            ('Libre', False, 'Hay una extensión fijada.')]),
        dict(q='¿Qué conector introduce una idea contraria?', o=[
            ('On the other hand', True, 'Contraste entre párrafos.'),
            ('Moreover', False, 'Adición.'),
            ('Therefore', False, 'Consecuencia.'),
            ('For instance', False, 'Ejemplo.')]),
    ],
    trucos=['Esquema de 5 minutos antes de escribir.', 'Un ejemplo concreto por párrafo (mejor si es cercano: tu ciudad, tu instituto).', 'Cuenta las palabras al final.'],
    errores=['Contracciones (don’t, it’s) en un texto formal.', 'Un solo párrafo largo sin estructura.', 'Repetir siempre «and», «but» y «because».'],
    videos=[('gVih2TAoCYM', 'Cómo escribir un for and against essay (EVAU)', 'Peleando El Inglés'),
            ('9docwCfrUxM', 'Opinion essay B2 (EVAU)', 'La Teacher Miss Claire')],
    mas=r'''<p>El <a href="https://learnenglish.britishcouncil.org/skills/writing" rel="noopener" target="_blank">apartado de escritura del British Council</a> tiene modelos de ensayos y correos comentados por nivel.</p>''',
)
