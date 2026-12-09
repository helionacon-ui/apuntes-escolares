from svgs import *
from ._fig import eje
import math


def arco(cx, base, tipo, c, r=38):
    """Dibuja un arco esquemático (intradós) de luz 2r con base en y=base."""
    if tipo == 'medio punto':
        d = f'M{cx - r},{base} L{cx - r},{base - 20} A{r},{r} 0 0 1 {cx + r},{base - 20} L{cx + r},{base}'
    elif tipo == 'herradura':
        a = math.radians(30)
        x0, y0 = cx - r * math.cos(a) * .82, base - 20 + r * math.sin(a) * .9
        d = f'M{cx - r * .82},{base} L{x0:.1f},{y0:.1f} A{r},{r} 0 1 1 {2 * cx - x0:.1f},{y0:.1f} L{cx + r * .82},{base}'
    elif tipo == 'apuntado':
        d = f'M{cx - r},{base} L{cx - r},{base - 20} A{2 * r},{2 * r} 0 0 1 {cx},{base - 20 - r * 1.73:.1f} A{2 * r},{2 * r} 0 0 1 {cx + r},{base - 20} L{cx + r},{base}'
    else:  # lobulado
        d = f'M{cx - r},{base} L{cx - r},{base - 20}'
        n = 5
        for i in range(n):
            a1 = math.pi - math.pi * (i + 1) / n
            x1, y1 = cx + r * math.cos(a1), base - 20 - r * math.sin(a1)
            d += f' A{r / 3.2},{r / 3.2} 0 0 1 {x1:.1f},{y1:.1f}'
        d += f' L{cx + r},{base}'
    return f'<path d="{d}" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-width="2.5"/>'


def figs():
    b = ''
    for k, (t, c, nota) in enumerate([('medio punto', AC, 'Roma, románico'), ('herradura', C4, 'visigodo, califal'), ('apuntado', C3, 'gótico, almohade'), ('lobulado', C6, 'califal, nazarí')]):
        x = 60 + k * 115
        b += arco(x, 140, t, c) + txt(x, 160, t.capitalize(), c, 12.5, 'middle', True) + txt(x, 176, nota, MU, 10.5)
    f1 = svg(460, 188, b, 'Tipos de arco')
    ev = [(785, 'Mezquita de Córdoba', AC, 0), (842, 'S.ª M.ª del Naranco', C6, 1), (961, 'mihrab de al-Hakam II', C4, 2), (1050, 'Aljafería (Zaragoza)', C5, 3),
          (1150, 'Monteagudo (Murcia)', C2, 1), (1184, 'Giralda (Sevilla)', C3, 0), (1360, 'Patio de los Leones', C4, 2)]
    f2 = eje(ev, 760, 1400, w=540, label='Arte en la Península Ibérica (siglos VIII-XIV)')
    return [('El arco como pista', f1, 'El tipo de arco ayuda a fechar un edificio: la herradura es visigoda y, sobre todo, califal.'),
            ('Del emirato a los nazaríes', f2, 'Siete siglos de arte andalusí conviven con el prerrománico y el románico cristianos.')]


