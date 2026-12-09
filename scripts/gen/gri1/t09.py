from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('εἰς + Ac', 'hacia, a (dirección)', AC), ('ἐκ / ἐξ + G', 'desde dentro, de (origen)', C2), ('ἐν + D', 'en (lugar donde)', C3),
            ('ἀπό + G', 'desde, de (alejamiento)', C4), ('πρός + Ac', 'hacia, contra', C5), ('διά + G / Ac', 'a través de / a causa de', C6),
            ('μετά + G / Ac', 'con / después de', AC), ('ὑπό + G', 'por (agente de la pasiva)', C2), ('περί + G', 'acerca de', C3)]
    f1 = tabla(rows, x2=130, size=12, label='Preposiciones frecuentes')
    f2 = flujo([('1. Lee', ['todo y las notas'], AC), ('2. Verbos', ['persona, tiempo'], C2), ('3. Separa', ['nexos: καί, δέ,', 'ἀλλά, γάρ'], C3),
                ('4. Sujeto', ['nominativo', 'concordado'], C4), ('5. Resto', ['casos, preposiciones', 'artículos'], C5), ('6. Revisa', ['castellano natural'], C6)],
               label='Método de traducción', bw=104, gap=22, h=66, size=11, filas=2)
    return [('Preposiciones', f1, 'Muchas preposiciones griegas siguen vivas como prefijos: ἐκ- (eclipse), ἀπό- (apogeo), περί- (perímetro), μετά- (metamorfosis).'),
            ('Método de traducción', f2, 'Traduce de lo grande a lo pequeño: primero la estructura (verbos y nexos), luego los detalles.')]


