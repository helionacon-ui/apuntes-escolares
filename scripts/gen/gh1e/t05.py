from svgs import *
from ._fig import tabla


def figs():
    rows = [('Meseta Central', 'gran llanura elevada en el centro', AC), ('Rebordes', 'Cantábrica, Ibérico, Sierra Morena', C2), ('Cordilleras exteriores', 'Pirineos, Béticas, Costero-Catalana', C3),
            ('Depresiones', 'del Ebro y del Guadalquivir', C4), ('Islas', 'Baleares; Canarias, volcánicas', C5), ('Ríos', 'vertientes cantábrica, atlántica y mediterránea', C6)]
    f1 = tabla(rows, x2=150, size=13, label='El relieve de España')
    rows2 = [('Relieve', 'Béticas: Revolcadores (≈2 000 m), Espuña', AC), ('Costa', 'Mar Menor, La Manga, cabo de Palos, calas de Calblanque', C2), ('Río', 'Segura y afluentes (Mundo, Guadalentín); ramblas', C3),
             ('Clima', 'mediterráneo seco: poca lluvia, mucho sol', C4), ('Riesgos', 'sequía, inundaciones (DANA), terremotos', C5), ('Espacios protegidos', 'Espuña, Calblanque, Salinas', C6)]
    f2 = tabla(rows2, x2=150, size=13, label='La Región de Murcia')
    return [('España', f1, 'España es uno de los países más montañosos de Europa.'),
            ('Nuestra Región', f2, 'Paisajes muy variados en poco espacio.')]


T = dict(
    n=5, id='espana-murcia', titulo='El medio físico de España y de la Región de Murcia', bloque='Medio físico', saberes=['A5', 'A3'],
    objetivo='Describir las grandes unidades del relieve, los ríos y los climas de España, analizar el medio físico de la Región de Murcia y sus riesgos naturales, y valorar sus espacios protegidos.',
    flash=[
        'Meseta Central rodeada de montañas.',
        'Ríos: cortos y caudalosos (cantábricos), largos (atlánticos), irregulares (mediterráneos).',
        'Climas: oceánico, mediterráneo, de montaña, subtropical (Canarias).',
        'Región de Murcia: Béticas, Segura, clima semiárido.',
        'Riesgos: sequía, DANA, terremotos.',
    ],
    cero=[
        'España tiene montañas, mesetas, llanuras, islas y dos mares.',
        'El Segura es nuestro río principal.',
        'Conocer el medio ayuda a prevenir riesgos.',
    ],
    fondo=[
        ('Relieve y ríos de España', r'''<p>En el centro está la <b>Meseta Central</b>, dividida por el Sistema Central y rodeada por la Cordillera Cantábrica, el Sistema Ibérico y Sierra Morena. Fuera de ella: <b>Pirineos</b>, <b>Cordilleras Béticas</b> (donde está Sierra Nevada, con el Mulhacén, el pico más alto de la península) y las depresiones del <b>Ebro</b> y del <b>Guadalquivir</b>. Ríos de la vertiente <b>atlántica</b>: Miño, Duero, Tajo, Guadiana, Guadalquivir; <b>mediterránea</b>: Ebro, Júcar, Segura.</p>'''),
        ('Climas de España', r'''<p><b>Oceánico</b> en el norte (lluvioso y suave), <b>mediterráneo</b> en la mayor parte (con variantes continental y seco), <b>de montaña</b> en las cumbres y <b>subtropical</b> en Canarias. El sureste, con la Región de Murcia, es la zona más seca de la Europa continental.</p>'''),
        ('La Región de Murcia', r'''<p>Relieve de las <b>Cordilleras Béticas</b>: sierras del noroeste (Revolcadores, la cumbre más alta, de unos 2 000 m), Sierra Espuña, valles del Segura y del Guadalentín, y llanuras litorales como el Campo de Cartagena. Costa con el <b>Mar Menor</b>, La Manga, cabos y calas. El <b>Segura</b> nace en Jaén y desemboca en Guardamar (Alicante). Clima mediterráneo seco, con lluvias torrenciales en otoño. Riesgos: <b>sequía</b>, <b>inundaciones</b> (riadas de Santa Teresa 1879, DANA de 2019) y <b>terremotos</b> (Lorca 2011).</p>
<div class="box"><b>Si hay alerta</b> Sigue las indicaciones de Protección Civil y no cruces nunca una rambla con agua.</div>'''),
    ],
    reel='gh1e-t5-murcia', sim=('rio', 'Ríos de España', 'Elige un río: verás su vertiente, su régimen y un gráfico esquemático de su caudal a lo largo del año.'),
    ejemplos=[
        dict(t='Vertientes', enun='Clasifica por vertiente: Tajo, Segura, Nalón, Ebro.',
             sol='<p>Mar donde desembocan.</p><p class="sol-ok">Tajo: atlántica. Segura y Ebro: mediterránea. Nalón: cantábrica.</p>'),
        dict(t='Riesgo', enun='¿Por qué las ramblas pueden ser peligrosas?',
             sol='<p>Lluvias torrenciales.</p><p class="sol-ok">Porque están secas casi siempre, pero con una tormenta fuerte se llenan en minutos y arrastran todo.</p>'),
        dict(t='Localizar', enun='Nombra tres espacios naturales protegidos de la Región.',
             sol='<p>Sierras, costa, humedales.</p><p class="sol-ok">Sierra Espuña, Calblanque y las Salinas de San Pedro del Pinatar (hay más).</p>'),
    ],
    test=[
        dict(q='El río principal de la Región de Murcia es el…', o=[
            ('Segura', True, 'Vertiente mediterránea.'),
            ('Tajo', False, 'Atlántica.'),
            ('Ebro', False, 'Más al norte.'),
            ('Duero', False, 'Atlántica.')]),
        dict(q='La Región de Murcia pertenece a las…', o=[
            ('Cordilleras Béticas', True, 'Sureste.'),
            ('Pirineos', False, 'Norte.'),
            ('Cordillera Cantábrica', False, 'Norte.'),
            ('Islas Canarias', False, 'No.')]),
        dict(q='El clima del norte de España es…', o=[
            ('oceánico', True, 'Lluvioso.'),
            ('desértico', False, 'No.'),
            ('ecuatorial', False, 'No.'),
            ('polar', False, 'No.')]),
        dict(q='¿Qué riesgo afectó gravemente a Lorca en 2011?', o=[
            ('un terremoto', True, 'Mayo de 2011.'),
            ('un volcán', False, 'No.'),
            ('un tsunami', False, 'No.'),
            ('un huracán', False, 'No.')]),
    ],
    trucos=['Meseta en el centro, montañas alrededor.', 'Segura: nace en Jaén, muere en Alicante.', 'Rambla con agua: nunca cruzar.'],
    errores=['Situar el Segura en la vertiente atlántica.', 'Pensar que en la Región no hay montañas altas.', 'Confundir Béticas y Pirineos.'],
    videos=[('c_EH_xcFeKU', 'Mapa físico de España (1.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Busca en un mapa el recorrido completo del Segura y anota los municipios de la Región por los que pasa.</p>''',
)
