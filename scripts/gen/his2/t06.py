from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1833, 'regencia M.ª Cristina · 1.ª guerra carlista', C3, 0), (1837, 'Constitución progresista', AC, 1), (1845, 'Constitución moderada', C4, 2), (1855, 'desamortización Madoz', C6, 3),
              (1868, 'La Gloriosa', C5, 0), (1869, 'Constitución democrática', AC, 1), (1873, 'I República · Cantón', C5, 2), (1874, 'Sagunto', MU, 3)], 1830, 1877,
             label='Línea de tiempo de la construcción del Estado liberal 1833-1874')
    rows = [('Moderados', 'soberanía compartida · sufragio muy restringido · orden', C4), ('Progresistas', 'soberanía nacional · sufragio más amplio · milicia', AC),
            ('Unión Liberal', 'centro (O’Donnell)', C3), ('Demócratas', 'sufragio universal masculino · derechos', C6), ('Republicanos', 'república, a menudo federal', C5),
            ('Carlistas', 'absolutismo, fueros, «Dios, Patria, Rey»', MU)]
    f2 = tabla(rows, x2=120, size=11.5, label='Fuerzas políticas del reinado de Isabel II y el Sexenio')
    return [('Cuarenta años de liberalismo', f1, 'De la regencia de María Cristina al fin de la I República.'),
            ('Las fuerzas políticas', f2, 'De derecha a izquierda del liberalismo, y fuera de él los carlistas.')]


