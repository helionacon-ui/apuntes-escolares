from svgs import *
from ._fig import tabla


def figs():
    rows = [('ad + Ac', 'a, hacia; para (fin)', AC), ('in + Ac / Ab', 'a, hacia, contra / en', C2), ('per + Ac', 'a través de, por, durante', C3),
            ('post, ante + Ac', 'después de, delante de', C4), ('a/ab + Ab', 'desde, de; por (agente)', C5), ('e/ex + Ab', 'de, desde dentro', C6),
            ('cum + Ab', 'con (compañía)', AC), ('de + Ab', 'de, acerca de', C2), ('sine, pro + Ab', 'sin; delante de, en favor de', C3)]
    f1 = tabla(rows, x2=130, size=12, label='Preposiciones más frecuentes')
    b = ''
    filas = [('¿Adónde?', 'ad / in + Ac', 'Romam (ciudad, sin prep.)', AC), ('¿Dónde?', 'in + Ab', 'Romae (locativo)', C2), ('¿De dónde?', 'a/ab, e/ex, de + Ab', 'Roma (ciudad, sin prep.)', C4), ('¿Por dónde?', 'per + Ac', 'via Appia (Ab)', C6)]
    for k, (q, p, e, c) in enumerate(filas):
        y = 14 + k * 40
        b += f'<rect x="8" y="{y}" width="464" height="32" rx="6" fill="{c}" opacity=".1"/>' + txt(18, y + 21, q, c, 13, 'start', True) + txt(130, y + 21, p, FG, 12, 'start') + txt(300, y + 21, e, MU, 12, 'start')
    f2 = svg(480, 180, b, 'Complementos de lugar')
    return [('Preposiciones', f1, 'Unas rigen acusativo y otras ablativo; in y sub rigen ambos con distinto significado.'),
            ('Los complementos de lugar', f2, 'Con nombres de ciudades y pequeñas islas, y con domus y rus, no se usa preposición.')]