T = dict(
    n=4, id='medieval', titulo='Arte paleocristiano, bizantino e islámico', bloque='El arte medieval', saberes=['B1', 'D1'],
    objetivo='Explicar cómo el cristianismo adapta las formas romanas, analizar la arquitectura y el mosaico bizantinos y comentar las etapas del arte hispanomusulmán, con la Mezquita de Córdoba y la Alhambra.',
    flash=[
        'Paleocristiano: catacumbas y basílica de planta longitudinal (nave central más alta, ábside).',
        'Bizantino: planta central y cúpula sobre pechinas; Santa Sofía (532-537); mosaicos de Rávena.',
        'Islam: anicónico (sin figuras en la mezquita), decoración geométrica, vegetal (ataurique) y epigráfica.',
        'Al-Ándalus: Mezquita de Córdoba (785 y ampliaciones), Aljafería, Giralda (almohade), Alhambra (nazarí, siglos XIII-XIV).',
        'Murcia: Castillejo de Monteagudo y el palacio de Santa Clara, del reino de Ibn Mardanish (siglo XII) y época posterior.',
    ],
    cero=[
        'Cuando el cristianismo se legaliza (313), necesita grandes edificios: copia la basílica romana.',
        'Bizancio, la capital del Imperio romano de Oriente, crea iglesias de planta central con enormes cúpulas.',
        'El arte islámico prefiere decorar con geometría, plantas y escritura en lugar de figuras humanas.',
    ],
    fondo=[
        ('Arte paleocristiano', r'''<p>Antes del <b>Edicto de Milán</b> (313) los cristianos se reunían en casas y enterraban a sus muertos en <b>catacumbas</b>, decoradas con pinturas de símbolos (pez, ancla, Buen Pastor). Después adoptan la <b>basílica</b> romana: planta <b>longitudinal</b> con nave central más alta que las laterales (luz por ventanas altas), <b>ábside</b> semicircular al fondo, <b>atrio</b> y nártex a la entrada, techumbre de madera. Ejemplos: San Pedro del Vaticano (desaparecida), Santa María la Mayor. Para bautisterios y mausoleos se usa la <b>planta central</b>. La decoración preferida es el <b>mosaico</b>.</p>'''),
        ('Arte bizantino', r'''<p>Con <b>Justiniano</b> (siglo VI) Bizancio vive su primera edad de oro. <b>Santa Sofía</b> de Constantinopla (532-537, Antemio de Tralles e Isidoro de Mileto) combina eje longitudinal y planta central: una gran <b>cúpula</b> de unos 31 m apoyada sobre <b>pechinas</b> (triángulos curvos que pasan del cuadrado al círculo), contrarrestada por semicúpulas; una corona de ventanas en la base hace que parezca flotar. En <b>Rávena</b>, San Vital conserva los <b>mosaicos</b> de Justiniano y Teodora: figuras frontales, hieráticas, sobre fondo dorado, sin profundidad: arte simbólico, al servicio de la unión entre poder imperial y religioso. La pintura de <b>iconos</b> continúa esta tradición.</p>'''),
        ('Arte islámico y Al-Ándalus', r'''<p>El arte islámico es <b>anicónico</b> en el ámbito religioso y usa materiales pobres (ladrillo, yeso, madera) cubiertos de rica decoración: <b>lacería</b> geométrica, <b>ataurique</b> (vegetal) y <b>epigrafía</b> (versículos del Corán). La <b>mezquita</b> tiene patio con fuente para las abluciones, sala de oración con el muro de la <b>quibla</b> orientado a La Meca y el <b>mihrab</b>, y un <b>alminar</b>. En <b>Al-Ándalus</b>: la <b>Mezquita de Córdoba</b> (iniciada por Abderramán I en 785 y ampliada hasta Almanzor), con arcos de herradura superpuestos y bicolores (dovelas rojas y blancas) y el <b>mihrab</b> de al-Hakam II con cúpula de nervios y mosaicos; la Aljafería de Zaragoza (taifa, siglo XI); la <b>Giralda</b> de Sevilla, alminar almohade (1184-1198), sobria y de ladrillo con paños de sebka; y la <b>Alhambra</b> nazarí de Granada, palacio de patios y agua (Comares, Leones) con muqarnas y yeserías.</p>'''),
        ('El arte cristiano altomedieval y Murcia', r'''<p>En los reinos cristianos se desarrollan el arte <b>visigodo</b> (San Juan de Baños, 661, con arco de herradura), el <b>asturiano</b> (Santa María del Naranco, palacio de Ramiro I, 842-848, con bóveda de cañón y arcos fajones) y el <b>mozárabe</b> o de repoblación (San Miguel de Escalada). En la <b>Región de Murcia</b>, el emir <b>Ibn Mardanish</b> (el «Rey Lobo», siglo XII) levantó el <b>Castillejo de Monteagudo</b>, un palacio de recreo con patio de crucero y albercas en medio de la huerta; en el <b>monasterio de Santa Clara la Real</b> de Murcia se conservan restos de un palacio andalusí con yeserías y una gran alberca, que hoy se visitan en su museo.</p>
<div class="box trap"><b>Cuidado</b> El arco de herradura no lo inventaron los musulmanes: ya existía en el arte visigodo; Córdoba lo hizo más cerrado.</div>'''),
    ],
    reel='a-t4-medieval', sim=('arcos', 'Arcos y estilos', 'Elige un tipo de arco: el simulador lo dibuja y te dice en qué estilos aparece y un ejemplo.'),
    ejemplos=[
        dict(t='Mezquita de Córdoba', enun=r'''<p>Explica las fases de construcción de la Mezquita de Córdoba y sus rasgos.</p>''',
             sol=r'''<p><b>Abderramán I</b> (785): sala de 11 naves perpendiculares a la quibla con columnas reutilizadas; para ganar altura, <b>doble arquería</b>: arcos de herradura abajo y de medio punto arriba, con dovelas bicolores de piedra y ladrillo. Ampliaciones de <b>Abderramán II</b> y, sobre todo, de <b>al-Hakam II</b> (961-976): <b>arcos lobulados</b> entrecruzados, cúpulas de nervios y el <b>mihrab</b> con mosaicos bizantinos. <b>Almanzor</b> (987) la amplía hacia el este. En el siglo XVI se construyó una catedral en su interior. Es el gran símbolo del <b>Califato</b>.</p>'''),
        dict(t='Santa Sofía', enun=r'''<p>¿Cómo resuelve Santa Sofía el problema de colocar una cúpula sobre una planta cuadrada?</p>''',
             sol=r'''<p>Con <b>pechinas</b>: cuatro triángulos esféricos entre los arcos que pasan del cuadrado de los pilares al círculo de la cúpula. Los empujes de la cúpula se transmiten a dos <b>semicúpulas</b> en el eje longitudinal y a contrafuertes en los laterales. La hilera de <b>40 ventanas</b> en la base de la cúpula hace que la luz la separe visualmente del edificio: parece suspendida, un símbolo del cielo.</p>'''),
        dict(t='Alhambra', enun=r'''<p>Comenta el Patio de los Leones de la Alhambra.</p>''',
             sol=r'''<p>Palacio nazarí de <b>Muhammad V</b> (segunda mitad del siglo XIV). Patio rectangular dividido en cuatro por canales de agua que salen de la <b>fuente de los leones</b> (símbolo de los ríos del paraíso). Rodeado por una galería con unas <b>124 columnas</b> finas de mármol, solas o agrupadas, que sostienen arcos de yesería caladas con <b>ataurique</b> y <b>mocárabes</b>. Templetes salientes en los lados cortos. Materiales pobres (yeso, madera) con decoración rica: el efecto es de ligereza y de lujo. Expresa el refinamiento del último reino andalusí.</p>'''),
    ],
    test=[
        dict(q='Las pechinas sirven para…', o=[
            ('Pasar de una planta cuadrada a una cúpula circular', True, 'Triángulos esféricos.'),
            ('Iluminar la nave', False, 'No.'),
            ('Separar la mezquita del patio', False, 'No.'),
            ('Decorar los arcos', False, 'No.')]),
        dict(q='En la mezquita, el muro orientado a La Meca es…', o=[
            ('La quibla', True, 'En él se abre el mihrab.'),
            ('El alminar', False, 'Es la torre.'),
            ('El sahn', False, 'Es el patio.'),
            ('El nártex', False, 'Es cristiano.')]),
        dict(q='La Giralda es una obra…', o=[
            ('Almohade', True, '1184-1198.'),
            ('Califal', False, 'No.'),
            ('Nazarí', False, 'No.'),
            ('Gótica', False, 'Su remate es renacentista.')]),
        dict(q='Los mosaicos de San Vital de Rávena muestran…', o=[
            ('A Justiniano y Teodora', True, 'Siglo VI.'),
            ('A Constantino', False, 'No.'),
            ('Escenas de las catacumbas', False, 'No.'),
            ('Paisajes realistas', False, 'Fondo dorado, sin paisaje.')]),
    ],
    trucos=['Fecha lo andalusí por el arco: herradura (califal), lobulados (al-Hakam II), sebka (almohade), mocárabes (nazarí).', 'Bizantino = cúpula sobre pechinas + mosaico con fondo dorado.', 'Cita Monteagudo como ejemplo murciano.'],
    errores=['Confundir mihrab (nicho) y minarete (torre).', 'Decir que la Alhambra es una mezquita: es una ciudad palatina.', 'Llamar «árabe» a todo lo hispanomusulmán: usa la etapa (emiral, califal, taifa, almohade, nazarí).'],
    videos=[('tQkK6KSqvjQ', 'Mezquita de Córdoba: comentario para Selectividad', 'Novaschool Online')],
    mas=r'''<p>El <a href="https://www.alhambra-patronato.es/" rel="noopener" target="_blank">Patronato de la Alhambra</a> tiene información de cada palacio. Compara el Patio de Comares y el de los Leones: ¿qué papel tiene el agua en cada uno?</p>''',
)
