from svgs import *
from ._fig import tabla


def figs():
    rows = [('Informal email', 'Hi Sam, / Thanks for… / Write soon, / Love, Ana', AC), ('Formal email', 'Dear Sir or Madam, / I am writing to… / Yours faithfully,', C2),
            ('Story', 'set the scene → problem → climax → ending; past tenses', C3), ('Opinion essay', 'intro + opinion → reasons → other view → conclusion', C4)]
    f1 = tabla(rows, x2=120, size=12, label='Tipos de texto y estructura')
    rows2 = [('Adding', 'also, moreover, in addition', AC), ('Contrast', 'but, however, although', C2), ('Cause / result', 'because, so, therefore', C3),
             ('Sequence', 'first, then, finally', C4), ('Opinion', 'in my opinion, I believe', C5), ('Conclusion', 'to sum up, all in all', C6)]
    f2 = tabla(rows2, x2=120, size=12.5, label='Linkers')
    return [('Estructuras', f1, 'Cada tipo de texto tiene un esqueleto y un registro.'),
            ('Conectores', f2, 'Los linkers ordenan las ideas y suben la nota.')]


T = dict(
    n=12, id='writing', titulo='Reading and writing: emails, stories and opinion essays', bloque='Writing', saberes=['A1', 'A2', 'A6', 'A7', 'B2', 'C1'],
    objetivo='Leer textos de distintos tipos buscando la idea general y los detalles, y escribir correos, historias y textos de opinión de 100-150 palabras bien organizados y con conectores.',
    flash=[
        'Reading: primero la idea general (skimming), luego el dato concreto (scanning).',
        'Email informal: saludo, motivo, contenido, despedida; contracciones.',
        'Formal: Dear…, I am writing to…, sin contracciones, Yours faithfully/sincerely.',
        'Opinion essay: 4 párrafos, tesis clara, razones con ejemplos, conclusión.',
        'Revisa: tiempos verbales, -s de 3.ª persona, conectores, ortografía.',
    ],
    cero=[
        'Leer bien es saber qué buscas antes de leer.',
        'Escribir bien es planificar: idea, esquema, borrador y revisión.',
        'Cada texto tiene un registro: no escribes igual a un amigo que a un director.',
    ],
    fondo=[
        ('Reading', r'''<p><b>Skimming</b>: lee título, primeras líneas de cada párrafo y la última frase para captar la idea. <b>Scanning</b>: busca palabras clave, nombres y números para encontrar un dato. En ejercicios de verdadero/falso, justifica con una cita del texto. Deduce el significado de palabras por el contexto antes de ir al diccionario.</p>'''),
        ('Emails y stories', r'''<p><b>Informal</b>: <i>Hi Tom, Thanks for your email! Guess what? … Write back soon, Ana</i>. <b>Formal</b>: <i>Dear Sir or Madam, I am writing to ask for information about… I look forward to hearing from you. Yours faithfully, Ana López</i>. <b>Story</b>: presenta lugar y personajes, plantea un problema, crea tensión y resuelve; usa past simple y continuous, adjetivos y conectores de tiempo (<i>suddenly, after a while, in the end</i>).</p>'''),
        ('Opinion essay', r'''<p>1) Introducción con tu opinión. 2) Dos razones con ejemplos. 3) La opinión contraria y por qué no te convence. 4) Conclusión que resume. Ejemplo de tema: <i>Should mobile phones be banned in schools?</i> Usa <i>In my opinion, Firstly, Moreover, However, To sum up</i>.</p>
<div class="box trap"><b>Cuidado</b> Cuenta las palabras: pasarte o quedarte corto resta puntos.</div>'''),
    ],
    reel='i4-t12-writing', sim=('essay', 'Writing checker', 'Escribe o pega tu texto: el simulador cuenta palabras y párrafos, detecta conectores y avisa de rasgos informales.'),
    ejemplos=[
        dict(t='Registro', enun='Make it formal: «Hi! I wanna know how much the course costs. Thanks!»',
             sol='<p>Sin contracciones, saludo y cierre formales.</p><p class="sol-ok">Dear Sir or Madam, I am writing to ask about the price of the course. I look forward to hearing from you. Yours faithfully, …</p>'),
        dict(t='Story opening', enun='Write a first sentence for a story set in Cabo de Palos.',
             sol='<p>Lugar, tiempo y ambiente.</p><p class="sol-ok">It was a windy evening in Cabo de Palos and the lighthouse was already shining when we heard a strange noise.</p>'),
        dict(t='Essay plan', enun='Plan an opinion essay: «Is it better to live in a city or in a village?»',
             sol='<p>Intro + opinión; razones (servicios, ocio); contraargumento (tranquilidad, naturaleza); conclusión.</p><p class="sol-ok">4 párrafos con linkers.</p>'),
    ],
    test=[
        dict(q='Which closing is formal?', o=[
            ('Yours faithfully,', True, 'Para «Dear Sir or Madam».'),
            ('Love,', False, 'Muy informal.'),
            ('See ya!', False, 'Informal.'),
            ('Bye!', False, 'Informal.')]),
        dict(q='Scanning means…', o=[
            ('looking for a specific piece of information', True, 'Buscar un dato.'),
            ('reading for the general idea', False, 'Eso es skimming.'),
            ('reading aloud', False, 'No.'),
            ('translating every word', False, 'No.')]),
        dict(q='Which linker introduces a contrast?', o=[
            ('However', True, 'Contraste.'),
            ('Moreover', False, 'Adición.'),
            ('Therefore', False, 'Consecuencia.'),
            ('Firstly', False, 'Orden.')]),
        dict(q='An opinion essay should have…', o=[
            ('an introduction, reasons, the opposite view and a conclusion', True, 'Estructura clásica.'),
            ('only one long paragraph', False, 'Mejor varios párrafos.'),
            ('a story with dialogue', False, 'Eso es una narración.'),
            ('no linkers', False, 'Los linkers son clave.')]),
    ],
    trucos=['Haz un esquema de 2 minutos antes de escribir.', 'Usa al menos cuatro conectores distintos.', 'Deja 5 minutos para revisar.'],
    errores=['Mezclar registro formal e informal.', 'No dividir en párrafos.', 'Traducir literalmente del español.'],
    videos=[('EzoB74hcfvE', 'Cómo escribir un opinion essay: estructura, ejemplos y frases útiles', 'Peleando El Inglés')],
    mas=r'''<p>Escribe una reseña (review) de 120 palabras de un lugar de la Región que te guste para una web de viajes en inglés imaginaria: qué es, qué se puede hacer y tu recomendación.</p>''',
)