T = dict(
    n=6, id='liberal', titulo='La construcción del Estado liberal (1833-1874)', bloque='Siglo XIX', saberes=['A5', 'A7', 'C1'],
    objetivo='Explicar el carlismo, el reinado de Isabel II (moderados y progresistas, desamortizaciones, constituciones de 1837 y 1845) y el Sexenio Democrático (1868-1874), con la Constitución de 1869 y la I República.',
    flash=[
        'Carlismo: absolutismo, fueros y catolicismo tradicional. Tres guerras (1833-1840, 1846-1849, 1872-1876).',
        'Constitución de 1837 (progresista) y de 1845 (moderada: soberanía compartida, sufragio censitario muy restringido).',
        'Desamortizaciones: Mendizábal (1836, bienes de la Iglesia) y Madoz (1855, también bienes municipales).',
        'La Gloriosa (1868) → Constitución de 1869: sufragio universal masculino, libertad de cultos, monarquía democrática.',
        'Amadeo I (1871-1873), I República (1873-1874): federalismo, cantonalismo (Cartagena), golpe de Pavía.',
    ],
    cero=[
        'Tras la muerte de Fernando VII, España se convirtió en un Estado liberal: con constitución, parlamento y elecciones. Pero solo votaba una minoría rica.',
        'Los liberales se dividieron en moderados (más orden, poder para la Corona) y progresistas (más libertad). Para gobernar, a menudo recurrieron a los militares: los pronunciamientos.',
        'En 1868 una revolución echó a Isabel II e intentó una democracia. Seis años después, tras un rey extranjero y una república, volvieron los Borbones.',
    ],
    fondo=[
        ('Carlismo y regencias', r'''<p>Don Carlos, hermano de Fernando VII, no aceptó a Isabel. Sus partidarios defendían el absolutismo, los <b>fueros</b> y la Iglesia tradicional, con apoyo en zonas rurales del País Vasco, Navarra, Cataluña y el Maestrazgo. La <b>primera guerra carlista</b> (1833-1840) terminó con el Convenio de Vergara (1839). Durante la regencia de María Cristina se aprobó la desamortización de <b>Mendizábal</b> (1836), que vendió bienes de la Iglesia para pagar la deuda y la guerra, y la <b>Constitución de 1837</b>, progresista.</p>'''),
        ('El reinado de Isabel II (1843-1868)', r'''<p>Durante la <b>Década Moderada</b> (1844-1854, Narváez) se aprobó la <b>Constitución de 1845</b> (soberanía compartida rey-Cortes, sufragio censitario muy restringido), se creó la Guardia Civil y se firmó el Concordato de 1851. Con el <b>Bienio Progresista</b> (1854-1856) llegaron la desamortización de <b>Madoz</b> (1855) y la Ley de Ferrocarriles. Después gobernaron la <b>Unión Liberal</b> de O'Donnell y los moderados. El exclusivismo moderado, los escándalos y la crisis económica de 1866 llevaron a progresistas, demócratas y unionistas a unirse (Pacto de Ostende).</p>'''),
        ('El Sexenio Democrático (1868-1874)', r'''<p>La <b>revolución de 1868</b> («La Gloriosa», Prim, Serrano, Topete) expulsó a Isabel II. La <b>Constitución de 1869</b> fue la primera democrática: soberanía nacional, sufragio universal masculino, amplios derechos (reunión, asociación) y <b>libertad de cultos</b>, con monarquía. El rey elegido, <b>Amadeo de Saboya</b>, perdió su principal apoyo cuando Prim fue asesinado y abdicó en 1873. La <b>I República</b> (febrero de 1873) tuvo cuatro presidentes en once meses (Figueras, Pi y Margall, Salmerón, Castelar), la tercera guerra carlista, la guerra de Cuba y el <b>cantonalismo</b>: el <b>Cantón de Cartagena</b> resistió de julio de 1873 a enero de 1874. El golpe de <b>Pavía</b> (enero de 1874) y el pronunciamiento de Martínez Campos en Sagunto (diciembre) trajeron la Restauración.</p>
<div class="box trap"><b>Cuidado</b> La I República no tuvo una constitución en vigor: el proyecto federal de 1873 nunca se aprobó.</div>'''),
    ],
    reel='h-t6-liberal', sim=('constituciones', 'Comparador de constituciones', 'Elige dos constituciones (de 1812 a 1978) y un aspecto: soberanía, sufragio, Cortes, religión o derechos. El simulador las compara en paralelo.'),
    ejemplos=[
        dict(t='Fuente', enun=r'''<blockquote class="texto"><p>«Art. 32. La soberanía reside esencialmente en la Nación, de la cual emanan todos los poderes.»</p><p class="muted">Constitución de la Monarquía española, 1869.</p></blockquote><p>Clasifica el texto y explica su contexto.</p>''',
             sol=r'''<p>Fuente primaria, jurídico-política, de carácter público: un artículo de la Constitución de 1869, aprobada por las Cortes constituyentes elegidas por sufragio universal masculino tras la revolución de 1868. Proclama la <b>soberanía nacional</b>, frente a la soberanía compartida de 1845. Se sitúa en el Sexenio Democrático: fue la constitución más democrática del siglo XIX, con amplios derechos y libertad de cultos, y estableció una monarquía parlamentaria que ocupó Amadeo I.</p>'''),
        dict(t='Comparación', enun=r'''<p>Compara la Constitución de 1845 con la de 1869.</p>''',
             sol=r'''<p>1845 (moderada): soberanía <b>compartida</b> entre el rey y las Cortes, sufragio censitario muy restringido, Senado designado por la Corona, Estado confesional católico y derechos limitados por leyes. 1869 (democrática): soberanía <b>nacional</b>, sufragio universal masculino, amplia declaración de derechos, Senado electivo y <b>libertad de cultos</b>.</p>'''),
        dict(t='Región de Murcia', enun=r'''<p>Explica el Cantón de Cartagena.</p>''',
             sol=r'''<p>En julio de 1873, durante la I República, los republicanos federales intransigentes proclamaron cantones independientes para construir la federación «desde abajo». El de Cartagena, apoyado por la flota y el Arsenal, fue el más duradero: llegó a acuñar moneda y enviar barcos por la costa. Resistió un largo asedio del ejército del Gobierno y se rindió en enero de 1874. Mostró la división de los republicanos y contribuyó al descrédito de la República.</p>'''),
    ],
    test=[
        dict(q='La desamortización de Mendizábal (1836) vendió sobre todo…', o=[
            ('Bienes del clero regular', True, 'Para pagar deuda y guerra carlista.'),
            ('Bienes municipales', False, 'Eso lo añadió Madoz (1855).'),
            ('Tierras de la Corona en América', False, 'No.'),
            ('Fábricas', False, 'No.')]),
        dict(q='La Constitución de 1845 establecía…', o=[
            ('Soberanía compartida rey-Cortes', True, 'Modelo moderado.'),
            ('Sufragio universal masculino', False, 'Eso es 1869.'),
            ('Libertad de cultos', False, 'Eso es 1869.'),
            ('República federal', False, 'No.')]),
        dict(q='El Cantón de Cartagena se rindió en…', o=[
            ('Enero de 1874', True, 'Tras meses de asedio.'),
            ('1868', False, 'Fue la Gloriosa.'),
            ('1898', False, 'No.'),
            ('1931', False, 'No.')]),
        dict(q='¿Quién fue rey entre 1871 y 1873?', o=[
            ('Amadeo I de Saboya', True, 'Monarquía democrática.'),
            ('Alfonso XII', False, 'Reinó desde 1875.'),
            ('Carlos VII', False, 'Pretendiente carlista.'),
            ('Fernando VII', False, 'Murió en 1833.')]),
    ],
    trucos=['Constituciones: 1837 progresista, 1845 moderada, 1869 democrática.', 'Desamortización: Mendizábal = Iglesia; Madoz = Iglesia + ayuntamientos.', 'Sexenio en cuatro etapas: revolución, Amadeo, República, Serrano.'],
    errores=['Decir que con Isabel II votaba todo el mundo.', 'Pensar que la I República fue un periodo estable.', 'Confundir la Gloriosa (1868) con la Revolución de 1820.'],
    videos=[('hnoVMhoe1xY', 'La construcción del Estado liberal (1833-1868)', 'La cuna de Halicarnaso'), ('ovl4fLWfqI0', 'El Sexenio Democrático (1868-1874)', 'La cuna de Halicarnaso')],
    mas=r'''<p>El Arsenal y las baterías de costa de Cartagena fueron escenario del asedio del Cantón. El <a href="https://www.congreso.es/" rel="noopener" target="_blank">Congreso de los Diputados</a> publica en su web los textos de todas las constituciones históricas.</p>''',
)
