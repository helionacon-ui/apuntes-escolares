from svgs import *
from ._fig import tabla


def figs():
    rows = [('Verdad', 'propiedad de las proposiciones: corresponden con los hechos', AC), ('Validez', 'propiedad de los argumentos: la conclusión se sigue de las premisas', C2),
            ('Deducción', 'de lo general a lo particular; si es válida, conclusión segura', C3), ('Inducción', 'de casos a generalización; conclusión probable', C4), ('Abducción', 'la mejor explicación disponible', C6)]
    f1 = tabla(rows, x2=110, size=12.5, label='Conceptos básicos de lógica')
    rows = [('Ad hominem', 'atacar a la persona en vez del argumento', AC), ('Hombre de paja', 'deformar la tesis rival para rebatirla', C2), ('Falso dilema', 'solo dos opciones cuando hay más', C3),
            ('Generalización', 'concluir de pocos casos', C4), ('Ad populum', 'es verdad porque lo cree mucha gente', C5), ('Pendiente resbaladiza', 'una cosa llevará sin pruebas a la catástrofe', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='Falacias frecuentes')
    return [('Lógica', f1, 'Un argumento puede ser válido con premisas falsas: entonces no prueba nada.'),
            ('Falacias', f2, 'Parecen argumentos pero no justifican su conclusión.')]


T = dict(
    n=2, id='logica', titulo='Lógica y argumentación', bloque='Conocimiento y realidad', saberes=['B1'],
    objetivo='Distinguir verdad y validez, reconocer formas válidas e inválidas de argumento, usar tablas de verdad sencillas e identificar falacias en debates y medios.',
    flash=[
        'Argumento = premisas + conclusión.',
        'Válido: si las premisas son verdaderas, la conclusión no puede ser falsa.',
        'Modus ponens: p → q, p ⊢ q. Modus tollens: p → q, ¬q ⊢ ¬p.',
        'Falacia de afirmar el consecuente: p → q, q ⊢ p (inválido).',
        'Conectivas: ¬ (no), ∧ (y), ∨ (o), → (si… entonces).',
    ],
    cero=[
        'Argumentar es dar razones para apoyar una idea.',
        'Un buen argumento tiene premisas verdaderas y una conclusión que se sigue de ellas.',
        'Una falacia es un razonamiento tramposo.',
    ],
    fondo=[
        ('Verdad y validez', r'''<p>Las <b>proposiciones</b> son verdaderas o falsas; los <b>argumentos</b>, válidos o inválidos. «Todos los murcianos son pájaros; Ana es murciana; luego Ana es un pájaro» es <b>válido</b> (la forma es correcta) pero no <b>sólido</b>, porque una premisa es falsa. Un argumento sólido es válido y con premisas verdaderas.</p>'''),
        ('Lógica proposicional', r'''<p>Representamos proposiciones simples con letras (p: «llueve») y las unimos con conectivas. Una <b>tabla de verdad</b> muestra cuándo es verdadera una fórmula compuesta. El condicional \(p\to q\) solo es falso cuando p es verdadera y q falsa. Formas válidas: <b>modus ponens</b> (Si llueve, la calle se moja; llueve; luego se moja), <b>modus tollens</b> (la calle no está mojada; luego no ha llovido) y el silogismo hipotético.</p>'''),
        ('Inducción y abducción', r'''<p>La <b>inducción</b> generaliza a partir de casos: «todos los cisnes observados son blancos, luego todos lo son». Su conclusión es solo probable (aparecieron cisnes negros en Australia). La <b>abducción</b> elige la mejor explicación: si la calle está mojada y hay nubes, lo más probable es que haya llovido.</p>'''),
        ('Falacias', r'''<p>Las falacias son frecuentes en política, publicidad y redes: atacar a la persona (<i>ad hominem</i>), deformar al rival (hombre de paja), apelar a la mayoría o a la autoridad no experta, plantear falsos dilemas o confundir correlación con causa. Detectarlas protege de la manipulación.</p>
<div class="box trap"><b>Cuidado</b> «Si estudio, apruebo; he aprobado; luego he estudiado» es inválido: se puede aprobar por otras razones.</div>'''),
    ],
    reel='fi1-t2-logica', sim=('validez', 'Tabla de verdad', 'Elige una forma de argumento: el simulador construye la tabla de verdad y marca si hay algún caso con premisas verdaderas y conclusión falsa (entonces es inválido).'),
    ejemplos=[
        dict(t='Validez', enun='¿Es válido? «Si es un mamífero, respira por pulmones. El delfín respira por pulmones. Luego es un mamífero.»',
             sol=r'''<p>Forma: p → q, q ⊢ p. Es la falacia de afirmar el consecuente: aunque aquí la conclusión sea verdadera, la forma no la garantiza (los pájaros también respiran por pulmones).</p><p class="sol-ok">Inválido.</p>'''),
        dict(t='Formalizar', enun='Formaliza: «Si no estudias, no aprobarás. Has aprobado. Luego has estudiado.»',
             sol=r'''<p>p: estudias; q: apruebas. ¬p → ¬q; q ⊢ p. Es modus tollens sobre ¬p → ¬q.</p><p class="sol-ok">Válido.</p>'''),
        dict(t='Falacia', enun='«No podemos hacer caso a su propuesta sobre el clima: ¡si ni siquiera tiene coche eléctrico!» ¿Qué falacia es?',
             sol=r'''<p class="sol-ok">Ad hominem (tu quoque): ataca a la persona, no a la propuesta.</p>'''),
    ],
    test=[
        dict(q='Un argumento válido con premisas falsas…', o=[('puede tener conclusión falsa', True, 'La validez no garantiza la verdad.'), ('siempre tiene conclusión verdadera', False, 'No.'), ('es imposible', False, 'Sí es posible.'), ('es una falacia', False, 'No.')]),
        dict(q='p → q, ¬q ⊢ ¬p se llama…', o=[('modus tollens', True, 'Negar el consecuente.'), ('modus ponens', False, 'Afirmar el antecedente.'), ('afirmar el consecuente', False, 'Es inválido.'), ('silogismo', False, 'No.')]),
        dict(q='¿Cuándo es falso p → q?', o=[('cuando p es V y q es F', True, 'Único caso.'), ('cuando p es F', False, 'Es verdadero.'), ('cuando q es V', False, 'Es verdadero.'), ('nunca', False, 'No.')]),
        dict(q='«Millones de personas lo creen, así que es verdad» es…', o=[('ad populum', True, 'Apelación a la mayoría.'), ('ad hominem', False, 'No.'), ('hombre de paja', False, 'No.'), ('válido', False, 'No.')]),
    ],
    trucos=['Formaliza con letras antes de juzgar.', 'Busca un contraejemplo: premisas V y conclusión F.', 'Pregunta: ¿ataca la idea o a la persona?'],
    errores=['Confundir verdad y validez.', 'Creer que el condicional es verdadero solo si p y q lo son.', 'Llamar falacia a cualquier argumento con el que no estás de acuerdo.'],
    videos=[('C0KXNaexs-I', 'Las falacias: qué son y cómo identificarlas', 'Roxana Kreimer')],
    mas=r'''<p>Busca en un debate televisado o en un vídeo de redes tres falacias distintas y explica por qué lo son.</p>''',
)