T = dict(
    n=9, id='sintaxis', titulo='Sintaxis de los casos, preposiciones y traducción', bloque='Sintaxis', saberes=['A5'],
    objetivo='Identificar las funciones de los casos con y sin preposición, reconocer la oración simple y la coordinada con sus conjunciones más frecuentes y aplicar un método ordenado para traducir textos griegos sencillos.',
    flash=[
        'Acusativo: CD, dirección (εἰς), extensión en el tiempo.',
        'Genitivo: CN, origen (ἐκ, ἀπό), agente (ὑπό), partitivo.',
        'Dativo: CI, instrumento, lugar (ἐν), posesión con εἰμί.',
        'Coordinación: καί «y», τε… καί «tanto… como», ἀλλά «pero», δέ «y, pero», γάρ «pues».',
        'μέν… δέ: «por un lado… por otro», o simplemente contraste.',
    ],
    cero=[
        'Cada caso tiene funciones típicas; las preposiciones las precisan.',
        'Los textos griegos están llenos de partículas pequeñas que unen frases.',
        'Con un método, cualquier frase se puede desmontar.',
    ],
    fondo=[
        ('Funciones de los casos', r'''<p>El <b>acusativo</b> es el caso del complemento directo (<i>τὴν πόλιν φυλάττουσιν</i>), de la dirección con preposición (<i>εἰς τὴν ἀγοράν</i>) y de la extensión en el tiempo (<i>τρεῖς ἡμέρας</i> «durante tres días»). El <b>genitivo</b> expresa el complemento del nombre (<i>ὁ τοῦ Σωκράτους υἱός</i>), la procedencia (<i>ἐκ τῆς πόλεως</i>), el agente de la pasiva (<i>ὑπὸ τῶν πολεμίων</i>) y el partitivo. El <b>dativo</b>, el complemento indirecto (<i>τῷ παιδί</i>), el instrumento (<i>λίθοις βάλλουσι</i> «tiran con piedras»), el lugar con ἐν, el tiempo puntual (<i>τῇ ὑστεραίᾳ</i> «al día siguiente») y el poseedor con εἰμί.</p>'''),
        ('Preposiciones', r'''<p>Algunas preposiciones rigen un solo caso: <b>εἰς</b> + Ac (a, hacia), <b>ἐν</b> + D (en), <b>ἐκ/ἐξ</b> + G (desde dentro), <b>ἀπό</b> + G (desde), <b>σύν</b> + D (con), <b>πρό</b> + G (delante, antes). Otras cambian de sentido según el caso: <b>διά</b> + G «a través de», + Ac «a causa de»; <b>μετά</b> + G «con», + Ac «después de»; <b>ὑπό</b> + G «por» (agente) o «bajo», + Ac «bajo» (con movimiento); <b>περί</b> + G «acerca de», + Ac «alrededor de». Aprende el esquema básico: el <b>acusativo</b> indica movimiento hacia, el <b>genitivo</b> procedencia y el <b>dativo</b> situación.</p>
<div class="box trap"><b>Cuidado</b> ἐκ se convierte en ἐξ ante vocal (ἐξ Ἀθηνῶν), y muchas preposiciones pierden la vocal final ante otra vocal: ἀπ᾿ αὐτοῦ, δι᾿ ὑμῶν.</div>'''),
        ('Oración simple y coordinada', r'''<p>La oración simple tiene un verbo personal. Las <b>coordinadas</b> se unen con <b>καί</b> «y» (también «incluso, también»), <b>τε… καί</b> «tanto… como», <b>οὔτε… οὔτε</b> «ni… ni», <b>ἀλλά</b> «pero, sino», <b>ἤ</b> «o», <b>δέ</b> «y, pero» y <b>γάρ</b> «pues» (explicativa). δέ y γάρ son <b>pospositivas</b>: nunca van en primer lugar, sino detrás de la primera palabra de su oración. La pareja <b>μέν… δέ</b> opone dos miembros: <i>οἱ μὲν ἔφυγον, οἱ δὲ ἔμειναν</i> «unos huyeron, otros se quedaron».</p>'''),
        ('Método de traducción', r'''<p>1) Lee todo el texto, el título y las notas. 2) Marca los <b>verbos personales</b> y los infinitivos. 3) Separa las oraciones por los <b>nexos</b> y la puntuación. 4) Busca el <b>sujeto</b> en nominativo que concuerda con cada verbo (o deduce el sujeto omitido). 5) Agrupa cada <b>artículo</b> con su nombre y sus complementos, y analiza los casos. 6) Usa el diccionario: busca el nominativo de los nombres y la 1.ª sg del presente de los verbos. 7) Redacta en castellano natural y relee.</p>'''),
    ],
    reel='gri1-t9-sintaxis', sim=('casos', '¿Qué función tiene?', 'Lee la frase y elige la función del grupo marcado: CD, CN, CI, instrumento, tiempo, agente o dirección.'),
    ejemplos=[
        dict(t='Preposiciones', enun=r'''<p>Traduce: <i>ἐκ τῆς οἰκίας εἰς τὴν ἀγορὰν ἔρχεται μετὰ τῶν φίλων.</i> (ἔρχεται «va»)</p>''',
             sol=r'''<p>ἐκ + G: origen; εἰς + Ac: dirección; μετά + G: compañía. → «<b>Va de casa al ágora con sus amigos</b>». El artículo τῶν puede traducirse como posesivo cuando es obvio.</p>'''),
        dict(t='μέν… δέ', enun=r'''<p>Traduce: <i>οἱ μὲν Ἀθηναῖοι ναυμαχοῦσιν, οἱ δὲ Λακεδαιμόνιοι πεζῇ μάχονται.</i> (ναυμαχέω «luchar en el mar»; πεζῇ «a pie»; μάχονται «luchan»)</p>''',
             sol=r'''<p>Contraste con μέν… δέ: «<b>Los atenienses luchan en el mar; los lacedemonios, en cambio, luchan a pie</b>».</p>'''),
        dict(t='Texto completo', enun=r'''<p>Traduce: <i>ὁ γεωργὸς τοῖς παισὶ λέγει· «ἐν τῷ ἀγρῷ θησαυρός ἐστιν». οἱ δὲ τὸν ἀγρὸν σκάπτουσιν.</i> (σκάπτω «cavar»; θησαυρός «tesoro»)</p>''',
             sol=r'''<p>«<b>El campesino dice a sus hijos: “En el campo hay un tesoro”. Y ellos cavan el campo.</b>» οἱ δέ, al principio de frase, indica cambio de sujeto: «y ellos». Es el comienzo de una fábula de Esopo, contada con palabras sencillas.</p>'''),
    ],
    test=[
        dict(q='εἰς τὴν πόλιν expresa…', o=[
            ('Dirección: «a la ciudad»', True, 'εἰς + Ac.'),
            ('Lugar donde', False, 'Sería ἐν + D.'),
            ('Origen', False, 'Sería ἐκ + G.'),
            ('Agente', False, 'No.')]),
        dict(q='ὑπό + genitivo con un verbo pasivo indica…', o=[
            ('El agente', True, '«por».'),
            ('El lugar', False, 'No.'),
            ('La finalidad', False, 'No.'),
            ('La compañía', False, 'Eso es μετά + G.')]),
        dict(q='γάρ es una conjunción…', o=[
            ('Explicativa y pospositiva: «pues»', True, 'Va en segundo lugar.'),
            ('Copulativa', False, 'Esa es καί.'),
            ('Adversativa', False, 'Esa es ἀλλά.'),
            ('Final', False, 'No.')]),
        dict(q='λίθοις βάλλουσι: el dativo indica…', o=[
            ('Instrumento: «con piedras»', True, 'Dativo instrumental.'),
            ('CI', False, 'No.'),
            ('Lugar', False, 'No.'),
            ('Posesión', False, 'No.')]),
    ],
    trucos=['δέ al principio de una frase nueva con artículo (ὁ δέ) = «y él».', 'Las preposiciones dicen qué caso viene detrás: lee la preposición y busca su palabra.', 'Antes de usar el diccionario, analiza: así sabrás qué buscar.'],
    errores=['Traducir palabra por palabra sin buscar el verbo.', 'Olvidar que δέ y γάρ no van en primer lugar.', 'Confundir ἐν (en) con εἰς (hacia).'],
    videos=[],
    mas=r'''<p>Lee en edición bilingüe alguna fábula breve de Esopo (por ejemplo, la del campesino y sus hijos) e intenta reconocer en el texto griego las palabras que ya sabes.</p>''',
)
