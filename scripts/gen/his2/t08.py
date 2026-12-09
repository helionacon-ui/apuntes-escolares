from svgs import *
from ._fig import tabla, eje


def figs():
    b = ''
    zonas = [('Cataluña', 'textil algodonero', AC, 270, 40), ('País Vasco', 'siderurgia y navieras', C4, 170, 28), ('Asturias', 'carbón', MU, 90, 26),
             ('Andalucía (Huelva, Linares)', 'cobre y plomo', C3, 110, 190), ('Sierra de Cartagena-La Unión', 'plomo, plata y cinc', C5, 260, 175), ('Madrid', 'capital, banca y servicios', C6, 175, 110)]
    b += f'<path d="M40,40 L120,22 L230,30 L300,24 L360,60 L330,120 L300,170 L250,205 L150,215 L80,200 L60,150 L30,120 Z" fill="{LN}" opacity=".35" stroke="{MU}" stroke-width="1"/>'
    for n, s, c, x, y in zonas:
        b += f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>'
    leyenda = ''
    for k, (n, s, c, x, y) in enumerate(zonas):
        leyenda += f'<circle cx="380" cy="{18 + k * 34}" r="6" fill="{c}"/>' + txt(392, 16 + k * 34, n, c, 11, 'start', True) + txt(392, 30 + k * 34, s, FG, 10.5, 'start')
    f1 = svg(600, 230, b + leyenda, 'Esquema de los principales focos económicos de la España del siglo XIX')
    rows = [('Anarquismo', 'Bakunin · sin Estado · CNT (1910)', C4), ('Socialismo', 'Marx · PSOE (1879) · UGT (1888)', AC),
            ('Dónde', 'anarquistas: Andalucía, Cataluña', MU), ('', 'socialistas: Madrid, Asturias, Vizcaya', MU), ('I Internacional', 'Fanelli llega en 1868', C6)]
    f2 = tabla(rows, x2=130, size=12.5, w=420, label='Corrientes del movimiento obrero español')
    return [('Una industrialización desigual', f1, 'Esquema no a escala. La industria se concentró en la periferia; la minería, a menudo con capital extranjero.'),
            ('El movimiento obrero', f2, 'Dos grandes corrientes, con distinta implantación territorial.')]


