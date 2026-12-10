from svgs import *
from ._fig import tabla


def figs():
    rows = [('Animales', 'se mueven y comen a otros seres', AC), ('Plantas', 'hacen su alimento con luz (fotosíntesis)', C6), ('Hongos', 'setas, mohos y levaduras', C4), ('Protoctistas', 'algas y protozoos', C3), ('Bacterias', 'una sola célula, sin núcleo', C5)]
    f1 = tabla(rows, x2=120, size=14, label='Los cinco reinos')
    b = ''
    b += f'<ellipse cx="110" cy="100" rx="90" ry="70" fill="{C4}" fill-opacity=".12" stroke="{C4}" stroke-width="2.5"/>' + f'<circle cx="110" cy="100" r="22" fill="{C3}" fill-opacity=".3" stroke="{C3}" stroke-width="2"/>'
    b += txt(110, 105, 'núcleo', C3, 12, 'middle', True) + txt(110, 190, 'célula animal', C4, 14, 'middle', True)
    b += f'<rect x="240" y="30" width="170" height="140" rx="6" fill="{C6}" fill-opacity=".12" stroke="{C6}" stroke-width="4"/>' + f'<circle cx="325" cy="100" r="22" fill="{C3}" fill-opacity=".3" stroke="{C3}" stroke-width="2"/>'
    for x, y in ((265, 55), (385, 60), (270, 150), (390, 145)):
        b += f'<ellipse cx="{x}" cy="{y}" rx="12" ry="7" fill="{C6}" opacity=".7"/>'
    b += txt(325, 105, 'núcleo', C3, 12, 'middle', True) + txt(325, 190, 'célula vegetal', C6, 14, 'middle', True) + txt(325, 22, 'pared celular y cloroplastos', MU, 11)
    f2 = svg(420, 200, b, 'Célula animal y vegetal')
    return [('Clasificar la vida', f1, 'Todos los seres vivos nacen, se nutren, se relacionan, se reproducen y mueren.'),
            ('La unidad de la vida', f2, 'La célula vegetal tiene pared y cloroplastos (verdes), que hacen la fotosíntesis.')]


T = dict(
    n=2, id='seres-vivos', titulo='La célula y los seres vivos', bloque='Cultura científica', saberes=['A2'],
    objetivo='Reconocer la célula como unidad de los seres vivos, distinguir célula animal y vegetal, explicar las funciones vitales y clasificar los seres vivos en los cinco reinos.',
    flash=[
        'Funciones vitales: nutrición, relación y reproducción.',
        'La célula: membrana, citoplasma y núcleo.',
        'Vegetal: además, pared celular y cloroplastos.',
        'Unicelulares (una célula) y pluricelulares (muchas).',
        'Reinos: animales, plantas, hongos, protoctistas, bacterias.',
    ],
    cero=[
        'Tu cuerpo tiene billones de células.',
        'Las setas no son plantas: son hongos.',
        'Las bacterias son tan pequeñas que solo se ven con microscopio.',
    ],
    fondo=[
        ('Las funciones vitales', r'''<ul><li><b>Nutrición</b>: tomar alimento y energía.</li><li><b>Relación</b>: notar lo que pasa alrededor y responder.</li><li><b>Reproducción</b>: tener descendientes.</li></ul>
<p>Una piedra no las realiza: es un ser inerte.</p>'''),
        ('La célula', r'''<p>Todos los seres vivos están formados por <b>células</b>. Tienen una <b>membrana</b> que la envuelve, el <b>citoplasma</b> y, casi siempre, un <b>núcleo</b> que la dirige.</p>
<p>La <b>célula vegetal</b> tiene además <b>pared celular</b> (rígida) y <b>cloroplastos</b>, donde se hace la fotosíntesis. Las células se agrupan en <b>tejidos</b>, los tejidos en <b>órganos</b> y los órganos en <b>aparatos</b> o <b>sistemas</b>.</p>'''),
        ('Los cinco reinos', r'''<ul><li><b>Animales</b>: vertebrados (mamíferos, aves, reptiles, anfibios, peces) e invertebrados.</li><li><b>Plantas</b>: con flor (como el limonero) y sin flor (musgos, helechos).</li><li><b>Hongos</b>: se alimentan de restos; algunos son útiles (levadura del pan) y otros, venenosos.</li><li><b>Protoctistas</b>: algas y protozoos.</li><li><b>Bacterias</b>: muchas son beneficiosas, como las del yogur.</li></ul>
<div class="box trap"><b>Cuidado</b> Nunca toques ni comas setas del campo sin que lo diga un experto.</div>'''),
    ],
    reel='c6p-t2-vida', sim=('clave', 'Clave de animales', 'Responde a las preguntas de la clave dicotómica hasta identificar un animal de la Región de Murcia.'),
    ejemplos=[
        dict(t='Reino', enun='¿A qué reino pertenece el moho del pan?',
             sol='<p>Se alimenta de restos y no hace fotosíntesis.</p><p class="sol-ok">Reino de los hongos.</p>'),
        dict(t='Célula', enun='Una célula tiene pared y cloroplastos. ¿De qué tipo es?',
             sol='<p>Esas estructuras son propias de las plantas.</p><p class="sol-ok">Célula vegetal.</p>'),
        dict(t='Niveles', enun='Ordena de menor a mayor: órgano, célula, aparato, tejido.',
             sol='<p>De lo más pequeño a lo más grande.</p><p class="sol-ok">Célula → tejido → órgano → aparato.</p>'),
    ],
    test=[
        dict(q='¿Qué tienen las células vegetales y no las animales?', o=[
            ('pared celular y cloroplastos', True, 'Para la rigidez y la fotosíntesis.'),
            ('núcleo', False, 'Las dos lo tienen.'),
            ('membrana', False, 'Las dos la tienen.'),
            ('citoplasma', False, 'Las dos lo tienen.')]),
        dict(q='Las setas pertenecen al reino…', o=[
            ('de los hongos', True, 'No hacen fotosíntesis.'),
            ('de las plantas', False, 'No son plantas.'),
            ('animal', False, 'No.'),
            ('de las bacterias', False, 'No.')]),
        dict(q='¿Cuál NO es una función vital?', o=[
            ('la fotografía', True, 'Las funciones vitales son nutrición, relación y reproducción.'),
            ('la nutrición', False, 'Sí lo es.'),
            ('la relación', False, 'Sí lo es.'),
            ('la reproducción', False, 'Sí lo es.')]),
        dict(q='Un ser formado por una sola célula es…', o=[
            ('unicelular', True, 'Uni = uno.'),
            ('pluricelular', False, 'Tiene muchas.'),
            ('inerte', False, 'Inerte es lo que no está vivo.'),
            ('vertebrado', False, 'No.')]),
    ],
    trucos=['Vegetal = verde = cloroplastos.', 'Recuerda NRR: nutrición, relación, reproducción.'],
    errores=['Pensar que los hongos son plantas.', 'Creer que todas las bacterias son malas.', 'Confundir órgano y aparato.'],
    videos=[('aoj9oTvVJ8o', 'La célula: tipos, estructura, funciones y partes', 'Smile and Learn - Español')],
    mas=r'''<p>Mira con una lupa una hoja, un trozo de corcho o una gota de agua de charca. En ESO observarás células al microscopio y estudiarás los grupos de seres vivos con detalle.</p>''',
)
