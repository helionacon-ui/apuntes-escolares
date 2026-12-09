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
    n=9, id='evolucion', titulo='Del latín al castellano: evolución y léxico', bloque='Plurilingüismo', saberes=['B1'],
    objetivo='Explicar cómo evolucionó el latín hasta el castellano, aplicar las principales reglas de evolución fonética, distinguir palabras patrimoniales, cultismos y semicultismos, reconocer dobletes y usar correctamente latinismos y locuciones latinas.',
    flash=[
        'Palabras patrimoniales: llegaron por vía oral y evolucionaron (oculum > ojo).',
        'Cultismos: tomados de los libros, con pocos cambios (ocular). Semicultismos: a medio camino.',
        'Doblete: patrimonial + cultismo del mismo étimo (llave / clave).',
        'El castellano parte casi siempre del acusativo: regem > rey.',
        'Latinismos: palabras o expresiones latinas usadas tal cual (déficit, in situ, a priori).',
    ],
    cero=[
        'El castellano es el latín que se habló en el centro de la península durante siglos, cambiado poco a poco.',
        'Esos cambios siguen reglas: conocerlas permite adivinar el origen de muchas palabras.',
        'Además, el castellano tomó prestadas palabras del latín escrito en todas las épocas.',
    ],
    fondo=[
        ('Del latín vulgar al castellano', r'''<p>El latín que llegó a Hispania con soldados, comerciantes y colonos era el <b>latín vulgar</b>, la lengua hablada. Tras la caída del Imperio, sin una autoridad que la unificara, evolucionó en cada territorio. En el norte peninsular surgió el <b>castellano</b>, que se extendió hacia el sur con la Reconquista. Influyeron también el sustrato prerromano (palabras como izquierda o pizarra), el germánico (guerra, guardia) y, sobre todo, el <b>árabe</b> (aceite, almohada, acequia, muy presente en la huerta de Murcia). Los primeros textos con rasgos romances son de los siglos X y XI.</p>'''),
        ('Reglas principales', r'''<p>Algunas reglas de evolución: se pierde la <b>-m final</b> (y por eso el castellano parte del acusativo: rosam > rosa); la <b>-u final</b> pasa a -o (lupum > lobo); <b>ĕ</b> y <b>ŏ</b> tónicas diptongan en ie, ue (pĕtram > piedra; pŏrtam > puerta); las consonantes sordas entre vocales <b>sonorizan</b> (p > b, t > d, c > g: lupum > lobo, vitam > vida, lacum > lago); la <b>f- inicial</b> pasa a h- (farinam > harina); <b>cl-, pl-, fl-</b> iniciales dan ll- (clavem > llave); <b>-ct-</b> da ch (noctem > noche); <b>-li-</b> y -c'l- dan j (filium > hijo; oculum > ojo); <b>-nn-</b> da ñ (annum > año); las vocales átonas interiores tienden a perderse (síncopa: oculum > oclo).</p>
<div class="box trap"><b>Cuidado</b> Las reglas no se aplican a los cultismos: «fábula» no pasó a «habla» porque se tomó de los libros siglos después.</div>'''),
        ('Patrimoniales, cultismos y dobletes', r'''<p>Las palabras <b>patrimoniales</b> han estado siempre en la lengua hablada y muestran todos los cambios. Los <b>cultismos</b> se introdujeron más tarde desde el latín escrito (en la Edad Media, el Renacimiento o la ciencia moderna) y apenas cambiaron: solo se adaptó la terminación. Los <b>semicultismos</b> sufrieron solo algunos cambios (siglo < saeculum). Cuando de un mismo étimo existen una palabra patrimonial y un cultismo, hablamos de <b>dobletes</b>: llave/clave, hecho/facto, delgado/delicado, colgar/colocar, entero/íntegro.</p>'''),
        ('Latinismos y léxico culto', r'''<p>Los <b>latinismos</b> son palabras o expresiones latinas que usamos sin cambios: <i>déficit, superávit, currículum, ítem, accésit, ultimátum</i>, y locuciones como <i>a priori, a posteriori, grosso modo</i> (no «a grosso modo»), <i>in situ, per cápita, motu proprio</i> (no «de motu propio»), <i>sine die, statu quo</i>. La RAE recomienda escribirlas en cursiva y sin preposiciones añadidas. Además, los <b>prefijos</b> y <b>sufijos</b> latinos (sub-, trans-, inter-, -cida, -voro, -fero) forman a diario palabras nuevas, sobre todo en la ciencia.</p>'''),
    ],
    reel='lat1-t9-evolucion', sim=('evolucion', 'Laboratorio de evolución', 'Elige una palabra latina y avanza paso a paso hasta su forma castellana viendo qué regla actúa en cada cambio.'),
    ejemplos=[
        dict(t='Explicar la evolución', enun=r'''<p>Explica la evolución de <i>lupum > lobo</i> y <i>noctem > noche</i>.</p>''',
             sol=r'''<p><b>lupum</b>: pérdida de -m (lupu) → -u > -o (lupo) → ŭ tónica > o y sonorización p > b → <b>lobo</b>. <b>noctem</b>: pérdida de -m (nocte) → -ct- > -ch- → <b>noche</b> (la ŏ no diptonga por la consonante palatal).</p>'''),
        dict(t='Dobletes', enun=r'''<p>Busca el cultismo que forma doblete con: <i>llamar, hecho, hembra, colmo</i>.</p>''',
             sol=r'''<p>llamar / <b>clamar</b> (clamare); hecho / <b>facto</b> (factum); hembra / <b>fémina</b> (feminam); colmo / <b>cúmulo</b> (cumulum).</p>'''),
        dict(t='Latinismos', enun=r'''<p>Corrige si hace falta: «a grosso modo», «de motu propio», «el currículum de los alumnos», «estatus quo».</p>''',
             sol=r'''<p><b>grosso modo</b> (sin «a»); <b>motu proprio</b> (sin «de» y con -pr-); «currículum» es correcto (plural: los currículums; también currículo); <b>statu quo</b>.</p>'''),
    ],
    test=[
        dict(q='¿Qué palabra es un cultismo?', o=[
            ('ocular', True, 'Casi igual que oculare.'),
            ('ojo', False, 'Patrimonial.'),
            ('hijo', False, 'Patrimonial.'),
            ('llave', False, 'Patrimonial.')]),
        dict(q='La f- inicial latina pasó en castellano a…', o=[
            ('h- (que hoy no suena)', True, 'facere > hacer.'),
            ('v-', False, 'No.'),
            ('ll-', False, 'Eso es cl-, pl-, fl-.'),
            ('ch-', False, 'No.')]),
        dict(q='El castellano parte casi siempre del caso…', o=[
            ('Acusativo', True, 'Con pérdida de -m.'),
            ('Nominativo', False, 'Solo en algunos casos.'),
            ('Genitivo', False, 'No.'),
            ('Ablativo', False, 'No.')]),
        dict(q='«Llave» y «clave» son…', o=[
            ('Un doblete', True, 'Mismo étimo, clavem.'),
            ('Sinónimos sin relación', False, 'Tienen el mismo origen.'),
            ('Dos cultismos', False, 'Llave es patrimonial.'),
            ('Latinismos', False, 'No.')]),
    ],
    trucos=['Para buscar el étimo, piensa en el acusativo latino.', 'Si una palabra se parece mucho al latín, probablemente es un cultismo.', 'Pregúntate qué regla explica cada letra diferente.'],
    errores=['Decir «a grosso modo» o «de motu propio».', 'Aplicar las reglas de evolución a los cultismos.', 'Partir del nominativo de la tercera (rex) en lugar del acusativo (regem).'],
    videos=[('SnmAVd6dhrY', 'Del latín al español: evolución fonética', 'Paco Álvarez philologus'), ('vwQ01M3J-14', '¿Qué son los latinismos?', 'Bluecinante')],
    mas=r'''<p>Muchas palabras de la huerta murciana vienen del árabe (acequia, noria, aljibe) y otras del latín (huerto &lt; hortum, regar &lt; rigare). Haz dos columnas con palabras de tu entorno según su origen.</p>''',
)
