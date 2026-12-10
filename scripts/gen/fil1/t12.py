from svgs import *
from ._fig import tabla


def figs():
    rows = [('Mímesis (Platón, Aristóteles)', 'el arte imita la realidad', AC), ('Expresión (Romanticismo)', 'el arte expresa sentimientos', C2), ('Forma', 'lo artístico está en la forma', C3),
            ('Institucional (Dickie)', 'es arte lo que el mundo del arte acepta', C4), ('Kant', 'lo bello agrada sin interés', C6)]
    f1 = tabla(rows, x2=210, size=12.5, label='¿Qué es arte? Teorías')
    rows = [('Bello', 'armonía, proporción, agrado desinteresado', AC), ('Sublime', 'lo inmenso que sobrecoge (tormenta en el mar)', C2), ('Feo', 'también puede tener valor estético', C3),
            ('Gusto', '¿subjetivo o con criterios compartidos?', C4), ('Industria cultural', 'Adorno: arte convertido en mercancía', C5)]
    f2 = tabla(rows, x2=150, size=12.5, label='Categorías estéticas')
    return [('Arte', f1, 'Duchamp expuso un urinario (1917): ¿por qué es arte?'),
            ('Categorías', f2, 'Kant: lo bello aspira a un acuerdo universal aunque no se demuestre.')]


T = dict(
    n=12, id='estetica', titulo='Estética: belleza, arte y creación', bloque='Acción y creación', saberes=['C5'],
    objetivo='Reflexionar sobre la belleza, el gusto y la definición de arte, comparando teorías desde Platón hasta el arte contemporáneo y la cultura de masas.',
    flash=[
        'Estética: reflexión filosófica sobre la belleza y el arte.',
        'Mímesis: el arte como imitación (Platón la desconfía; Aristóteles la valora).',
        'Kant: lo bello agrada sin interés; lo sublime sobrecoge.',
        'Teoría institucional: el mundo del arte decide qué es arte.',
        'Adorno: industria cultural y arte como mercancía.',
    ],
    cero=[
        '¿Por qué una canción nos gusta y otra no?',
        '¿Es arte un grafiti en una pared de Cartagena?',
        'Hay obras que nos impresionan aunque no sean «bonitas».',
    ],
    fondo=[
        ('Belleza y gusto', r'''<p>La <b>estética</b> estudia la experiencia de lo bello y el arte. Para los griegos, lo bello era armonía y proporción. <b>Hume</b> pensaba que el gusto es subjetivo, aunque los críticos expertos coinciden. <b>Kant</b> distingue lo agradable (personal) de lo <b>bello</b>, que agrada «sin interés» y aspira a que todos estén de acuerdo; y lo <b>sublime</b>, lo inmenso o poderoso que nos sobrecoge, como una tormenta sobre el mar desde Cabo de Palos.</p>'''),
        ('¿Qué es el arte?', r'''<p>La teoría de la <b>mímesis</b> ve el arte como imitación: Platón desconfiaba de él porque es copia de una copia; Aristóteles lo valoraba porque aprendemos imitando y la tragedia produce catarsis. El Romanticismo lo entendió como <b>expresión</b> de sentimientos. En el siglo XX, Duchamp presentó objetos cotidianos como obras (ready-made), y la <b>teoría institucional</b> (Dickie) concluyó que es arte lo que el mundo del arte (museos, críticos) acepta como tal.</p>'''),
        ('Arte, sociedad y técnica', r'''<p><b>Walter Benjamin</b> señaló que la reproducción técnica (fotografía, cine) hace perder el «aura» de la obra única, pero la democratiza. <b>Adorno</b> criticó la <b>industria cultural</b>: productos en serie para el entretenimiento. Hoy se discute sobre el arte generado por IA y sobre la autoría.</p>'''),
        ('Arte y moral', r'''<p>¿Debe el arte tener fines morales o vale por sí mismo («el arte por el arte»)? ¿Se puede separar la obra de la conducta del autor? Son debates abiertos para la disertación.</p>
<div class="box trap"><b>Cuidado</b> Que algo sea subjetivo no significa que todo valga igual: Kant y Hume buscan criterios compartidos del gusto.</div>'''),
    ],
    reel='fi1-t12-estetica', sim=('estetica', '¿Es arte?', 'Decide si cada objeto es arte y descubre qué teoría estética respaldaría tu respuesta.'),
    ejemplos=[
        dict(t='Bello y sublime', enun='Clasifica: un jardín bien cuidado, una tormenta en alta mar, una montaña gigantesca, una melodía armónica.',
             sol=r'''<p class="sol-ok">Bello: jardín y melodía. Sublime: tormenta y montaña.</p>'''),
        dict(t='Duchamp', enun='¿Por qué la «Fuente» de Duchamp es un problema para la teoría de la mímesis?',
             sol=r'''<p>No imita nada: es el objeto mismo. Obliga a buscar otra definición de arte (institucional, conceptual).</p><p class="sol-ok">Porque no es imitación sino un objeto presentado como arte.</p>'''),
        dict(t='Benjamin', enun='¿Pierde algo una pintura al verla en el móvil?',
             sol=r'''<p class="sol-ok">Según Benjamin, el aura de la obra única (aquí y ahora); a cambio, llega a más gente.</p>'''),
    ],
    test=[
        dict(q='Para Kant, lo bello…', o=[('agrada sin interés', True, 'Desinteresado.'), ('es útil', False, 'No.'), ('es solo personal', False, 'Lo agradable.'), ('es lo sublime', False, 'Distintos.')]),
        dict(q='La teoría de la mímesis entiende el arte como…', o=[('imitación', True, 'Platón y Aristóteles.'), ('expresión', False, 'Romanticismo.'), ('institución', False, 'Dickie.'), ('mercancía', False, 'Adorno.')]),
        dict(q='La pérdida del «aura» se debe a…', o=[('la reproducción técnica', True, 'Benjamin.'), ('la censura', False, 'No.'), ('el mercado', False, 'Adorno.'), ('la IA', False, 'No.')]),
        dict(q='La catarsis es, para Aristóteles,…', o=[('la purificación de emociones en la tragedia', True, 'Compasión y temor.'), ('un tipo de pintura', False, 'No.'), ('lo sublime', False, 'No.'), ('una crítica', False, 'No.')]),
    ],
    trucos=['Distingue bello, sublime y agradable.', 'Un ejemplo contemporáneo (Duchamp, arte urbano, IA) da nota.', 'Une estética con ética y política.'],
    errores=['Decir que la estética solo estudia la belleza.', 'Atribuir la mímesis negativa a Aristóteles.', 'Confundir Benjamin y Adorno.'],
    videos=[('66pQXWML3Ag', '¿Qué es la estética filosófica?', 'En Minutos • Educación')],
    mas=r'''<p>Visita el Museo Regional de Arte Moderno (MURAM) de Cartagena o busca su colección en línea. Elige una obra y defiende si es bella, sublime o ninguna de las dos.</p>''',
)
