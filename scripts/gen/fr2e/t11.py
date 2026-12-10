from svgs import *
from ._fig import tabla


def figs():
    rows = [('Europa', 'Francia, Bélgica, Suiza, Luxemburgo, Mónaco', AC), ('América', 'Quebec (Canadá), Haití, Guayana Francesa, Martinica', C2),
            ('África', 'Senegal, Costa de Marfil, Camerún, R. D. del Congo, Malí', C3), ('Magreb', 'Marruecos, Argelia y Túnez (lengua muy usada)', C4),
            ('Océanos', 'La Reunión, Madagascar, Polinesia Francesa', C5)]
    f1 = tabla(rows, x2=110, size=12.5, label='La francofonía en el mundo')
    rows2 = [('Collège', '11-15 años: 6e, 5e, 4e, 3e', AC), ('Lycée', '15-18 años: seconde, première, terminale', C2), ('Notas', 'sobre 20 (10/20 es aprobado)', C3),
             ('Miércoles', 'en muchos colegios, tarde libre', C4), ('Comidas', 'déjeuner hacia las 12 h, dîner hacia las 19-20 h', C5), ('14 juillet', 'fiesta nacional', MU)]
    f2 = tabla(rows2, x2=110, size=12.5, label='La vida diaria en Francia')
    return [('Dónde se habla francés', f1, 'Es lengua oficial en una treintena de países y se enseña en todo el mundo.'),
            ('El colegio y el día a día', f2, 'En Francia, la clase de 4e equivale a nuestro 2.º de ESO, y la de 3e, a 4.º.')]


T = dict(
    n=11, id='francophonie', titulo='La francophonie et la vie quotidienne', bloque='Culture', saberes=['C1', 'A5', 'C2'],
    objetivo='Conocer dónde se habla francés, algunos rasgos de la vida diaria en Francia y en otros países francófonos, y el vocabulario para hablar del instituto, el ocio y el medio ambiente.',
    flash=[
        'Unos 320 millones de francófonos en el mundo (estimación de la OIF, 2022).',
        'Más de la mitad viven en África; Kinshasa es una de las mayores ciudades francófonas.',
        'El francés es lengua de trabajo de la ONU, la UE y los Juegos Olímpicos.',
        'En Francia: collège (11-15) y lycée (15-18); notas sobre 20.',
        'Diferencias: en Quebec, «magasiner» (ir de compras) y «courriel» (correo electrónico).',
    ],
    cero=[
        'Francofonía = el conjunto de personas y países que usan el francés.',
        'El francés de Francia, Bélgica, Quebec o Senegal comparte la gramática; cambian el acento y algunas palabras.',
        'Francia es vecina de España y uno de sus principales socios: muchos turistas franceses visitan la Región de Murcia.',
    ],
    fondo=[
        ('Un idioma en cinco continentes', r'''<p>El francés es lengua oficial en Francia, Bélgica, Suiza, Luxemburgo, Mónaco, Canadá (con Quebec), Haití y numerosos países de África occidental y central. En el Magreb no es oficial, pero se usa mucho en la enseñanza y los negocios. La Organización Internacional de la Francofonía (OIF) reúne a los países que comparten la lengua. Según sus estimaciones, la mayoría de los hablantes del futuro serán africanos.</p>'''),
        ('La vida de un adolescente en Francia', r'''<p><i>Je m’appelle Inès, j’ai quinze ans et je suis en troisième dans un collège de Montpellier. Les cours commencent à 8 h et finissent vers 17 h. Le mercredi après-midi, je fais du handball. Le midi, je mange à la cantine. En juin, je passe le brevet.</i> El <b>brevet</b> es el examen al final del collège.</p>'''),
        ('Vocabulario útil', r'''<p><b>Ocio</b>: <i>faire du sport, jouer de la guitare, sortir avec des amis, regarder une série</i>. <b>Tecnología</b>: <i>un portable, un ordinateur, envoyer un message, télécharger</i>. <b>Medio ambiente</b>: <i>recycler, trier les déchets, économiser l’eau, protéger le Mar Menor, les énergies renouvelables</i>. <b>Instituto</b>: <i>l’emploi du temps, la récré, les devoirs, une matière</i>.</p>
<div class="box trap"><b>Cuidado</b> faire du (deporte) pero jouer au (juego, deporte de equipo) y jouer du (instrumento): je joue au foot, je joue du piano.</div>'''),
    ],
    reel='f2-t11-francophonie', sim=('francophonie', 'Tour de la francophonie', 'Elige un país o región francófona: verás su continente, su capital, una palabra o expresión local y un dato curioso.'),
    ejemplos=[
        dict(t='Comprensión', enun='Lis le texte d’Inès : à quelle heure finissent ses cours ? Que fait-elle le mercredi ?',
             sol='<p>Busca las horas y el día en el texto.</p><p class="sol-ok">Ses cours finissent vers 17 h. Le mercredi après-midi, elle fait du handball.</p>'),
        dict(t='Mediación', enun='Un turista francés te pregunta en el puerto de Cartagena: «Où est-ce qu’on peut acheter des billets pour le bateau ?» Explícaselo a tu tío, que no sabe francés.',
             sol='<p>Mediar es transmitir la idea, no traducir palabra por palabra.</p><p class="sol-ok">Pregunta dónde se compran los billetes para el barco.</p>'),
        dict(t='Vocabulario', enun='Complète : «Je joue ___ basket et ___ guitare, et je fais ___ natation.»',
             sol='<p>jouer à + deporte, jouer de + instrumento, faire de + actividad.</p><p class="sol-ok">au / de la / de la.</p>'),
    ],
    test=[
        dict(q='¿En qué continente vive la mayoría de los francófonos?', o=[
            ('África', True, 'Según la OIF, más de la mitad.'),
            ('Europa', False, 'Francia tiene unos 68 millones de habitantes: no son mayoría.'),
            ('América', False, 'Quebec y Haití suman pocos millones.'),
            ('Asia', False, 'Es muy minoritario allí.')]),
        dict(q='Una nota de 12/20 en Francia es…', o=[
            ('un aprobado', True, 'Se aprueba con 10 sobre 20.'),
            ('un suspenso', False, 'Supera el 10.'),
            ('una matrícula', False, 'Sería cercana a 20.'),
            ('imposible', False, 'Se puntúa sobre 20.')]),
        dict(q='Je joue ___ piano.', o=[
            ('du', True, 'jouer de + instrumento: de + le = du.'),
            ('au', False, 'au es para deportes.'),
            ('le', False, 'Falta la preposición.'),
            ('à la', False, 'piano es masculino y lleva de.')]),
        dict(q='«Courriel» es una palabra típica de…', o=[
            ('Quebec', True, 'Allí se prefiere a «e-mail».'),
            ('Bélgica', False, 'Se usa sobre todo en Quebec.'),
            ('Senegal', False, 'Se usa sobre todo en Quebec.'),
            ('Mónaco', False, 'Se usa sobre todo en Quebec.')]),
    ],
    trucos=['Escucha radio y música de distintos países francófonos.', 'Apunta las palabras propias de Quebec o Bélgica que descubras.', 'Mediar = explicar la idea con palabras sencillas.'],
    errores=['Pensar que el francés solo se habla en Francia.', '*Je joue le football → Je joue au football.', 'Traducir palabra por palabra al mediar.'],
    videos=[('NKjdGkygGm0', 'Où parle-t-on le français dans le monde ?', 'Le monde en cartes')],
    mas=r'''<p>Elige un país francófono de África o América y prepara una presentación de un minuto en francés: dónde está, su capital, cómo es su bandera y algo que te llame la atención.</p>''',
)
