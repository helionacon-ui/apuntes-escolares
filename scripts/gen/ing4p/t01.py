from svgs import *
from ._fig import tabla


def figs():
    rows = [('I', 'am · have got', AC), ('You / We / They', 'are · have got', C2), ('He / She / It', 'is · has got', C4)]
    f1 = tabla(rows, w=340, x2=160, size=16, label='Be and have got')
    rows2 = [('grandad / granny', 'abuelo / abuela', AC), ('mum / dad', 'mamá / papá', C2), ('brother / sister', 'hermano / hermana', C3), ('uncle / aunt', 'tío / tía', C4), ('cousin', 'primo / prima', C5)]
    f2 = tabla(rows2, x2=170, size=15, label='My family')
    return [('Two important verbs', f1, 'I’m 9 (tengo 9 años): la edad va con «be».'),
            ('The family', f2, '«Cousin» sirve para chico y para chica.')]


T = dict(
    n=1, id='me-family', titulo='Hello! Me and my family', bloque='Me and my world', saberes=['A3', 'A4', 'A5', 'A2'],
    objetivo='Saludar, presentarse y presentar a la familia con be y have got, y usar my, your, his y her.',
    flash=[
        'Hello! I’m Lucía. I’m 9. I’m from Cartagena.',
        'be: I am, you are, he/she/it is, we/they are.',
        'have got: I have got, he/she has got.',
        'his = de él · her = de ella.',
        'Good morning! · Goodbye! · See you!',
    ],
    cero=[
        '«Be» significa ser y estar.',
        '«Have got» significa tener.',
        'Decimos I’m y she’s, en forma corta.',
    ],
    fondo=[
        ('Introduce yourself', r'''<p>Di tu nombre, tu edad y de dónde eres:</p>
<p><i>Hi! I’m Pablo. I’m nine. I’m from Murcia.</i></p>
<p>Preguntas: <i>What’s your name? How old are you? Where are you from?</i></p>'''),
        ('Be and have got', r'''<p><b>Be</b>: <i>I am (I’m), you are, he is (he’s), she is (she’s), we are, they are</i>.</p>
<p><b>Have got</b>: <i>I’ve got a dog. She’s got two brothers. I haven’t got a cat.</i></p>
<div class="box trap"><b>Cuidado</b> «Tengo 9 años» es <i>I’m 9</i>, no *<i>I have 9</i>.</div>'''),
        ('My family', r'''<p><i>This is my family. My dad is Juan. My mum is Rosa. I’ve got one sister. Her name is Ana. My grandad lives in Lorca. His name is Pedro.</i></p>'''),
    ],
    reel='i4p-t1-hello', sim=('tobe', 'Be or have got?', 'Completa cada frase con la forma correcta de be o have got, o con his y her.'),
    ejemplos=[
        dict(t='Presentarse', enun='Write about you: name, age, town.',
             sol='<p>Usa «be» tres veces.</p><p class="sol-ok">I’m Marta. I’m 9. I’m from Águilas.</p>'),
        dict(t='Have got', enun='Translate: «Mi hermano tiene un perro».',
             sol='<p>He → has got.</p><p class="sol-ok">My brother has got a dog.</p>'),
        dict(t='His / her', enun='Complete: «This is Tom. ___ dog is black. This is Sara. ___ cat is white».',
             sol='<p>De él: his. De ella: her.</p><p class="sol-ok">His / Her.</p>'),
    ],
    test=[
        dict(q='How old ___ you?', o=[
            ('are', True, 'you → are.'),
            ('is', False, 'Con you es «are».'),
            ('have', False, 'La edad va con be.'),
            ('am', False, 'Am es solo con I.')]),
        dict(q='She ___ got a brother.', o=[
            ('has', True, 'he/she → has got.'),
            ('have', False, 'Con she es «has».'),
            ('is', False, 'No.'),
            ('are', False, 'No.')]),
        dict(q='«Tía» in English is…', o=[
            ('aunt', True, 'aunt = tía; uncle = tío.'),
            ('uncle', False, 'Es tío.'),
            ('cousin', False, 'Es primo o prima.'),
            ('granny', False, 'Es abuela.')]),
        dict(q='This is Luis. ___ house is big.', o=[
            ('His', True, 'De él.'),
            ('Her', False, 'Her es de ella.'),
            ('My', False, 'No es mío.'),
            ('Your', False, 'No.')]),
    ],
    trucos=['Practica tu presentación delante del espejo.', 'Dibuja tu árbol familiar con los nombres en inglés.'],
    errores=['Decir *I have 9 years.', 'Confundir his y her.', 'Olvidar «got» en have got.'],
    videos=[('2TM6I4G0Hkg', 'This is my family: family members song', 'Maria Muttoni Edu')],
    mas=r'''<p>Haz una ficha «All about me» con un dibujo tuyo, tu edad, tu familia y tu mascota.</p>''',
)
