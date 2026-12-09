from svgs import *


def figs():
    def ts(t, c=None, bold=False):
        return f'<tspan fill="{c or FG}"' + (' font-weight="700"' if bold else '') + f'>{t}</tspan>'
    b = f'<text x="10" y="28" font-size="14">' + ts('Los vecinos', C6, True) + ts(' de Lo Pagán llevan años denunciando') + '</text>'
    b += f'<text x="10" y="50" font-size="14">' + ts('el problema. ') + ts('Ellos', C4, True) + ts(' saben que la laguna necesita') + '</text>'
    b += f'<text x="10" y="72" font-size="14">' + ts('ayuda; ') + ts('los ribereños', C5, True) + ts(' piden hechos, no promesas.') + '</text>'
    b += f'<text x="10" y="94" font-size="14">' + ts('Lo que ocurre es ') + ts('esto', C3, True) + ts(': ') + ts('la laguna se ahoga', C3) + ts('.') + '</text>'
    notas = [('«Ellos» → «los vecinos»', 'anáfora: remite a algo anterior', C4), ('«los ribereños» → «los vecinos»', 'sinonimia contextual: evita repetir', C5), ('«esto» → «la laguna se ahoga»', 'catáfora: anticipa lo que sigue', C3)]
    for k, (a, t, c) in enumerate(notas):
        y = 118 + k * 32
        b += f'<rect x="8" y="{y}" width="404" height="28" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(16, y + 19, a, c, 12, 'start', True) + txt(404, y + 19, t, FG, 11, 'end')
    f1 = svg(420, 220, b, 'Ejemplos de anáfora, sinonimia contextual y catáfora en un texto')
    con = [('Adición', 'además, asimismo, incluso', C6), ('Oposición', 'sin embargo, no obstante, en cambio', C4), ('Causa', 'porque, ya que, puesto que', C3), ('Consecuencia', 'por tanto, por ello, así pues', AC), ('Orden', 'en primer lugar, por último', C5), ('Ejemplificación', 'por ejemplo, así', C2), ('Reformulación', 'es decir, o sea, en otras palabras', MU), ('Conclusión', 'en definitiva, en suma', C4)]
    b = ''
    for k, (n, e, c) in enumerate(con):
        y = 8 + k * 27
        b += f'<rect x="8" y="{y}" width="404" height="23" rx="5" fill="{c}" opacity=".1"/>' + txt(16, y + 16, n, c, 12.5, 'start', True) + txt(140, y + 16, e, FG, 12, 'start')
    f2 = svg(420, 225, b, 'Clasificación de los conectores textuales con ejemplos')
    return [('Referencia', f1, 'La anáfora remite a algo ya dicho; la catáfora, a algo que viene después. La sustitución por sinónimos o hiperónimos evita repeticiones.'),
            ('Conectores', f2, 'Los conectores muestran la relación lógica entre ideas. Usarlos variados es uno de los criterios de corrección.')]