T = dict(
    n=8, id='economia', titulo='Economía y sociedad en los siglos XIX y XX: industria, minería y movimiento obrero', bloque='Siglo XIX y XX', saberes=['A7', 'C1'],
    objetivo='Explicar las transformaciones agrarias (desamortizaciones), la industrialización desigual, la minería, el ferrocarril, el paso de la sociedad estamental a la de clases y el nacimiento del movimiento obrero.',
    flash=[
        'Desamortizaciones: la tierra pasa a manos de quienes podían comprarla; no hubo reforma agraria.',
        'Industria en la periferia: textil catalán, siderurgia vasca, carbón asturiano.',
        'Minería con capital extranjero (Ley de Minas de 1868): Riotinto, Linares, Sierra de Cartagena-La Unión.',
        'Ferrocarril: Barcelona-Mataró (1848), Ley General de Ferrocarriles (1855), red radial desde Madrid.',
        'Movimiento obrero: anarquismo (CNT, 1910) y socialismo (PSOE 1879, UGT 1888).',
    ],
    cero=[
        'Mientras Inglaterra se llenaba de fábricas, España siguió siendo durante el siglo XIX un país sobre todo agrario y con poca industria.',
        'Hubo excepciones: Cataluña con sus fábricas textiles, el País Vasco con el hierro y los barcos, Asturias con el carbón… y las minas del sureste, como las de La Unión y Cartagena.',
        'Con la industria nacieron los obreros, que se organizaron para defender sus derechos.',
    ],
    fondo=[
        ('Agricultura y desamortización', r'''<p>Las desamortizaciones de <b>Mendizábal</b> (1836) y <b>Madoz</b> (1855) pusieron en venta tierras de la Iglesia y de los municipios. Sirvieron para obtener dinero para el Estado, pero las compraron sobre todo nobles y burgueses: se reforzó el <b>latifundismo</b> en el sur y empeoró la situación de los campesinos pobres, que perdieron el uso de los bienes comunales. La agricultura siguió poco productiva, con excepciones como la de exportación del Levante (cítricos, vino).</p>'''),
        ('Industria, minería y ferrocarril', r'''<p>La industrialización fue <b>tardía y desigual</b>. El <b>textil catalán</b> creció protegido por aranceles; la <b>siderurgia vasca</b> se desarrolló a partir del hierro exportado a Gran Bretaña. La <b>Ley de Minas de 1868</b> facilitó la entrada de capital extranjero: cobre de Riotinto, plomo de Linares, y plomo, plata y cinc en la <b>Sierra de Cartagena-La Unión</b>, que vivió un gran auge minero en la segunda mitad del siglo y atrajo a miles de trabajadores. El <b>ferrocarril</b> (Ley de 1855) se construyó con capital extranjero y una red radial con centro en Madrid. El debate entre <b>proteccionismo</b> y <b>librecambismo</b> marcó la política económica.</p>'''),
        ('Sociedad de clases y movimiento obrero', r'''<p>La sociedad estamental se convirtió en una sociedad de <b>clases</b>, basada en la riqueza: alta burguesía y nobleza, clases medias, campesinado y proletariado. Las duras condiciones de trabajo provocaron protestas (ludismo) y asociaciones obreras. En 1868 llegó Fanelli, enviado de Bakunin, y se extendió el <b>anarquismo</b>, muy fuerte en Cataluña y en el campo andaluz (CNT, 1910). El <b>socialismo</b> se organizó con Pablo Iglesias: <b>PSOE</b> (1879) y <b>UGT</b> (1888).</p>
<div class="box trap"><b>Cuidado</b> No confundas: el anarquismo rechazaba la participación política y los partidos; el socialismo creó un partido para presentarse a las elecciones.</div>'''),
    ],
    reel='h-t8-economia', sim=('focos', '¿Dónde y qué?', 'Responde preguntas rápidas sobre la economía y la sociedad del siglo XIX: qué se producía en cada región, qué hizo cada ley y qué defendía cada corriente obrera.'),
    ejemplos=[
        dict(t='Pregunta corta', enun=r'''<p>¿Qué consecuencias tuvieron las desamortizaciones?</p>''',
             sol=r'''<p>Aumentaron los ingresos del Estado y ayudaron a reducir la deuda; ampliaron la superficie cultivada; crearon una nueva clase de propietarios burgueses afines al liberalismo. Pero reforzaron la concentración de la tierra (latifundios), empobrecieron a los campesinos y a los ayuntamientos (bienes comunales) y provocaron el enfrentamiento con la Iglesia, resuelto en el Concordato de 1851. Además, se perdió parte del patrimonio artístico.</p>'''),
        dict(t='Región de Murcia', enun=r'''<p>Explica la importancia de la minería en la Sierra de Cartagena-La Unión.</p>''',
             sol=r'''<p>En la segunda mitad del siglo XIX se reactivaron las minas, explotadas ya por cartagineses y romanos. Se extraía sobre todo plomo, plata y cinc, y se fundía en Cartagena. Llegaron miles de trabajadores, muchos andaluces, y nació La Unión como municipio (1860). Fue un ejemplo de minería orientada a la exportación, con capital extranjero y nacional, duras condiciones laborales y conflictos obreros. La decadencia llegó en el siglo XX con el agotamiento de los filones y la caída de los precios.</p>'''),
        dict(t='Concepto', enun=r'''<p>Define proteccionismo.</p>''',
             sol=r'''<p>Política económica que protege la producción nacional de la competencia extranjera mediante aranceles a las importaciones. La defendían los industriales catalanes, los siderúrgicos vascos y los cerealistas castellanos (Arancel de Cánovas, 1891).</p>'''),
    ],
    test=[
        dict(q='La siderurgia del siglo XIX se concentró en…', o=[
            ('el País Vasco', True, 'Hierro de Vizcaya y altos hornos.'),
            ('Andalucía', False, 'Hubo intentos, pero fracasaron.'),
            ('Castilla', False, 'Era sobre todo cerealista.'),
            ('Canarias', False, 'No.')]),
        dict(q='La Ley de Minas de 1868…', o=[
            ('Facilitó la explotación por compañías, muchas extranjeras', True, 'Riotinto, Linares, La Unión…'),
            ('Nacionalizó las minas', False, 'Al contrario.'),
            ('Prohibió la minería', False, 'No.'),
            ('Solo afectó a Asturias', False, 'Fue general.')]),
        dict(q='El PSOE fue fundado en 1879 por…', o=[
            ('Pablo Iglesias', True, 'Y la UGT en 1888.'),
            ('Fanelli', False, 'Trajo el anarquismo.'),
            ('Cánovas', False, 'Fue el líder conservador.'),
            ('Prim', False, 'Fue el general de la Gloriosa.')]),
        dict(q='La primera línea de ferrocarril de la Península fue…', o=[
            ('Barcelona-Mataró (1848)', True, 'La de La Habana-Güines (1837) fue en Cuba.'),
            ('Madrid-Aranjuez', False, 'Fue la segunda (1851).'),
            ('Murcia-Cartagena', False, 'Llegó más tarde.'),
            ('Bilbao-Portugalete', False, 'No.')]),
    ],
    trucos=['Tres palabras: tardía, desigual, periférica.', 'Desamortización = venta, no reparto.', 'Anarquismo: sin partido; socialismo: con partido.'],
    errores=['Decir que la desamortización repartió la tierra entre los campesinos.', 'Confundir CNT (anarquista) con UGT (socialista).', 'Olvidar el papel del capital extranjero en la minería y el ferrocarril.'],
    videos=[('PZXLgGSs4uI', 'Sociedad y economía de España en el siglo XIX', 'La cuna de Halicarnaso'), ('EOECg3EJ9fY', 'El movimiento obrero y campesino en España', 'historia en comentarios')],
    mas=r'''<p>El Parque Minero de La Unión permite bajar a una mina real del siglo XIX (la mina Agrupa Vicenta) y ver cómo se trabajaba.</p>''',
)
