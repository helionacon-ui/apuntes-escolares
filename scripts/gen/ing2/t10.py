from svgs import *
from ._fig import tabla


def figs():
    rows = [('Adición', 'moreover, furthermore, in addition, besides', AC), ('Contraste', 'however, although, despite, whereas, nevertheless', C4),
            ('Causa', 'because, since, as, due to, because of', C3), ('Consecuencia', 'so, therefore, as a result, consequently', C6),
            ('Finalidad', 'to, in order to, so that', C5), ('Ejemplo', 'for example, for instance, such as', MU),
            ('Orden', 'firstly, then, finally, to begin with', AC), ('Conclusión', 'in conclusion, to sum up, all in all', C4)]
    f1 = tabla(rows, x2=120, size=12, label='Conectores del inglés agrupados por función')
    pistas = [('Antes: a / an / the', '→ sustantivo o adjetivo', AC), ('Antes: can / will / to', '→ verbo en infinitivo', C6), ('Detrás: of / in / at…', '→ sustantivo', C3),
              ('Preposición + ?', '→ verbo en -ing (without saying)', C5), ('enjoy, avoid, mind + ?', '→ -ing', C4), ('want, decide, hope + ?', '→ to + infinitivo', MU),
              ('despite / in spite of', '→ sustantivo o -ing, nunca sujeto + verbo', C4)]
    b = ''
    for k, (a, t, c) in enumerate(pistas):
        y = 8 + k * 30
        b += f'<rect x="8" y="{y}" width="404" height="26" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(16, y + 18, a, c, 12, 'start', True) + txt(404, y + 18, t, FG, 11.5, 'end')
    f2 = svg(420, 222, b, 'Pistas gramaticales para rellenar huecos')
    return [('Conectores', f1, 'En el hueco, el conector debe encajar en significado y en gramática: although va con oración; despite, con sustantivo o -ing.'),
            ('Leer el hueco', f2, 'Lo que hay justo antes y justo después del hueco decide qué clase de palabra cabe.')]


