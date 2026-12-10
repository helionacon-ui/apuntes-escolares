from svgs import *
from ._fig import tabla


def figs():
    rows = [('1. Skim', 'lee rápido: tema e idea general', AC), ('2. Read the questions', 'subraya palabras clave', C2), ('3. Scan', 'busca la parte exacta del texto', C3),
            ('4. Justify', 'cita las palabras del texto (True/False)', C4), ('5. Paraphrase', 'responde con tus palabras', C6)]
    f1 = tabla(rows, w=600, x2=150, size=12.5, label='Estrategia de lectura')
    rows = [('Informal email', 'Hi Sam, / Thanks for… / Write soon, / contracciones', AC), ('Story', 'pasado, conectores de tiempo, final claro', C2), ('Opinion essay', 'intro + 2 párrafos + conclusión; formal', C3),
            ('Formal email', 'Dear Sir or Madam, / I am writing to… / Yours faithfully,', C4), ('Revisar', 'tiempos, -s de 3.ª persona, ortografía, conectores', C6)]
    f2 = tabla(rows, w=600, x2=130, size=12.5, label='Tipos de redacción y revisión')
    return [('Leer', f1, 'Primero las preguntas, después el texto: ahorrarás tiempo.'),
            ('Escribir', f2, 'El registro (formal o informal) depende del destinatario.')]


T = dict(
    n=12, id='writing', titulo='Reading and writing: emails, stories and opinion essays', bloque='Writing', saberes=['A1', 'A2', 'A7', 'A8', 'B2', 'C1'],
    objetivo='Aplicar estrategias de comprensión lectora (skimming, scanning, justificar con el texto) y planificar, escribir y revisar correos informales y formales, relatos y ensayos de opinión.',
    flash=[
        'Skimming: idea general; scanning: dato concreto.',
        'True/False: justifica copiando la parte exacta del texto.',
        'Informal: contracciones, Hi…, Love/Best wishes. Formal: Dear Sir or Madam…, Yours faithfully.',
        'Ensayo de opinión: introducción con tesis, dos párrafos de argumentos, conclusión.',
        'Revisa: tiempos verbales, concordancia, conectores, ortografía.',
    ],
    cero=[
        'No hace falta entender todas las palabras para entender un texto.',
        'Antes de escribir, haz un esquema de los párrafos.',
        'Escribe para alguien: un amigo, un profesor, un periódico…',
    ],
    fondo=[
        ('Comprensión lectora', r'''<p>Lee primero el título y las preguntas; después haz un <b>skimming</b> del texto para captar el tema. Para cada pregunta, haz <b>scanning</b> buscando palabras clave o sinónimos. En los ejercicios de verdadero/falso hay que <b>justificar</b> con la cita mínima que lo demuestra. Deduce el significado de palabras desconocidas por el contexto y por su forma (prefijos, sufijos, cognados).</p>'''),
        ('Correo informal y relato', r'''<p>Correo a un amigo: saludo (<i>Hi Alex,</i>), frase de contacto (<i>Thanks for your email! Sorry I haven't written for ages.</i>), cuerpo en párrafos, despedida (<i>Write back soon! / Best wishes,</i>). Relato: título, presentación del lugar y personajes, problema, clímax y final; tiempos narrativos y adjetivos expresivos (<i>terrified, exhausted, amazing</i>).</p>'''),
        ('Ensayo de opinión', r'''<p><b>Introducción</b>: presenta el tema y tu opinión (<i>In my opinion, … / I strongly believe that…</i>). <b>Desarrollo</b>: un argumento por párrafo con ejemplos (<i>Firstly, … Moreover, … For example, …</i>). Puedes incluir el punto de vista contrario (<i>On the other hand, some people argue that…</i>). <b>Conclusión</b>: resume y reafirma (<i>To sum up, …</i>). Registro formal: sin contracciones ni exclamaciones.</p>'''),
        ('Correo formal', r'''<p><i>Dear Sir or Madam,</i> (si no conoces el nombre) → <i>Yours faithfully,</i>; <i>Dear Ms López,</i> → <i>Yours sincerely,</i>. Primera frase con el motivo: <i>I am writing to apply for / complain about / ask for information about…</i>. Cierre: <i>I look forward to hearing from you.</i></p>
<div class="box trap"><b>Cuidado</b> En inglés los días, meses, idiomas y nacionalidades van con mayúscula: <i>Monday, July, Spanish</i>.</div>'''),
    ],
    reel='i1-t12-writing', sim=('essay', 'Essay checker', 'Escribe o pega tu ensayo: el simulador cuenta palabras y párrafos, detecta conectores y avisa de rasgos informales.'),
    ejemplos=[
        dict(t='Justificar', enun='Text: «Although Cartagena is famous for its Roman remains, many tourists come for its festivals, such as Carthagineses y Romanos in September.» True or false: «Tourists only visit Cartagena to see Roman ruins.»',
             sol=r'''<p class="sol-ok">False: «many tourists come for its festivals, such as Carthagineses y Romanos».</p>'''),
        dict(t='Abrir un correo informal', enun='Write the first lines of a reply to your English friend Jess, who asked about your summer.',
             sol=r'''<p class="sol-ok">Hi Jess, Thanks for your email! It was great to hear from you. You asked me about my summer, so here's the news: …</p>'''),
        dict(t='Introducción de ensayo', enun='Write an introduction for: «Should mobile phones be allowed in class?»',
             sol=r'''<p class="sol-ok">Nowadays almost every teenager has a smartphone, and many schools are wondering whether to allow them in class. In my opinion, they should be allowed only for specific educational activities.</p>'''),
    ],
    test=[
        dict(q='Reading quickly to get the general idea is…', o=[('skimming', True, 'Idea general.'), ('scanning', False, 'Dato concreto.'), ('summarising', False, 'No.'), ('translating', False, 'No.')]),
        dict(q='A formal email to an unknown person ends with…', o=[('Yours faithfully,', True, 'Con Dear Sir or Madam.'), ('Love,', False, 'Informal.'), ('See you!', False, 'Informal.'), ('Yours sincerely,', False, 'Con nombre.')]),
        dict(q='In an opinion essay you should avoid…', o=[('contractions and exclamations', True, 'Registro formal.'), ('linkers', False, 'Son necesarios.'), ('paragraphs', False, 'Necesarios.'), ('examples', False, 'Ayudan.')]),
        dict(q='«I am writing to ___ about the delay.»', o=[('complain', True, 'Motivo del correo.'), ('complaining', False, 'Tras to infinitivo.'), ('complaint', False, 'Sustantivo.'), ('complained', False, 'No.')]),
    ],
    trucos=['Esquema antes de escribir: 4 párrafos.', 'Usa al menos cinco conectores distintos.', 'Deja 5 minutos para revisar.'],
    errores=['Mezclar registro formal e informal.', 'Justificar con párrafos enteros.', 'Escribir sin párrafos.'],
    videos=[('EzoB74hcfvE', 'Cómo escribir un opinion essay: estructura, ejemplos y frases útiles', 'Peleando El Inglés')],
    mas=r'''<p>Lee noticias adaptadas para estudiantes en sitios como News in Levels o BBC Learning English y practica resumiendo cada una en tres frases.</p>''',
)
