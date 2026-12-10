from svgs import *
from ._fig import tabla, caja


def figs():
    b = arrow_defs()
    b += caja(170, 10, 200, 44, 'TESIS', ['idea que se defiende'], AC)
    for i, (t, s, c) in enumerate([('Argumento 1', 'datos', C2), ('Argumento 2', 'autoridad', C3), ('Contraargumento', 'y refutación', C4)]):
        x = 10 + i * 180
        b += caja(x, 100, 160, 44, t, [s], c) + line(x + 80, 98, 270, 58, FG, 1.5, arrow=True)
    b += caja(170, 180, 200, 40, 'CONCLUSIÓN', [], C6)
    for i in range(3):
        b += line(270, 178, 90 + i * 180, 146, MU, 1, arrow=False)
    f1 = svg(540, 228, b, 'Esquema de un texto argumentativo')
    rows = [('Datos', 'cifras y hechos comprobables', AC), ('Autoridad', 'cita de un experto o institución', C2), ('Ejemplo', 'caso concreto que ilustra', C3), ('Causa-efecto', 'si A entonces B', C4),
            ('Analogía', 'comparación con un caso parecido', C5), ('Sentir general', 'lo que piensa la mayoría (débil)', C6), ('Falacia', 'argumento engañoso: ad hominem, generalización', MU)]
    f2 = tabla(rows, x2=120, size=13, label='Tipos de argumentos')
    return [('Estructura', f1, 'La tesis puede ir al principio, al final o en ambos lugares.'),
            ('Argumentos', f2, 'Un buen texto combina varios tipos y refuta las objeciones.')]