T = dict(
    n=10, id='useofenglish', titulo='Use of English: linkers, gerunds and infinitives, gap-fill', bloque='Use of English', saberes=['A4', 'A5', 'A6'],
    objetivo='Resolver el texto con huecos de opción múltiple usando conectores, preposiciones, verbos con -ing o infinitivo, artículos y colocaciones.',
    flash=[
        'La pregunta 4 es un texto con unos 15 huecos y tres opciones (A, B, C) por hueco.',
        'Mira antes y después del hueco: la gramática descarta opciones aunque no sepas el significado.',
        'Although / even though + oración; despite / in spite of + sustantivo o -ing.',
        'Después de preposición, siempre -ing: interested in learning, before leaving.',
        'Verbos + -ing: enjoy, avoid, mind, suggest, finish. Verbos + to: want, decide, hope, manage, refuse.',
    ],
    cero=[
        'El texto con huecos comprueba si usas bien las piezas pequeñas del idioma: conectores, preposiciones, artículos, formas verbales.',
        'Primero lee el texto entero para saber de qué va. Después decide cada hueco mirando la frase completa.',
        'Si no sabes la respuesta, descarta: casi siempre hay una opción gramaticalmente imposible.',
    ],
    fondo=[
        ('Contraste: la trampa más frecuente', r'''<ul><li><i><b>Although</b> it was raining, we went out.</i> (+ oración)</li><li><i><b>Despite</b> the rain / <b>Despite</b> being tired, we went out.</i> (+ sustantivo o -ing)</li><li><i>It was raining. <b>However</b>, we went out.</i> (entre frases, con coma)</li><li><i>Ana loves the beach, <b>whereas</b> her brother prefers the mountains.</i> (comparación de contrarios)</li></ul>'''),
        ('Gerundio o infinitivo', r'''<p>Algunos verbos cambian de significado: <i>I <b>stopped to buy</b> water</i> (paré para comprar) frente a <i>I <b>stopped buying</b> water</i> (dejé de comprar). <i>Remember <b>to lock</b> the door</i> (no lo olvides) frente a <i>I remember <b>locking</b> it</i> (recuerdo haberlo hecho). <i>Used to + inf.</i> (antes solía) frente a <i>be used to + -ing</i> (estar acostumbrado).</p>
<div class="box trap"><b>Cuidado</b> <i>Look forward <b>to seeing</b> you</i>: aquí <i>to</i> es preposición, así que va con -ing.</div>'''),
        ('Colocaciones y preposiciones', r'''<p>Aprende bloques: <i>depend <b>on</b>, interested <b>in</b>, good <b>at</b>, afraid <b>of</b>, responsible <b>for</b>, take part <b>in</b>, make progress, do research, pay attention, raise awareness</i>. En la PAU de Murcia los textos tratan temas actuales (tecnología, viajes, consumo), así que conviene saber vocabulario de esos campos.</p>'''),
    ],
    reel='i-t10-useofenglish', sim=('cloze', 'Gap-fill trainer', 'Rellena los huecos de un texto sobre la huerta de Murcia eligiendo A, B o C. Al corregir, cada fallo explica qué pista del hueco lo resolvía.'),
    ejemplos=[
        dict(t='Contraste', enun=r'''<p>Choose: <i>«___ the high temperatures, thousands of people walked in the Bando de la Huerta parade.»</i> A) Although B) Despite C) However</p>''',
             sol=r'''<p><b>B) Despite</b>: detrás viene un sintagma nominal (<i>the high temperatures</i>), sin verbo. <i>Although</i> necesitaría oración y <i>however</i> va entre frases.</p>'''),
        dict(t='Gerundio', enun=r'''<p>Choose: <i>«Many tourists are interested in ___ the mines of La Unión.»</i> A) visit B) to visit C) visiting</p>''',
             sol=r'''<p><b>C) visiting</b>: detrás de la preposición <i>in</i> siempre va -ing.</p>'''),
        dict(t='Colocación', enun=r'''<p>Choose: <i>«The campaign aims to ___ awareness of plastic pollution.»</i> A) rise B) raise C) arise</p>''',
             sol=r'''<p><b>B) raise</b>: <i>raise awareness</i> (concienciar) es una colocación fija. <i>Raise</i> lleva objeto; <i>rise</i> y <i>arise</i> no.</p>'''),
    ],
    test=[
        dict(q='«___ he was tired, he finished the race.»', o=[
            ('Although', True, '+ oración.'),
            ('Despite', False, 'Despite no va con sujeto + verbo.'),
            ('However', False, 'Va entre frases, no subordina.'),
            ('Because of', False, 'Causa, y + sustantivo.')]),
        dict(q='«I’m looking forward to ___ you.»', o=[
            ('seeing', True, 'To es preposición aquí.'),
            ('see', False, 'No es to + infinitivo.'),
            ('saw', False, 'No.'),
            ('be seeing', False, 'No.')]),
        dict(q='«They decided ___ the bus.»', o=[
            ('to take', True, 'decide + to + infinitivo.'),
            ('taking', False, 'decide no va con -ing.'),
            ('take', False, 'Falta to.'),
            ('took', False, 'No.')]),
        dict(q='«I’m used to ___ up early.»', o=[
            ('getting', True, 'be used to + -ing: estar acostumbrado.'),
            ('get', False, 'Eso sería used to + inf. (solía), sin be.'),
            ('got', False, 'No.'),
            ('have got', False, 'No.')]),
    ],
    trucos=['Tapa las opciones y piensa qué pondrías tú; luego busca la más parecida.', 'Preposición + -ing, siempre.', 'Although + sujeto + verbo; despite + sustantivo.'],
    errores=['«Despite it was raining».', '«I’m interested in learn».', 'Confundir rise (subir, sin objeto) y raise (subir algo).'],
    videos=[('K-TDCD_IHn0', 'Although y despite', 'Easy HomeworkS'),
            ('Ulay6SRJkQA', 'Gerundio o infinitivo', 'Inglés Fácil con Monica Cely')],
    mas=r'''<p>Haz tu propio texto con huecos: copia un párrafo de una noticia en inglés, borra los conectores y las preposiciones y rellénalo una semana después.</p>''',
)