T = dict(
    n=4, id='cohesion', titulo='Coherencia y cohesión: mecanismos del texto', bloque='Comunicación', saberes=['B3', 'D3'],
    objetivo='Reconocer y explicar los mecanismos de cohesión de un texto (referencia, recurrencias, sustituciones léxicas, campos semánticos y conectores) y usarlos en tus propios escritos.',
    flash=[
        'Coherencia: el texto tiene sentido global (un tema, ideas relacionadas). Cohesión: los recursos lingüísticos que lo enlazan.',
        'Referencia: anáfora (atrás), catáfora (adelante), deixis (al contexto: aquí, ahora, yo).',
        'Recurrencia: repetición de palabras, de estructuras (paralelismo) o de ideas.',
        'Sustitución léxica: sinónimos, hiperónimos/hipónimos, proformas («cosa», «hacerlo»), campos semánticos.',
        'Elipsis: omitir lo que se sobreentiende. Marcadores: adición, oposición, causa, consecuencia…',
    ],
    cero=[
        'Un texto no es un montón de frases: las frases se agarran unas a otras con hilos. Un pronombre que recuerda a un nombre, un sinónimo, un «sin embargo»…',
        'Esos hilos son la cohesión. En la PAU te pedirán que los encuentres en el texto y expliques para qué sirven.',
        'No basta con hacer una lista: hay que poner el ejemplo del texto y decir qué efecto produce (evitar repeticiones, insistir, contrastar).',
    ],
    fondo=[
        ('Mecanismos de referencia', r'''<p><b>Anáfora</b>: «los vecinos… <u>Ellos</u>». <b>Catáfora</b>: «Lo que ocurre es <u>esto</u>: la laguna se ahoga». <b>Deixis</b>: personal (yo, nosotros), espacial (aquí, este), temporal (hoy, ahora). La primera persona del plural inclusiva («nuestros hijos») implica al lector.</p>'''),
        ('Mecanismos léxico-semánticos', r'''<ul><li><b>Sinonimia</b> (también contextual: «la laguna» por «el Mar Menor»).</li><li><b>Hiperonimia/hiponimia</b>: «peces» → «animales».</li><li><b>Antonimia</b>: contraste de ideas.</li><li><b>Campo semántico</b>: palabras del mismo ámbito (agua, nitratos, vertidos, humedales).</li><li><b>Campo asociativo</b>: palabras que el texto relaciona (verano, postal, nadar).</li></ul>'''),
        ('Conectores', r'''<p>Clasifícalos por su valor y explica la relación que establecen. Un «sin embargo» al principio de párrafo suele marcar el giro argumentativo.</p>
<div class="box trap"><b>Cuidado</b> «Pero», «porque», «aunque» unen oraciones dentro del mismo enunciado: también son marcadores de cohesión, aunque gramaticalmente sean conjunciones.</div>'''),
    ],
    reel='l-t4-cohesion', sim=('cohesion', 'Sigue los hilos del texto', 'Pulsa una palabra marcada del texto: el simulador señala su referente o el mecanismo al que pertenece y lo explica.'),
    ejemplos=[
        dict(t='Campo semántico', enun=r'Señala un campo semántico en el texto del Mar Menor (tema 2) y explica su función.',
             sol=r'''<p>Campo del medio ambiente y la contaminación: «nitratos», «aguas residuales», «vertidos», «humedales», «filtro», «calidad del agua», «oxigenan».</p><p class="sol-ok">Mantiene la continuidad temática y da precisión técnica al texto.</p>'''),
        dict(t='Referencia', enun=r'Explica a qué remiten «esa imagen» (párrafo 1) y «nuestros hijos» (párrafo 3).',
             sol=r'''<p>«Esa imagen»: anáfora que recoge «la postal perfecta del verano murciano». «Nuestros»: deixis personal de primera persona del plural inclusiva, que incluye al lector en la responsabilidad.</p>'''),
        dict(t='Conectores', enun=r'Clasifica «sin embargo» y «sino» en el párrafo 2 del texto.',
             sol=r'''<p>«Sin embargo»: conector de oposición; introduce la refutación de la idea anterior. «No…, sino…»: conjunción adversativa de corrección: sustituye una causa (falta de conocimiento) por otra (falta de voluntad).</p>'''),
    ],
    test=[
        dict(q='En «Lo dijo claro: no volvería», «lo» es…', o=[
            ('Catáfora', True, 'Anticipa lo que se dice después.'),
            ('Anáfora', False, 'Remitiría a algo anterior.'),
            ('Deixis', False, 'No remite a la situación.'),
            ('Elipsis', False, 'No omite nada.')]),
        dict(q='«Perro» respecto de «animal» es…', o=[
            ('Hipónimo', True, 'Es un tipo de animal.'),
            ('Hiperónimo', False, 'Al revés.'),
            ('Sinónimo', False, 'No significan lo mismo.'),
            ('Antónimo', False, 'No es lo contrario.')]),
        dict(q='«Por consiguiente» es un conector de…', o=[
            ('Consecuencia', True, 'Introduce el efecto.'),
            ('Causa', False, 'Eso es «porque».'),
            ('Oposición', False, 'Eso es «sin embargo».'),
            ('Adición', False, 'Eso es «además».')]),
        dict(q='«Aquí» y «hoy» son ejemplos de…', o=[
            ('Deixis', True, 'Remiten al lugar y momento del emisor.'),
            ('Anáfora', False, 'No remiten al texto.'),
            ('Sinonimia', False, 'No.'),
            ('Conectores', False, 'No unen ideas.')]),
    ],
    trucos=['Para cada mecanismo: nombre + ejemplo del texto (con línea) + función.', 'Busca los sinónimos del tema principal: suelen formar una cadena.', 'Agrupa los conectores por valor y comenta el más importante.'],
    errores=['Hacer solo una lista sin explicar la función.', 'Confundir anáfora retórica (repetición) con anáfora gramatical.', 'Ver conectores donde hay preposiciones.'],
    videos=[('OCNVQt4W1i4', 'Mecanismos de cohesión textual', 'LenGuay'),
            ('UkeA2LBNUJg', 'Coherencia textual: deixis, anáfora y catáfora', 'Clases de Lengua castellana y Literatura')],
    mas=r'''<p>La <a href="https://www.rae.es/gtg/" rel="noopener" target="_blank">Glosario de términos gramaticales</a> de la RAE y el <a href="https://www.rae.es/dpd/" rel="noopener" target="_blank">Diccionario panhispánico de dudas</a> explican el uso de los marcadores del discurso.</p>''',
)
