from svgs import *
from ._fig import tabla


def figs():
    rows = [('Neolítico', 'hace 10 000 años, Oriente Próximo', AC), ('Economía', 'agricultura y ganadería: producen su alimento', C2), ('Vida', 'sedentarios, en poblados', C3), ('Útiles', 'piedra pulida, cerámica, tejidos', C4),
            ('Arte', 'levantino: Cañaica del Calar, Monte Arabí', C5), ('Megalitos', 'dólmenes, menhires', C6)]
    f1 = tabla(rows, x2=115, size=13, label='La revolución neolítica')
    rows2 = [('Cobre', 'h. 3000 a. C. en la península', C4), ('Bronce', 'cobre + estaño, más duro', C2), ('Hierro', 'desde el I milenio a. C.', MU), ('Cambios', 'comercio, artesanos, desigualdad, guerreros', C3),
             ('El Argar', 'Bronce: La Bastida, La Almoloya', AC)]
    f2 = tabla(rows2, x2=95, size=13, label='La Edad de los Metales')
    return [('El Neolítico', f1, 'Producir alimentos cambió para siempre la forma de vivir.'),
            ('Los metales', f2, 'El Argar es una de las culturas más importantes de la Edad del Bronce en Europa.')]


T = dict(
    n=7, id='neolitico-metales', titulo='El Neolítico y la Edad de los Metales', bloque='Sociedades y territorios: Prehistoria', saberes=['B1', 'C1'],
    objetivo='Explicar la revolución neolítica y sus consecuencias, describir la Edad de los Metales y su sociedad, y valorar el patrimonio prehistórico de la Región de Murcia (arte levantino y cultura de El Argar).',
    flash=[
        'Neolítico: agricultura, ganadería, sedentarismo.',
        'Piedra pulida, cerámica y tejidos.',
        'Edad de los Metales: cobre, bronce, hierro.',
        'Aparecen el comercio, los artesanos y las desigualdades.',
        'El Argar: Bronce en el sureste (La Bastida, La Almoloya).',
    ],
    cero=[
        'Sembrar y criar animales permitió quedarse a vivir en un sitio.',
        'Con más comida, creció la población.',
        'Los metales trajeron armas, comercio y jefes.',
    ],
    fondo=[
        ('La revolución neolítica', r'''<p>Hace unos 10 000 años, en <b>Oriente Próximo</b>, algunos grupos empezaron a cultivar cereales (trigo, cebada) y a domesticar animales (ovejas, cabras). Al <b>producir</b> su alimento se hicieron <b>sedentarios</b> y construyeron <b>poblados</b>. Aparecieron la <b>piedra pulida</b>, la <b>cerámica</b> para almacenar y el <b>tejido</b>. El Neolítico llegó a la península hacia el VI milenio a. C.</p>'''),
        ('Arte y megalitos', r'''<p>El <b>arte rupestre levantino</b> pinta escenas con figuras humanas (caza, danza, recolección) en abrigos al aire libre; en la Región hay conjuntos en Moratalla (Cañaica del Calar, Fuente del Sabuco) y en el Monte Arabí de Yecla, incluidos en el Patrimonio Mundial de la UNESCO. Los <b>megalitos</b> (dólmenes, menhires) son grandes monumentos de piedra, muchos funerarios.</p>'''),
        ('La Edad de los Metales', r'''<p>Se empezó a trabajar el <b>cobre</b>, después el <b>bronce</b> (cobre y estaño) y por último el <b>hierro</b>. Aumentó el <b>comercio</b>, aparecieron <b>artesanos</b> especializados y una sociedad con <b>desigualdades</b> (jefes, guerreros). En el sureste se desarrolló la cultura de <b>El Argar</b> (hacia 2200-1550 a. C.): poblados fortificados en cerros, como <b>La Bastida</b> de Totana, y enterramientos bajo las casas con ajuares de metal.</p>
<div class="box trap"><b>Cuidado</b> Los yacimientos están protegidos: no se puede excavar ni llevarse objetos; si encuentras algo, avisa al ayuntamiento.</div>'''),
    ],
    reel='gh1e-t7-neolitico', sim=('yacimientos', 'Yacimientos de la Región', 'Elige un yacimiento: verás su época, dónde está y por qué es importante.'),
    ejemplos=[
        dict(t='Consecuencias', enun='Di tres consecuencias de la agricultura.',
             sol='<p>Piensa en la vida diaria.</p><p class="sol-ok">Sedentarismo y poblados; aumento de la población; aparición de la cerámica para guardar alimentos (también trabajo especializado).</p>'),
        dict(t='Bronce', enun='¿Por qué el bronce fue un avance?',
             sol='<p>Aleación más dura.</p><p class="sol-ok">Porque, al mezclar cobre y estaño, se obtienen herramientas y armas más duras y resistentes.</p>'),
        dict(t='Arte', enun='Diferencia entre arte paleolítico y levantino.',
             sol='<p>Temas y lugar.</p><p class="sol-ok">El paleolítico pinta sobre todo animales en el interior de cuevas; el levantino, escenas con personas en abrigos al aire libre.</p>'),
    ],
    test=[
        dict(q='La principal novedad del Neolítico fue…', o=[
            ('la agricultura y la ganadería', True, 'Producir alimentos.'),
            ('el fuego', False, 'Paleolítico.'),
            ('la escritura', False, 'Fin de la Prehistoria.'),
            ('el hierro', False, 'Edad de los Metales.')]),
        dict(q='El bronce es una mezcla de…', o=[
            ('cobre y estaño', True, 'Aleación.'),
            ('hierro y carbón', False, 'Eso es acero.'),
            ('oro y plata', False, 'No.'),
            ('piedra y arcilla', False, 'No.')]),
        dict(q='La Bastida de Totana pertenece a la cultura…', o=[
            ('de El Argar', True, 'Edad del Bronce.'),
            ('romana', False, 'No.'),
            ('griega', False, 'No.'),
            ('egipcia', False, 'No.')]),
        dict(q='Un dolmen es…', o=[
            ('un monumento megalítico funerario', True, 'Grandes piedras.'),
            ('una vasija', False, 'No.'),
            ('una pintura', False, 'No.'),
            ('un arma', False, 'No.')]),
    ],
    trucos=['Neo = nuevo: piedra pulida y agricultura.', 'Cobre → bronce → hierro.', 'Argar = Bronce del sureste.'],
    errores=['Pensar que la agricultura nació en Europa.', 'Confundir piedra tallada y pulida.', 'Creer que todos los megalitos son tumbas.'],
    videos=[('QIr5CLMI4mk', 'El Neolítico (1.º ESO)', 'historia en comentarios')],
    mas=r'''<p>Busca información sobre La Bastida de Totana y dibuja cómo crees que era un día en el poblado: casas, murallas y oficios.</p>''',
)
