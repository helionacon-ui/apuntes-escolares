from svgs import *
from ._fig import tabla


def figs():
    rows = [('Australopithecus', '4 millones · bípedo, África', MU), ('Homo habilis', 'unos 2,4 millones · primeros útiles de piedra', C3), ('Homo erectus', '1,9 millones · fuego, sale de África', C2),
            ('Neandertal', 'entierros y adornos (Cueva de los Aviones)', C4), ('Homo sapiens', 'unos 300 000 años · arte, todo el planeta', AC)]
    f1 = tabla(rows, x2=150, size=13, label='La evolución humana')
    rows2 = [('Economía', 'caza, pesca y recolección', AC), ('Vida', 'nómadas, en grupos pequeños', C2), ('Útiles', 'piedra tallada, hueso, madera', C3), ('Vivienda', 'cuevas, abrigos y cabañas', C4),
             ('Arte', 'pinturas en cuevas (Altamira) y figuras', C5), ('En la Región', 'Sima de las Palomas, Cueva de los Aviones', C6)]
    f2 = tabla(rows2, x2=115, size=13, label='El Paleolítico')
    return [('Hominización', f1, 'Las fechas son aproximadas y cambian con los nuevos hallazgos.'),
            ('Vivir en el Paleolítico', f2, 'Es el periodo más largo de la historia humana.')]


T = dict(
    n=6, id='paleolitico', titulo='La Prehistoria: el Paleolítico', bloque='Sociedades y territorios: Prehistoria', saberes=['B1', 'A1'],
    objetivo='Situar la Prehistoria en el tiempo, explicar el proceso de hominización, describir la forma de vida, los útiles y el arte del Paleolítico y conocer yacimientos de la Región de Murcia.',
    flash=[
        'Prehistoria: desde los primeros humanos hasta la escritura.',
        'Etapas: Paleolítico, Neolítico y Edad de los Metales.',
        'Hominización: bipedismo, cerebro mayor, herramientas, fuego, lenguaje.',
        'Paleolítico: nómadas cazadores-recolectores; piedra tallada.',
        'Arte rupestre: Altamira; en la Región, neandertales en Cartagena y Torre Pacheco.',
    ],
    cero=[
        'La Prehistoria se conoce por los restos que dejaron, no por textos.',
        'Los arqueólogos excavan y datan esos restos.',
        'Somos la única especie humana que queda.',
    ],
    fondo=[
        ('Hominización', r'''<p>La <b>hominización</b> es la evolución que llevó hasta el ser humano actual: caminar erguido (<b>bipedismo</b>), manos que agarran con precisión, cerebro cada vez mayor, fabricación de <b>herramientas</b>, dominio del <b>fuego</b> y <b>lenguaje</b>. Comenzó en África. En Atapuerca (Burgos) se han encontrado algunos de los restos humanos más antiguos de Europa.</p>'''),
        ('La vida en el Paleolítico', r'''<p>Desde hace unos 2,5 millones de años hasta hace unos 10 000. Los grupos eran <b>nómadas</b>: se desplazaban siguiendo a los animales. Vivían de la <b>caza</b>, la <b>pesca</b> y la <b>recolección</b>. Fabricaban útiles de <b>piedra tallada</b> (bifaces, raspadores, puntas) y de hueso. Se refugiaban en cuevas y cabañas y se vestían con pieles.</p>'''),
        ('Arte y yacimientos', r'''<p>El <b>arte rupestre</b> paleolítico (Altamira, Lascaux) representa sobre todo animales, con colores rojos y negros. En la Región de Murcia destacan la <b>Sima de las Palomas</b> del Cabezo Gordo (Torre Pacheco), con restos de neandertales, y la <b>Cueva de los Aviones</b> (Cartagena), donde aparecieron conchas perforadas y pigmentos usados por neandertales hace más de 100 000 años.</p>
<div class="box trap"><b>Cuidado</b> Los humanos nunca convivieron con los dinosaurios: se extinguieron unos 66 millones de años antes.</div>'''),
    ],
    reel='gh1e-t6-paleolitico', sim=('prehistoria', 'Ordena la Prehistoria', 'Pulsa los hechos del más antiguo al más reciente.'),
    ejemplos=[
        dict(t='Fuentes', enun='¿Cómo sabemos cómo vivían si no escribían?',
             sol='<p>Fuentes materiales.</p><p class="sol-ok">Por los restos arqueológicos: huesos, herramientas, hogueras, pinturas, que se excavan y se datan.</p>'),
        dict(t='Nómadas', enun='¿Por qué eran nómadas los grupos del Paleolítico?',
             sol='<p>Economía depredadora.</p><p class="sol-ok">Porque dependían de la caza y la recolección: cuando se agotaban los recursos, se iban a otro lugar.</p>'),
        dict(t='Región', enun='¿Qué tiene de especial la Cueva de los Aviones?',
             sol='<p>Comportamiento simbólico.</p><p class="sol-ok">Allí se encontraron conchas perforadas y pigmentos que indican que los neandertales usaban adornos y pinturas.</p>'),
    ],
    test=[
        dict(q='La Prehistoria termina con…', o=[
            ('la invención de la escritura', True, 'Hacia el 3500-3000 a. C.'),
            ('el fuego', False, 'Fue en el Paleolítico.'),
            ('la agricultura', False, 'Es el Neolítico.'),
            ('los romanos', False, 'No.')]),
        dict(q='En el Paleolítico los humanos eran…', o=[
            ('nómadas cazadores-recolectores', True, 'Se desplazaban.'),
            ('agricultores sedentarios', False, 'Neolítico.'),
            ('comerciantes de metales', False, 'Edad de los Metales.'),
            ('ciudadanos de polis', False, 'Grecia.')]),
        dict(q='Los útiles del Paleolítico eran de…', o=[
            ('piedra tallada', True, 'Golpeando una piedra con otra.'),
            ('bronce', False, 'Edad de los Metales.'),
            ('hierro', False, 'No.'),
            ('plástico', False, 'No.')]),
        dict(q='¿Dónde está la Sima de las Palomas?', o=[
            ('en el Cabezo Gordo (Torre Pacheco)', True, 'Neandertales.'),
            ('en Atapuerca', False, 'Burgos.'),
            ('en Altamira', False, 'Cantabria.'),
            ('en Egipto', False, 'No.')]),
    ],
    trucos=['Paleo = antiguo; lítico = piedra.', 'Cazar, pescar, recolectar, moverse.', 'Prehistoria acaba con la escritura.'],
    errores=['Mezclar humanos y dinosaurios.', 'Pensar que los neandertales eran «brutos» sin cultura.', 'Decir que en el Paleolítico había agricultura.'],
    videos=[('GD0UlmnpJMA', 'El Paleolítico: vivir en la Edad de Piedra', 'La cuna de Halicarnaso')],
    mas=r'''<p>Con plastilina o arcilla, reproduce un útil de piedra (un bifaz) y explica para qué lo usarías. Investiga qué museos de la Región exponen piezas prehistóricas.</p>''',
)
