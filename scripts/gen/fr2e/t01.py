from svgs import *
from ._fig import tabla


def figs():
    rows = [('je', 'suis · ai', AC), ('tu', 'es · as', C2), ('il / elle / on', 'est · a', C3), ('nous', 'sommes · avons', C4), ('vous', 'êtes · avez', C5), ('ils / elles', 'sont · ont', C6)]
    f1 = tabla(rows, x2=150, size=13, label='Être et avoir')
    rows2 = [('Saluer', 'Bonjour ! Salut ! Bonsoir !', AC), ('Nom', 'Je m’appelle Lucía.', C2), ('Âge', 'J’ai treize ans.', C3), ('Origine', 'Je suis espagnole, j’habite à Murcie.', C4),
             ('Langues', 'Je parle espagnol et anglais.', C5), ('Prendre congé', 'Au revoir ! À bientôt ! Salut !', C6)]
    f2 = tabla(rows2, x2=130, size=13, label='Se présenter')
    return [('Deux verbes clés', f1, 'L’âge se dit avec avoir : j’ai 13 ans (no *je suis 13).'),
            ('Se présenter', f2, 'Tu para amigos; vous para adultos que no conoces o para varias personas.')]


T = dict(
    n=1, id='presenter', titulo='Se présenter : saluer, être et avoir', bloque='Communication', saberes=['A3', 'A4', 'A6'],
    objetivo='Saludar y despedirse, presentarse y presentar a otra persona (nombre, edad, nacionalidad, ciudad, idiomas), conjugar être y avoir en presente y elegir entre tu y vous.',
    flash=[
        'Je suis, tu es, il est, nous sommes, vous êtes, ils sont.',
        'J’ai, tu as, il a, nous avons, vous avez, ils ont.',
        'Edad con avoir: j’ai treize ans.',
        'Je m’appelle… · J’habite à… · Je suis espagnol(e).',
        'Tu (informal) / vous (formal o plural).',
    ],
    cero=[
        'Presentarse es lo primero que haremos en francés.',
        'Muchas letras finales no se pronuncian: est, ont.',
        'Je + vocal → j’: j’ai, j’habite.',
    ],
    fondo=[
        ('Saluer et se présenter', r'''<p>Para saludar: <i>Bonjour</i> (de día, a todos), <i>Bonsoir</i> (por la tarde-noche), <i>Salut</i> (entre amigos). Para despedirse: <i>Au revoir, À bientôt, À demain, Salut</i>. Preguntas básicas: <i>Comment tu t’appelles ? — Je m’appelle Pablo. Tu as quel âge ? — J’ai treize ans. Tu habites où ? — J’habite à Cartagena. Ça va ? — Ça va bien, merci.</i></p>'''),
        ('Être et avoir', r'''<p><b>Être</b> (ser/estar): <i>je suis, tu es, il/elle/on est, nous sommes, vous êtes, ils/elles sont</i>. <b>Avoir</b> (tener, haber): <i>j’ai, tu as, il/elle/on a, nous avons, vous avez, ils/elles ont</i>. Ojo: la edad, el hambre o el frío van con <b>avoir</b>: <i>j’ai faim, j’ai froid, j’ai 12 ans</i>. <i>On</i> se usa mucho con el sentido de «nosotros»: <i>on est en 2.º</i>.</p>'''),
        ('Nationalités et tu / vous', r'''<p>Las nacionalidades cambian en femenino: <i>espagnol → espagnole, français → française, italien → italienne, belge → belge</i>. Se escriben con minúscula. <b>Tu</b> se usa con amigos, familia y otros jóvenes; <b>vous</b>, con adultos desconocidos, profesores o con varias personas.</p>
<div class="box trap"><b>Cuidado</b> <i>Elle est espagnole</i>, no *Elle est espagnol: el adjetivo concuerda.</div>'''),
    ],
    reel='f2-t1-presenter', sim=('presente', 'Présente-toi', 'Completa cada frase con la forma correcta de être, avoir o la expresión adecuada.'),
    ejemplos=[
        dict(t='Présentation', enun='Preséntate en cuatro frases: nombre, edad, ciudad e idiomas.',
             sol='<p>Usa je m’appelle, j’ai, j’habite, je parle.</p><p class="sol-ok">Je m’appelle Marta. J’ai treize ans. J’habite à Lorca. Je parle espagnol, anglais et un peu français.</p>'),
        dict(t='Conjuguer', enun='Completa: Nous ___ (être) amis. Ils ___ (avoir) un chien. Vous ___ (être) français ?',
             sol='<p>Formas irregulares.</p><p class="sol-ok">sommes, ont, êtes.</p>'),
        dict(t='Tu ou vous', enun='¿Tu o vous? a) Hablas con tu primo. b) Preguntas el camino a una señora. c) Saludas a dos amigos.',
             sol='<p>Confianza o respeto; singular o plural.</p><p class="sol-ok">a) tu; b) vous; c) vous (plural).</p>'),
    ],
    test=[
        dict(q='J’___ douze ans.', o=[
            ('ai', True, 'Edad con avoir.'),
            ('suis', False, 'La edad no va con être.'),
            ('as', False, 'Es tu as.'),
            ('est', False, 'No.')]),
        dict(q='Ils ___ de Murcie.', o=[
            ('sont', True, 'Être, 3.ª plural.'),
            ('ont', False, 'Es avoir.'),
            ('est', False, 'Singular.'),
            ('êtes', False, 'Es vous.')]),
        dict(q='Saludo informal entre amigos:', o=[
            ('Salut !', True, 'Informal.'),
            ('Bonsoir madame', False, 'Formal.'),
            ('Enchanté de vous connaître', False, 'Formal.'),
            ('Au revoir monsieur', False, 'Despedida formal.')]),
        dict(q='Femenino de «français»:', o=[
            ('française', True, '+ e.'),
            ('françaisse', False, 'No.'),
            ('français', False, 'Es masculino.'),
            ('francesa', False, 'Es español.')]),
    ],
    trucos=['Edad, hambre, frío: avoir.', 'Je + vocal = j’.', 'Profesor → vous.'],
    errores=['*Je suis 13 ans.', '*Elle est espagnol.', '*Je ai.'],
    videos=[('AsXx6Hs8shY', 'Verbos être y avoir en francés (conjugación)', 'Francés con Felipe')],
    mas=r'''<p>Graba (o escribe) una presentación de 30 segundos en francés para un intercambio con un instituto de Francia: nombre, edad, ciudad, familia y gustos.</p>''',
)