T = dict(
    n=6, id='casos', titulo='Sintaxis de los casos y de la oración simple', bloque='Sintaxis', saberes=['A3'],
    objetivo='Identificar los valores de cada caso latino con y sin preposición, los complementos de lugar y tiempo, el complemento agente, y analizar la estructura de la oración simple: copulativa, transitiva, intransitiva y pasiva.',
    flash=[
        'Nominativo: sujeto y atributo. Acusativo: CD, dirección, extensión de tiempo, sujeto de infinitivo, doble acusativo.',
        'Genitivo: CN, partitivo (pars militum), posesivo; dativo: CI, posesivo (mihi est liber «tengo un libro»), agente de perifrástica.',
        'Ablativo: instrumento, modo, causa, tiempo «cuándo» (prima luce), lugar «dónde», agente con a/ab, comparación, separación.',
        'Lugar: adónde (ad/in + Ac), dónde (in + Ab), de dónde (a/ab/ex + Ab), por dónde (per + Ac); ciudades sin preposición.',
        'Oración copulativa (sum + atributo en nominativo), transitiva (CD), pasiva (sujeto paciente + agente a/ab + Ab).',
    ],
    cero=[
        'Cada caso responde a una pregunta: ¿quién? (N), ¿qué? (Ac), ¿de quién? (G), ¿a quién? (D), ¿cómo, dónde, cuándo, con qué? (Ab).',
        'El ablativo es el caso más versátil: traduce casi todos los complementos circunstanciales.',
        'Los nombres de ciudades no llevan preposición: Romam ire, «ir a Roma».',
    ],
    fondo=[
        ('Nominativo, acusativo y genitivo', r'''<p>El <b>nominativo</b> es sujeto y atributo (<i>Cicero consul erat</i>). El <b>acusativo</b> es el CD; con verbos de movimiento y preposición indica la dirección (<i>ad castra</i>); sin preposición, la <b>extensión</b> en el tiempo o el espacio (<i>multos annos</i>, «durante muchos años»; <i>tria milia passuum</i>, «tres millas»); es el sujeto del infinitivo; y hay verbos con <b>doble acusativo</b> (<i>doceo pueros grammaticam</i>; <i>Ciceronem consulem creaverunt</i>, «nombraron cónsul a Cicerón»). El <b>genitivo</b> es CN (<i>amor patriae</i>), partitivo (<i>multi militum</i>), de cualidad (<i>vir magni ingenii</i>) y complemento de adjetivos (<i>cupidus gloriae</i>).</p>'''),
        ('Dativo y ablativo', r'''<p>El <b>dativo</b> es CI (<i>librum amico do</i>); dativo <b>posesivo</b> con <i>sum</i> (<i>Marco est equus</i>, «Marco tiene un caballo»); de interés («para»); de finalidad (<i>auxilio venire</i>, «venir en ayuda»); agente de la perifrástica pasiva. El <b>ablativo</b> reúne tres casos antiguos: separación-origen (<i>Roma discedere</i>), instrumento-compañía (<i>gladio</i>, «con la espada»; <i>cum amicis</i>) y lugar-tiempo (<i>in urbe</i>; <i>eo anno</i>, «en ese año»; <i>prima luce</i>, «al amanecer»). Además: <b>modo</b> (<i>magna cura</i>), <b>causa</b> (<i>timore</i>), <b>agente</b> de la pasiva con <i>a/ab</i> si es persona (<i>a Caesare</i>), sin preposición si es cosa (instrumento: <i>sagitta vulneratus</i>), <b>comparación</b>, precio, y el ablativo absoluto.</p>'''),
        ('Lugar y tiempo', r'''<p><b>Lugar</b>: «adónde» con <i>ad / in</i> + acusativo; «dónde» con <i>in</i> + ablativo; «de dónde» con <i>a/ab, e/ex, de</i> + ablativo; «por dónde» con <i>per</i> + acusativo o ablativo sin preposición (<i>via Appia</i>). Con nombres de <b>ciudades</b> y pequeñas islas, y con <i>domus</i> y <i>rus</i>, no hay preposición: <i>Romam</i> (adónde), <i>Roma</i> (de dónde) y el <b>locativo</b> para «dónde»: <i>Romae</i>, <i>Carthagine</i>, <i>domi</i> («en casa»), <i>ruri</i>. <b>Tiempo</b>: «cuándo» en ablativo (<i>hieme</i>, «en invierno»); «durante cuánto» en acusativo (<i>decem annos</i>); «hace/antes/después» con <i>ante, post</i> + acusativo (<i>post bellum</i>).</p>'''),
        ('La oración simple', r'''<p>La <b>copulativa</b> lleva <i>sum</i> y un atributo que concuerda con el sujeto: <i>Roma magna est</i>. La <b>predicativa</b> puede ser transitiva (con CD) o intransitiva. En la <b>pasiva</b>, el sujeto es paciente y el agente va en ablativo con <i>a/ab</i>: <i>Gallia a Caesare victa est</i>, «la Galia fue vencida por César». Algunos verbos rigen casos distintos del acusativo: <i>pareo, credo, noceo, persuadeo</i> + dativo («obedecer a»); <i>utor, fruor, fungor, potior, vescor</i> + ablativo (<i>utor gladio</i>, «uso la espada»); <i>memini, obliviscor</i> + genitivo. El <b>complemento predicativo</b> concuerda con el sujeto o el CD: <i>Romani Ciceronem consulem creaverunt</i>.</p>
<div class="box trap"><b>Cuidado</b> <i>in</i> + acusativo es «a, hacia, contra» (movimiento); <i>in</i> + ablativo es «en» (situación).</div>'''),
    ],
    reel='l-t6-casos', sim=('casos', '¿Qué valor tiene el caso?', 'Lee la frase y decide la función de la palabra destacada: CD, CN, CI, dativo posesivo, ablativo de instrumento, de tiempo, agente…'),
    ejemplos=[
        dict(t='Lugar', enun=r'''<p>Traduce: <i>Scipio ex Hispania Romam rediit et Romae consul factus est.</i></p>''',
             sol=r'''<p>«Escipión volvió de Hispania a Roma y en Roma fue nombrado cónsul». <i>ex Hispania</i>: «de dónde» con preposición, porque es un país; <i>Romam</i>: «adónde», ciudad sin preposición; <i>Romae</i>: locativo, «dónde». <i>consul</i> es predicativo del sujeto con <i>factus est</i> (pasiva de <i>facio</i>: «fue hecho, fue nombrado»).</p>'''),
        dict(t='Dativo posesivo', enun=r'''<p>Traduce: <i>Caesari erant decem legiones.</i></p>''',
             sol=r'''<p>Dativo posesivo con <i>sum</i>: el poseedor va en dativo (<i>Caesari</i>) y lo poseído es el sujeto (<i>decem legiones</i>). «César tenía diez legiones». Traducción literal: «para César había diez legiones».</p>'''),
        dict(t='Ablativos', enun=r'''<p>Identifica los ablativos: <i>Eo tempore Galli magno impetu castra Romanorum oppugnaverunt.</i></p>''',
             sol=r'''<p><i>Eo tempore</i>: ablativo de tiempo «cuándo», «en aquel momento». <i>magno impetu</i>: ablativo de modo, «con gran ímpetu». Traducción: «En aquel momento los galos atacaron con gran ímpetu el campamento de los romanos» (<i>castra</i>, CD; <i>Romanorum</i>, CN en genitivo).</p>'''),
    ],
    test=[
        dict(q='Romae significa…', o=[
            ('En Roma (locativo)', True, 'Lugar «dónde» de una ciudad.'),
            ('A Roma', False, 'Romam.'),
            ('Desde Roma', False, 'Roma.'),
            ('Por Roma', False, 'No.')]),
        dict(q='En «a Caesare victi sunt», a Caesare es…', o=[
            ('Complemento agente', True, 'a/ab + Ab de persona.'),
            ('Complemento de lugar', False, 'No.'),
            ('Complemento de tiempo', False, 'No.'),
            ('CD', False, 'No.')]),
        dict(q='multos annos (sin preposición) indica…', o=[
            ('Duración: «durante muchos años»', True, 'Acusativo de extensión.'),
            ('Momento: «en muchos años»', False, 'Sería ablativo.'),
            ('CD', False, 'No hay verbo transitivo.'),
            ('Lugar', False, 'No.')]),
        dict(q='utor rige…', o=[
            ('Ablativo', True, 'utor gladio.'),
            ('Acusativo', False, 'No.'),
            ('Genitivo', False, 'No.'),
            ('Dativo', False, 'No.')]),
    ],
    trucos=['Pregunta al caso: ¿quién?, ¿qué?, ¿de quién?, ¿a quién?, ¿cómo/dónde/cuándo?', 'Ciudad sin preposición: -am adónde, -ae/-i dónde, -a/-e de dónde.', 'Agente de persona con a/ab; de cosa, ablativo solo (instrumento).'],
    errores=['Traducir in + Ac como «en».', 'Confundir el dativo posesivo con el CI.', 'Olvidar el locativo en ciudades.'],
    videos=[('9j6gS8vy3DQ', 'Casos del latín: sintaxis fundamental', 'Paco Álvarez philologus')],
    mas=r'''<p>Abre un mapa de las calzadas romanas de Hispania y escribe en latín, con el caso correcto, tres viajes: de Carthago Nova a Roma, de Tarraco a Emerita y la estancia en Gades.</p>''',
)
