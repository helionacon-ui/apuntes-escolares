from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 320
    b = arrow_defs()
    b += f'<rect x="10" y="10" width="{W-20}" height="130" rx="10" fill="{AC}" opacity=".08"/>'
    b += txt(W / 2, 32, 'MUNDO INTELIGIBLE (Ideas)', AC, 13, 'middle', True)
    b += txt(W / 2, 56, 'Idea de Bien (como el sol)', AC, 12, 'middle', True)
    b += txt(W / 2, 80, 'Ideas: Justicia, Belleza, Igualdad…', FG, 11.5, 'middle')
    b += txt(W / 2, 104, 'Entes matemáticos', FG, 11.5, 'middle')
    b += txt(W / 2, 128, 'eterno · inmutable · uno · se conoce con la razón', MU, 10.5, 'middle')
    b += f'<rect x="10" y="180" width="{W-20}" height="130" rx="10" fill="{C4}" opacity=".08"/>'
    b += txt(W / 2, 202, 'MUNDO SENSIBLE', C4, 13, 'middle', True)
    b += txt(W / 2, 226, 'Cosas: este caballo, esta mesa, este acto justo', FG, 11.5, 'middle')
    b += txt(W / 2, 250, 'Imágenes: sombras y reflejos', FG, 11.5, 'middle')
    b += txt(W / 2, 298, 'cambiante · múltiple · copia · se percibe con los sentidos', MU, 10.5, 'middle')
    b += line(60, 178, 60, 144, C6, 2, arrow=True) + txt(72, 166, 'participación / imitación (mímesis)', C6, 10.5, 'start', True)
    f1 = svg(W, H, b, 'Esquema de los dos mundos de Platón')
    rows = [('Razón', 'sabiduría · gobernantes (filósofos)', AC),
            ('Ánimo (irascible)', 'valentía · guardianes', C4),
            ('Apetito', 'templanza · productores', C3),
            ('Justicia', 'cada parte hace lo suyo, en armonía', C6)]
    f2 = tabla(rows, x2=150, size=11.5, label='Correspondencia entre las partes del alma y las clases de la polis en Platón')
    return [('La teoría de las Ideas', f1, 'Las cosas sensibles son copias imperfectas de las Ideas; la flecha indica que lo sensible «participa» de lo inteligible.'),
            ('Alma y ciudad', f2, 'La ciudad justa reproduce en grande el alma justa: cada clase y cada parte cumple su función.')]


