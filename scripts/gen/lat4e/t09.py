from svgs import *
from ._fig import tabla


def figs():
    rows = [('-m final', 'se pierde: rosam > rosa', AC), ('ĕ, ŏ tónicas', 'diptongan: pĕtra > piedra, pŏrta > puerta', C4), ('Sordas intervocálicas', 'sonorizan: lupum > lobo, vita > vida', C2),
            ('f- inicial', 'pasa a h- y se pierde: facere > hacer', C3), ('cl-, pl-, fl-', 'dan ll-: clavem > llave, plenum > lleno', C5), ('-ct-, -li-', 'dan ch y j: noctem > noche, filium > hijo', C6)]
    f1 = tabla(rows, x2=150, size=12, label='Reglas de evolución fonética')
    rows2 = [('fabulam', 'habla (patrimonial) · fábula (cultismo)', AC), ('delicatum', 'delgado · delicado', C2), ('auscultare', 'escuchar · auscultar', C3),
             ('directum', 'derecho · directo', C4), ('Latinismo', 'palabra latina sin cambios: currículum, ultimátum, déficit', C5), ('Locución', 'expresión latina: grosso modo, in situ, per cápita', C6)]
    f2 = tabla(rows2, x2=110, size=12, label='Dobletes y latinismos')
    return [('Evolución fonética', f1, 'Las palabras patrimoniales llegaron al castellano por vía oral y sufrieron todos estos cambios.'),
            ('Patrimoniales, cultismos y latinismos', f2, 'Un doblete es una pareja de palabras con el mismo origen: la patrimonial evolucionó; el cultismo se tomó después de los libros, casi sin cambios.')]


T = dict(
    n=9, id='evolucion', titulo='Del latín al castellano: evolución y latinismos', bloque='Plurilingüismo', saberes=['B1'],
    objetivo='Aplicar las reglas básicas de evolución del latín al castellano, distinguir palabras patrimoniales y cultismos, y usar con corrección latinismos y locuciones latinas.',
    flash=[
        'Patrimoniales: llegaron por vía oral y cambiaron mucho (oculum > ojo).',
        'Cultismos: se tomaron de los libros, casi sin cambios (ocular).',
        'Doblete: patrimonial + cultismo del mismo origen (llave / clave).',
        'Reglas: -m final se pierde; ĕ, ŏ tónicas diptongan; f- > h-; sordas entre vocales sonorizan.',
        'Latinismos: currículum, déficit, in situ, grosso modo (sin «a»).',
    ],
    cero=[
        'El castellano es latín que ha ido cambiando durante siglos.',
        'Los cambios siguen reglas, como un código secreto.',
        'Además usamos palabras latinas tal cual: «ultimátum», «a priori».',
    ],
    fondo=[
        ('Cómo cambian las palabras', r'''<p>El latín hablado en Hispania fue cambiando poco a poco. Las palabras que pasaron de padres a hijos se llaman <b>patrimoniales</b>: <i>filium</i> > hijo, <i>noctem</i> > noche, <i>lupum</i> > lobo. Estos cambios siguen <b>reglas</b>: la -m final se pierde (<i>rosam</i> > rosa); la ĕ y la ŏ tónicas diptongan (<i>pĕtram</i> > piedra, <i>pŏrtam</i> > puerta); la f- inicial pasa a h- (<i>facere</i> > hacer); p, t, c entre vocales se hacen b, d, g (<i>vitam</i> > vida).</p>'''),
        ('Cultismos y dobletes', r'''<p>Más tarde, escritores y científicos tomaron palabras directamente de los textos latinos: son los <b>cultismos</b>. Cuando de una palabra latina salen dos castellanas, tenemos un <b>doblete</b>: <i>clavem</i> > llave (patrimonial) y clave (cultismo); <i>directum</i> > derecho y directo; <i>fabulam</i> > habla y fábula.</p>'''),
        ('Latinismos', r'''<p>Son palabras o expresiones latinas que usamos sin adaptar o casi: <i>currículum</i>, <i>déficit</i>, <i>accésit</i>, <i>ultimátum</i>, <i>in situ</i> (en el lugar), <i>grosso modo</i> (a grandes rasgos), <i>a priori</i>, <i>per cápita</i>, <i>motu proprio</i> (por propia iniciativa). Las locuciones latinas se escriben en cursiva y sin tilde según la RAE.</p>
<div class="box trap"><b>Cuidado</b> Se dice «grosso modo», no «a grosso modo»; y «motu proprio», no «de motu propio».</div>'''),
    ],
    reel='la4-t9-evolucion', sim=('evolucion', 'Laboratorio de evolución', 'Elige una palabra latina y avanza paso a paso hasta su forma castellana viendo qué regla actúa en cada cambio.'),
    ejemplos=[
        dict(t='Evolución', enun='Explica la evolución de pŏrtam > puerta.',
             sol='<p>Se pierde la -m final (porta) y la ŏ tónica diptonga en ue (puerta).</p><p class="sol-ok">Dos reglas.</p>'),
        dict(t='Doblete', enun='¿Qué palabras castellanas salen de clavem? ¿Cuál es patrimonial?',
             sol='<p>«Llave» (patrimonial: cl- > ll-) y «clave» (cultismo).</p><p class="sol-ok">Doblete.</p>'),
        dict(t='Latinismo', enun='Corrige: «Lo hizo de motu propio y a grosso modo».',
             sol='<p>«Lo hizo <i>motu proprio</i> y <i>grosso modo</i>».</p><p class="sol-ok">Sin preposiciones añadidas.</p>'),
    ],
    test=[
        dict(q='Una palabra patrimonial es la que…', o=[
            ('llegó por vía oral y evolucionó', True, 'Oculum > ojo.'),
            ('se tomó de un libro', False, 'Eso es un cultismo.'),
            ('viene del inglés', False, 'Préstamo.'),
            ('no ha cambiado nada', False, 'Eso es un latinismo.')]),
        dict(q='Facere > hacer muestra que…', o=[
            ('f- inicial pasa a h-', True, 'Y luego deja de pronunciarse.'),
            ('la -m final se pierde', False, 'No aparece aquí.'),
            ('ĕ diptonga', False, 'No.'),
            ('cl- da ll-', False, 'No.')]),
        dict(q='«Llave / clave» es un ejemplo de…', o=[
            ('doblete', True, 'Mismo étimo, dos palabras.'),
            ('latinismo', False, 'No.'),
            ('helenismo', False, 'No viene del griego.'),
            ('sinónimo', False, 'No significan igual.')]),
        dict(q='La forma correcta es…', o=[
            ('grosso modo', True, 'Sin «a».'),
            ('a grosso modo', False, 'Incorrecto.'),
            ('groso modo', False, 'Con doble s.'),
            ('de grosso modo', False, 'Incorrecto.')]),
    ],
    trucos=['Quita la -m y piensa en la palabra.', 'Patrimonial = cambiada; cultismo = casi igual.', 'Locuciones latinas sin preposición delante.'],
    errores=['Decir «a grosso modo».', 'Confundir cultismo y latinismo.', 'Pensar que el castellano viene del latín escrito clásico.'],
    videos=[('SnmAVd6dhrY', 'Del latín al español: evolución fonética', 'Paco Álvarez philologus'), ('vwQ01M3J-14', '¿Qué son los latinismos?', 'Bluecinante')],
    mas=r'''<p>Busca en un periódico cinco latinismos y explica su significado.</p>''',
)
