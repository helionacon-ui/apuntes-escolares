from svgs import *
from ._fig import eje, tabla


def figs():
    f1 = eje([(1808, 'Guerra de la Independencia', C4, 0), (1812, 'Constitución de Cádiz', AC, 1), (1814, 'Vuelta al absolutismo', MU, 2),
              (1833, 'Isabel II; guerra carlista', C2, 3), (1868, 'La Gloriosa', C5, 0), (1873, 'I República; Cantón', C4, 1), (1874.6, 'Restauración', C3, 2)],
             1805, 1878, w=560, label='España de 1808 a 1874')
    rows = [('Soberanía nacional', 'el poder reside en la nación', AC), ('División de poderes', 'Cortes, rey y tribunales', C2), ('Derechos', 'libertad de imprenta, igualdad ante la ley', C3),
            ('Sufragio', 'universal masculino indirecto', C4), ('Religión', 'católica como oficial', C5)]
    f2 = tabla(rows, x2=150, size=12.5, label='La Constitución de 1812')
    return [('Cronología', f1, 'Un siglo de cambios entre absolutismo y liberalismo.'),
            ('«La Pepa»', f2, 'Aprobada el 19 de marzo de 1812 en Cádiz, asediada por los franceses.')]


T = dict(
    n=3, id='espana-xix', titulo='España de 1808 a 1874: la construcción del Estado liberal', bloque='Sociedades y territorios', saberes=['B2', 'B7'],
    objetivo='Explicar la Guerra de la Independencia, las Cortes de Cádiz, el conflicto entre absolutismo y liberalismo, el reinado de Isabel II y el Sexenio Democrático, con el Cantón de Cartagena.',
    flash=[
        '1808: invasión napoleónica, 2 de mayo y Guerra de la Independencia.',
        '1812: Constitución de Cádiz, primera de España, liberal.',
        'Fernando VII restablece el absolutismo; guerras carlistas tras su muerte (1833).',
        'Isabel II (1833-1868): moderados y progresistas; desamortización de Mendizábal.',
        'Sexenio Democrático (1868-1874): Amadeo I, I República y Cantón de Cartagena.',
    ],
    cero=[
        'En 1808 Napoleón invadió España y el pueblo se levantó.',
        'Mientras, en Cádiz se escribió la primera Constitución.',
        'El resto del siglo fue una lucha entre quienes querían un rey absoluto y quienes querían leyes y libertades.',
    ],
    fondo=[
        ('Guerra y Cortes de Cádiz', r'''<p>En 1808 Napoleón obligó a abdicar a Carlos IV y Fernando VII y nombró rey a su hermano José. El 2 de mayo Madrid se sublevó; comenzó una guerra que duró hasta 1814, con guerrillas y sitios famosos como los de Zaragoza y Gerona. En Cádiz, las <b>Cortes</b> aprobaron la <b>Constitución de 1812</b>: soberanía nacional, división de poderes, libertad de imprenta y fin de los señoríos jurisdiccionales.</p>'''),
        ('Absolutismo y liberalismo', r'''<p>Fernando VII anuló la Constitución en 1814. Tras un breve Trienio Liberal (1820-1823), volvió el absolutismo. A su muerte (1833), los partidarios de su hermano Carlos (<b>carlistas</b>) se enfrentaron a los de su hija <b>Isabel II</b> (liberales). Durante su reinado se alternaron moderados y progresistas, y la <b>desamortización</b> de Mendizábal (1836) puso a la venta tierras de la Iglesia.</p>'''),
        ('El Sexenio y el Cantón de Cartagena', r'''<p>La revolución <b>Gloriosa</b> (1868) expulsó a Isabel II. Tras la Constitución de 1869 y el breve reinado de Amadeo de Saboya, se proclamó la <b>Primera República</b> (1873). Los republicanos federales intransigentes crearon cantones independientes; el de <b>Cartagena</b> (julio de 1873 - enero de 1874) fue el que más resistió, con la flota y el arsenal, y llegó a acuñar moneda. En 1874 el general Martínez Campos restauró a los Borbones con Alfonso XII.</p>
<div class="box trap"><b>Cuidado</b> La Constitución de 1812 establecía el sufragio universal <i>masculino</i> e indirecto, no el de las mujeres.</div>'''),
    ],
    reel='gh4-t3-espana19', sim=('espana19', 'Ordena el siglo XIX español', 'Pon en orden los grandes acontecimientos de 1808 a 1874.'),
    ejemplos=[
        dict(t='Fuente', enun='«La soberanía reside esencialmente en la Nación» (art. 3, 1812). ¿Qué cambia respecto al Antiguo Régimen?',
             sol='<p>El poder ya no pertenece al rey por derecho divino, sino al conjunto de los ciudadanos.</p><p class="sol-ok">De la soberanía real a la nacional.</p>'),
        dict(t='Carlismo', enun='¿Qué defendían los carlistas?',
             sol='<p>El absolutismo, la religión tradicional y los fueros, con Carlos María Isidro como rey: «Dios, Patria, Rey».</p><p class="sol-ok">Absolutismo y tradición.</p>'),
        dict(t='Región', enun='¿Por qué el Cantón de Cartagena resistió más que los demás?',
             sol='<p>Contaba con el arsenal, la flota y las defensas de una gran base naval.</p><p class="sol-ok">Por sus recursos militares.</p>'),
    ],
    test=[
        dict(q='La primera Constitución española es de…', o=[
            ('1812', True, 'La Pepa.'),
            ('1808', False, 'Comienzo de la guerra.'),
            ('1876', False, 'Restauración.'),
            ('1978', False, 'Es la actual.')]),
        dict(q='Las guerras carlistas enfrentaron a…', o=[
            ('absolutistas y liberales', True, 'Por la sucesión de Fernando VII.'),
            ('España y Francia', False, 'Eso fue 1808-1814.'),
            ('republicanos y monárquicos', False, 'No exactamente.'),
            ('obreros y patronos', False, 'No.')]),
        dict(q='La desamortización de Mendizábal…', o=[
            ('vendió tierras de la Iglesia', True, '1836.'),
            ('repartió tierras gratis a los campesinos', False, 'Se subastaron.'),
            ('nacionalizó la industria', False, 'No.'),
            ('creó el ferrocarril', False, 'No.')]),
        dict(q='El Cantón de Cartagena se produjo durante…', o=[
            ('la Primera República', True, '1873-1874.'),
            ('la Guerra de la Independencia', False, 'No.'),
            ('el reinado de Isabel II', False, 'No.'),
            ('la Restauración', False, 'La Restauración lo siguió.')]),
    ],
    trucos=['Divide el siglo en: guerra, Fernando VII, Isabel II, Sexenio.', 'Asocia cada constitución con su año.', 'Haz un eje cronológico en tu cuaderno.'],
    errores=['Pensar que la Constitución de 1812 estuvo siempre vigente.', 'Confundir carlistas con liberales.', 'Situar la República antes de la Gloriosa.'],
    videos=[('O74lqDTVRBc', 'Las Cortes de Cádiz y la Constitución de 1812', 'La cuna de Halicarnaso'), ('ovl4fLWfqI0', 'El Sexenio Democrático (1868-1874)', 'La cuna de Halicarnaso')],
    mas=r'''<p>Busca en el Museo Histórico Militar o en la hemeroteca digital de la Región noticias sobre el Cantón de Cartagena: ¿qué cuentan los periódicos de 1873?</p>''',
)
