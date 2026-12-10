from svgs import *
from ._fig import tabla


def figs():
    rows = [('1st, 2nd, 3rd', 'first, second, third', AC), ('4th-20th', 'fourth, fifth, ninth, twelfth, twentieth', C2), ('21st', 'twenty-first', C3),
            ('Fechas', 'on the 3rd of May / on May 3rd', C4), ('Años', '2025: twenty twenty-five', C5), ('Horas', 'quarter past, half past, quarter to', C6)]
    f1 = tabla(rows, x2=110, size=12.5, label='Numbers, dates and time')
    rows2 = [('Family', 'parents, grandparents, aunt, uncle, cousin', AC), ('House', 'kitchen, living room, bedroom, bathroom, garden', C2), ('School', 'subjects, timetable, break, homework', C3),
             ('Town', 'square, market, harbour, library, town hall', C4), ('Food', 'breakfast, lunch, dinner, vegetables, fruit', C5), ('Free time', 'play, watch, read, swim, hang out', C6)]
    f2 = tabla(rows2, x2=100, size=12.5, label='Vocabulary areas')
    return [('Números y fechas', f1, 'Los ordinales se usan en las fechas: the twelfth of October.'),
            ('Léxico básico', f2, 'Aprende el vocabulario por temas y con ejemplos de tu vida.')]


T = dict(
    n=11, id='vocabulary', titulo='Vocabulary: numbers, dates, family, home and town', bloque='Vocabulary', saberes=['A5', 'B1', 'C1'],
    objetivo='Usar con soltura los números cardinales y ordinales, las fechas y la hora, y el vocabulario básico de la familia, la casa, la escuela, la ciudad y la comida, aprovechando los cognados y evitando los falsos amigos.',
    flash=[
        'Ordinales: first, second, third, fourth… twenty-first.',
        'Fechas: the 12th of October; años de dos en dos.',
        'Hora: half past seven, quarter to nine.',
        'Cognados: hospital, museum, chocolate. Falsos amigos: actually, carpet, library.',
        'Días y meses con mayúscula: Monday, July.',
    ],
    cero=[
        'Los números y las fechas aparecen en todos los exámenes orales.',
        'Muchas palabras se parecen al español… y otras engañan.',
        'Aprende palabras en grupos y en frases.',
    ],
    fondo=[
        ('Números, fechas y horas', r'''<p>Cardinales: <i>thirteen</i> (13) / <i>thirty</i> (30) se distinguen por el acento. Ordinales: <i>first, second, third, fourth, fifth, eighth, ninth, twelfth, twentieth</i>. Fechas: escribimos <i>12th October</i> y decimos <i>the twelfth of October</i>. Años: <i>1492 = fourteen ninety-two</i>; <i>2025 = twenty twenty-five</i>. Hora: <i>It’s ten past four, half past six, quarter to nine</i>.</p>'''),
        ('Vocabulario temático', r'''<p><b>Familia</b>: <i>mother, father, brother, sister, grandparents, aunt, uncle, cousin</i>. <b>Casa</b>: <i>kitchen, living room, bedroom, bathroom, balcony</i>. <b>Escuela</b>: <i>Maths, Science, PE, timetable, break</i>. <b>Ciudad</b>: <i>square, market, harbour, town hall, bus station</i>. <b>Comida</b>: <i>breakfast, lunch, dinner, a sandwich, salad, rice</i>.</p>'''),
        ('Cognados y falsos amigos', r'''<p>Los <b>cognados</b> se parecen y significan lo mismo: <i>animal, family, important, museum</i>. Los <b>falsos amigos</b> engañan: <i>library</i> = biblioteca (librería es <i>bookshop</i>); <i>carpet</i> = alfombra; <i>actually</i> = en realidad; <i>embarrassed</i> = avergonzado; <i>exit</i> = salida (éxito es <i>success</i>).</p>
<div class="box trap"><b>Cuidado</b> Los días, meses, idiomas y nacionalidades van con mayúscula en inglés: <i>Monday, May, Spanish</i>.</div>'''),
    ],
    reel='i1e-t11-vocabulary', sim=('numeros', 'Listen to numbers and dates', 'Pulsa para escuchar un número, una fecha o una hora y escribe lo que oyes; luego comprueba.'),
    ejemplos=[
        dict(t='Fechas', enun='Say these dates: 25/12, 1/1, 3/5/2025.',
             sol='<p>Ordinal + of + mes.</p><p class="sol-ok">the twenty-fifth of December; the first of January; the third of May, twenty twenty-five.</p>'),
        dict(t='Hora', enun='Write the time: 7:30, 9:45, 3:15.',
             sol='<p>half past, quarter to, quarter past.</p><p class="sol-ok">half past seven; quarter to ten; quarter past three.</p>'),
        dict(t='Falsos amigos', enun='Translate: «I went to the library to read» and «I bought a book in a bookshop».',
             sol='<p>library ≠ librería.</p><p class="sol-ok">Fui a la biblioteca a leer. Compré un libro en una librería.</p>'),
    ],
    test=[
        dict(q='The ordinal of 12 is…', o=[
            ('twelfth', True, 'Irregular: -lfth.'),
            ('twelveth', False, 'No.'),
            ('twelvth', False, 'No.'),
            ('twentieth', False, 'Es 20.º.')]),
        dict(q='9:45 is…', o=[
            ('quarter to ten', True, 'Faltan 15 para las 10.'),
            ('quarter past nine', False, 'Eso es 9:15.'),
            ('half past nine', False, 'Eso es 9:30.'),
            ('nine forty-five past', False, 'No.')]),
        dict(q='«Library» means…', o=[
            ('biblioteca', True, 'Falso amigo.'),
            ('librería', False, 'Eso es bookshop.'),
            ('libro', False, 'No.'),
            ('libreta', False, 'No.')]),
        dict(q='Your aunt’s son is your…', o=[
            ('cousin', True, 'Primo.'),
            ('nephew', False, 'Sobrino.'),
            ('uncle', False, 'Tío.'),
            ('brother', False, 'No.')]),
    ],
    trucos=['First, second, third: los tres raros.', 'Past = y (y cuarto); to = menos.', 'Si se parece demasiado, comprueba: puede ser un falso amigo.'],
    errores=['*twelveth.', '*monday (sin mayúscula).', 'Usar library por librería.'],
    videos=[('5LxH7MfTZ4U', 'How to read dates in English (A1)', 'English WOWcabulary')],
    mas=r'''<p>Haz un calendario en inglés con los cumpleaños de tu familia y las fiestas locales (Bando de la Huerta, Fiestas de Primavera, Carthagineses y Romanos) y léelo en voz alta.</p>''',
)