T = dict(
    n=4, id='argumentacion', titulo='La argumentación: leer y escribir opinión', bloque='Comunicación', saberes=['B4', 'B5'],
    objetivo='Reconocer la tesis, los argumentos y las falacias en textos de opinión, y planificar, redactar y revisar textos argumentativos propios.',
    flash=[
        'Tesis: la idea que defiende el autor.',
        'Argumentos: datos, autoridad, ejemplo, causa-efecto, analogía, sentir general.',
        'Contraargumento: objeción que se presenta para refutarla.',
        'Falacias: ataque personal, falsa generalización, falso dilema, apelación a la emoción.',
        'Escribir: planificar (esquema) → redactar → revisar (coherencia, cohesión, ortografía).',
    ],
    cero=[
        'Argumentar es dar razones para convencer.',
        'Una opinión sin razones no convence.',
        'Escuchar la postura contraria te ayuda a defender mejor la tuya.',
    ],
    fondo=[
        ('Estructura', r'''<p>Un texto argumentativo suele tener <b>introducción</b> (presenta el tema y la tesis), <b>cuerpo argumentativo</b> y <b>conclusión</b>. Según dónde aparezca la tesis, la estructura es deductiva, inductiva o encuadrada. Los géneros más habituales son la columna, el editorial, la carta al director, el ensayo y el debate.</p>'''),
        ('Argumentos y recursos', r'''<p>Los argumentos <b>racionales</b> se apoyan en datos, autoridad, causa-efecto o analogía; los <b>afectivos</b> apelan a las emociones. Recursos lingüísticos: modalidad (adjetivos valorativos, verbos de opinión como «creo», «considero»), preguntas retóricas, ironía, primera persona del plural inclusiva, conectores de oposición y consecuencia.</p>'''),
        ('Falacias', r'''<p>Una <b>falacia</b> parece un argumento válido pero no lo es: atacar a la persona en lugar de a su idea (<i>ad hominem</i>), generalizar a partir de un caso, plantear solo dos opciones cuando hay más (falso dilema), o deducir que algo es verdad porque lo hace mucha gente. Detectarlas es clave para leer la prensa y las redes de forma crítica.</p>'''),
        ('Escribir un texto de opinión', r'''<p>1) <b>Planifica</b>: tesis en una frase, dos o tres argumentos de tipos distintos, una objeción y su refutación. 2) <b>Redacta</b>: un párrafo por argumento, con conectores («en primer lugar», «además», «aunque es cierto que…», «por tanto»). 3) <b>Revisa</b>: ¿se entiende la tesis?, ¿hay repeticiones?, ¿faltan tildes? Unas 200-250 palabras bastan para un buen texto de clase.</p>
<div class="box trap"><b>Cuidado</b> «Yo pienso que…» repetido no es argumentar: las razones deben sostenerse por sí mismas.</div>'''),
    ],
    reel='l3-t4-argumentos', sim=('argumentos', 'Detector de argumentos', 'Lee cada fragmento y elige qué tipo de argumento o falacia es. Verás la explicación.'),
    ejemplos=[
        dict(t='Identificar la tesis', enun='«Cartagena necesita más carriles bici. Cada día miles de estudiantes se desplazan a la UPCT, y muchos lo harían en bici si fuera seguro. Ciudades como Valencia lo han demostrado.» Tesis y argumentos.',
             sol=r'''<p>Tesis: hacen falta más carriles bici. Argumentos: dato (miles de estudiantes), causa-efecto (si fuera seguro, irían en bici), analogía o ejemplo (Valencia).</p><p class="sol-ok">Estructura deductiva: tesis al principio.</p>'''),
        dict(t='Detectar falacias', enun='«No hagáis caso a su propuesta sobre el horario: ese profesor siempre llega tarde.» ¿Qué falacia es?',
             sol=r'''<p class="sol-ok">Ad hominem: ataca a la persona, no a la propuesta.</p>'''),
        dict(t='Planificar', enun='Haz el esquema de un texto sobre «¿Debería prohibirse el móvil en los institutos?».',
             sol=r'''<p>Tesis: regular su uso, no prohibirlo. A1: distrae en clase (dato de estudios). A2: es útil para buscar información (ejemplo). Contraargumento: «favorece el ciberacoso» → refutación: la educación digital lo previene mejor que la prohibición. Conclusión: normas claras y uso pedagógico.</p><p class="sol-ok">Tesis + 2 argumentos + contraargumento refutado + conclusión.</p>'''),
    ],
    test=[
        dict(q='«Según la OMS, dormir menos de 7 horas…» es un argumento de…', o=[('autoridad', True, 'Cita a una institución.'), ('analogía', False, 'No.'), ('sentir general', False, 'No.'), ('ejemplo', False, 'No.')]),
        dict(q='«O estás conmigo o contra mí» es…', o=[('falso dilema', True, 'Solo dos opciones.'), ('ad hominem', False, 'No.'), ('autoridad', False, 'No.'), ('analogía', False, 'No.')]),
        dict(q='La tesis es…', o=[('la idea que se defiende', True, 'Eje del texto.'), ('el primer argumento', False, 'No.'), ('el tema', False, 'El tema es el asunto.'), ('la conclusión siempre', False, 'Puede estar al principio.')]),
        dict(q='¿Qué conector introduce un contraargumento?', o=[('Aunque es cierto que…', True, 'Concede para refutar.'), ('Además', False, 'Suma.'), ('Por tanto', False, 'Consecuencia.'), ('En primer lugar', False, 'Orden.')]),
    ],
    trucos=['Un argumento por párrafo.', 'Anticipa la objeción más fuerte y respóndela.', 'Cierra volviendo a la tesis con otras palabras.'],
    errores=['Confundir tema y tesis.', 'Usar solo argumentos afectivos.', 'No revisar la ortografía.'],
    videos=[('4FHMidxnQyg', 'Cómo hacer un texto argumentativo o de opinión', 'LenGuay')],
    mas=r'''<p>Lee una carta al director de un periódico regional y evalúa sus argumentos: ¿son racionales o afectivos? ¿Hay alguna falacia?</p>''',
)