T = dict(
    n=2, id='platon', titulo='Platón: las Ideas, el conocimiento y la ciudad justa', bloque='Filosofía antigua', saberes=['A2', 'D1'],
    objetivo='Explicar el dualismo ontológico y antropológico de Platón, su teoría del conocimiento (línea dividida, caverna, reminiscencia) y su teoría política, y relacionarlo con otros autores.',
    flash=[
        'Dualismo ontológico: mundo inteligible (Ideas, eternas y perfectas) y mundo sensible (copias cambiantes).',
        'La Idea suprema es el Bien. Las cosas participan de las Ideas o las imitan.',
        'Conocimiento: opinión (doxa: imaginación y creencia) frente a ciencia (episteme: razonamiento matemático e inteligencia). Conocer es recordar (reminiscencia).',
        'Alma: inmortal, encerrada en el cuerpo, con tres partes (racional, irascible, concupiscible).',
        'Ciudad justa: gobernantes filósofos, guardianes y productores; justicia = armonía de las partes.',
    ],
    cero=[
        'Platón vio morir a su maestro Sócrates condenado por una democracia. Quiso demostrar que existe una verdad y una justicia que no dependen de la opinión de la mayoría.',
        'Para ello imaginó dos mundos: el que vemos, siempre cambiante, y otro que solo se capta pensando, donde están los modelos perfectos de las cosas.',
        'El mito de la caverna resume todo: vivimos mirando sombras y la educación consiste en girarse hacia la luz.',
    ],
    fondo=[
        ('Contexto y obra', r'''<p>Platón (427-347 a. C.), ateniense de familia aristocrática, discípulo de Sócrates, fundó la <b>Academia</b> en 387 a. C. Escribió <b>diálogos</b> en los que Sócrates suele ser el protagonista: <i>Apología</i>, <i>Menón</i>, <i>Fedón</i>, <i>Banquete</i>, <i>República</i>, <i>Fedro</i>, <i>Leyes</i>. Su filosofía responde a dos problemas heredados: el relativismo de los sofistas (si todo es opinión, no hay justicia verdadera) y el debate entre Heráclito y Parménides sobre el cambio. Platón da la razón a los dos: el mundo sensible cambia (Heráclito) y el mundo de las Ideas es inmutable (Parménides).</p>'''),
        ('Ontología y epistemología', r'''<p>Las <b>Ideas</b> son realidades eternas, inmutables, universales, que existen separadas de las cosas y son su modelo. La más alta es la <b>Idea de Bien</b>, que, como el sol, hace que lo demás sea y pueda conocerse. Las cosas sensibles <b>participan</b> de las Ideas o las <b>imitan</b> de forma imperfecta. En la <b>línea dividida</b> (<i>República</i> VI), a cada nivel de realidad le corresponde un grado de conocimiento: imágenes → <b>imaginación</b> (eikasía); cosas → <b>creencia</b> (pístis); estas dos forman la <b>opinión</b> (doxa). Entes matemáticos → <b>razonamiento</b> (diánoia); Ideas → <b>inteligencia</b> (nóesis), que juntas son la <b>ciencia</b> (episteme). El ascenso se hace mediante la <b>dialéctica</b>. El <b>mito de la caverna</b> (<i>República</i> VII) dramatiza este camino y la misión del filósofo, que debe volver a la caverna para liberar a los demás. Según la teoría de la <b>reminiscencia</b> (<i>Menón</i>, <i>Fedón</i>), el alma contempló las Ideas antes de nacer y conocer es recordar.</p>'''),
        ('Antropología, ética y política', r'''<p>El ser humano es un <b>alma</b> inmortal unida accidentalmente a un <b>cuerpo</b> (dualismo antropológico: el cuerpo como «cárcel»). En el <b>mito del carro alado</b> (<i>Fedro</i>), el auriga es la razón y dos caballos representan el ánimo y el apetito. Cada parte tiene su virtud: <b>sabiduría</b>, <b>valentía</b> y <b>templanza</b>; la <b>justicia</b> es la armonía entre ellas. Platón mantiene el intelectualismo moral de Sócrates. En la <b>República</b>, la ciudad justa tiene tres clases que se corresponden con las partes del alma: <b>gobernantes-filósofos</b>, <b>guardianes</b> y <b>productores</b>. Gobiernan los que conocen el Bien; por eso la <b>educación</b> es la gran tarea del Estado. Las dos clases superiores viven sin propiedad privada ni familia propia. Platón critica la democracia ateniense porque decide por opinión y no por conocimiento.</p>
<div class="box trap"><b>Cuidado</b> En el examen, relaciona cada idea con su texto: la línea y la caverna con la ciencia frente a la opinión; el carro alado con las partes del alma; la ciudad ideal con la justicia.</div>'''),
    ],
    reel='f-t2-platon', sim=('caverna', 'Subir por la caverna', 'Recorre los cuatro grados de la línea dividida: el simulador te muestra qué se ve en cada nivel de la caverna, cómo se llama ese conocimiento y su objeto.'),
    ejemplos=[
        dict(t='Analiza', enun=r'''<p>Explica la relación entre el mito de la caverna y la línea dividida.</p>''',
             sol=r'''<p>Las <b>sombras</b> de la pared son las imágenes (imaginación); los <b>objetos</b> que se pasean tras el muro son las cosas sensibles (creencia). Salir de la caverna y ver los <b>reflejos</b> en el agua equivale al razonamiento matemático; contemplar las cosas a la luz es la inteligencia de las Ideas, y el <b>sol</b> es la Idea de Bien. El prisionero liberado que vuelve es el filósofo que debe gobernar y educar, aunque los demás lo rechacen (alusión a la muerte de Sócrates).</p>'''),
        dict(t='Relaciona', enun=r'''<p>Relaciona el innatismo de Platón con la postura de otro autor.</p>''',
             sol=r'''<p>Platón cree que las Ideas están en el alma antes del nacimiento y se recuerdan. <b>Descartes</b> retoma un innatismo racionalista: hay ideas innatas (Dios, el infinito, las verdades matemáticas) que no proceden de los sentidos. En cambio, <b>Aristóteles</b> y sobre todo <b>Hume</b> sostienen que todo conocimiento parte de la experiencia sensible; para Hume, toda idea es copia de una impresión.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Deben gobernar los que más saben? Diserta a partir de Platón.</p>''',
             sol=r'''<p>Esquema: <b>Tesis de Platón</b>: el gobierno debe basarse en el conocimiento, no en la opinión. <b>A favor</b>: en asuntos técnicos (salud pública, clima, economía) conviene escuchar a expertos. <b>En contra</b>: ¿quién decide quién sabe? El saber no garantiza la honradez y excluir a la mayoría elimina el control sobre el poder; Arendt defendería que la política es pluralidad y diálogo entre iguales. <b>Conclusión</b>: democracia que cuente con conocimiento experto pero donde decidan los ciudadanos. Ejemplo: las decisiones sobre el Mar Menor combinan informes científicos y deliberación pública.</p>'''),
    ],
    test=[
        dict(q='En la línea dividida, la diánoia corresponde a…', o=[
            ('El razonamiento sobre los entes matemáticos', True, 'Segundo grado de la ciencia.'),
            ('Las sombras e imágenes', False, 'Eso es la eikasía.'),
            ('La contemplación de las Ideas', False, 'Eso es la nóesis.'),
            ('La creencia sobre las cosas sensibles', False, 'Eso es la pístis.')]),
        dict(q='Para Platón, la justicia en el alma es…', o=[
            ('La armonía entre sus tres partes, dirigidas por la razón', True, 'Cada parte hace lo suyo.'),
            ('Lo que acuerda la mayoría', False, 'Eso es convencionalismo sofista.'),
            ('El término medio entre dos vicios', False, 'Eso es Aristóteles.'),
            ('La obediencia a Dios', False, 'No.')]),
        dict(q='La teoría de la reminiscencia afirma que…', o=[
            ('Conocer es recordar lo que el alma contempló', True, 'Innatismo platónico.'),
            ('Todo conocimiento viene de los sentidos', False, 'Empirismo.'),
            ('Las Ideas están en las cosas', False, 'Eso es Aristóteles.'),
            ('No podemos conocer nada', False, 'Escepticismo.')]),
        dict(q='En la ciudad ideal, ¿quiénes no tienen propiedad privada?', o=[
            ('Gobernantes y guardianes', True, 'Para que no les distraiga el interés propio.'),
            ('Los productores', False, 'Ellos sí tienen.'),
            ('Todos los ciudadanos', False, 'No.'),
            ('Solo los esclavos', False, 'No.')]),
    ],
    trucos=['Platón = dos mundos. Si un texto habla de sombras, copias, recuerdo o Bien, es suyo.', 'Une siempre ontología → conocimiento → alma → política: es un sistema.', 'Contrapón Platón con Aristóteles (Ideas separadas frente a forma en la materia) y con Nietzsche (que critica los «trasmundos»).'],
    errores=['Decir que las Ideas son pensamientos de la mente: para Platón son realidades.', 'Confundir la nóesis (Ideas) con la diánoia (matemáticas).', 'Atribuir el término medio a Platón.'],
    videos=[('uLaqau9pfv4', 'Platón: teoría de las Ideas y mito de la caverna', 'Unboxing Philosophy'), ('XoHjWzYM83w', 'Platón (Historia de la Filosofía, 2.º Bachillerato)', 'Following Filo')],
    mas=r'''<p>Puedes leer la <i>República</i> y otros diálogos traducidos en la <a href="https://www.cervantesvirtual.com/" rel="noopener" target="_blank">Biblioteca Virtual Miguel de Cervantes</a>. Compara siempre con los fragmentos que recoge la antología oficial de la PAU de la Universidad de Murcia.</p>''',
)
