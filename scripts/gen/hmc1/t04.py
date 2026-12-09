from svgs import *
from ._fig import tabla


def figs():
    rows = [('Inicio', 'Gran Bretaña, h. 1760-1780', AC), ('Energía', 'carbón y máquina de vapor (Watt)', C2), ('Sectores', 'textil algodonero, siderurgia', C3),
            ('Transporte', 'ferrocarril (1830) y barco de vapor', C4), ('Sociedad', 'burguesía y proletariado', C5)]
    f1 = tabla(rows, x2=120, size=13, label='Primera Revolución industrial')
    rows = [('Inicio', 'desde h. 1870', AC), ('Energía', 'electricidad y petróleo', C2), ('Sectores', 'química, acero, automóvil', C3),
            ('Empresa', 'grandes empresas, trust, cártel', C4), ('Producción', 'en cadena (Ford, 1913)', C6)]
    f2 = tabla(rows, x2=120, size=13, label='Segunda Revolución industrial')
    return [('1.ª Revolución', f1, 'Carbón, hierro y vapor transformaron la economía británica.'),
            ('2.ª Revolución', f2, 'Electricidad y petróleo; Alemania y EE. UU. toman el relevo.')]


T = dict(
    n=4, id='industrializacion', titulo='La Revolución industrial', bloque='Sociedades en el tiempo', saberes=['A3'],
    objetivo='Explicar las causas, sectores e innovaciones de la primera y la segunda Revolución industrial, y sus consecuencias económicas, sociales y ambientales.',
    flash=[
        'Empieza en Gran Bretaña a finales del siglo XVIII.',
        'Causas: revolución agraria, aumento de población, capitales, comercio, carbón.',
        'Máquina de vapor de Watt; ferrocarril Liverpool-Mánchester (1830).',
        'Segunda Revolución industrial (desde h. 1870): electricidad, petróleo, química.',
        'Consecuencias: urbanización, capitalismo, contaminación, nueva sociedad de clases.',
    ],
    cero=[
        'Antes, casi todo se hacía a mano y con energía humana, animal o del agua.',
        'Las máquinas y las fábricas cambiaron el trabajo y las ciudades.',
        'En la Sierra Minera de Cartagena-La Unión se extraían plomo y plata para la industria.',
    ],
    fondo=[
        ('Causas', r'''<p>Gran Bretaña reunía condiciones: una <b>revolución agraria</b> (cercamientos, rotación de cultivos) que producía más alimentos y liberaba mano de obra; <b>crecimiento demográfico</b>; capitales del comercio colonial; abundante <b>carbón</b> y hierro; un mercado amplio y un sistema político liberal.</p>'''),
        ('Sectores e inventos', r'''<p>El <b>textil algodonero</b> fue el primer sector mecanizado (lanzadera volante, máquinas de hilar). La <b>máquina de vapor</b> mejorada por James Watt movió fábricas, locomotoras y barcos. La <b>siderurgia</b> creció con el carbón de coque. El <b>ferrocarril</b> (Stephenson; línea Liverpool-Mánchester, 1830) abarató el transporte y unió mercados.</p>'''),
        ('La segunda Revolución industrial', r'''<p>Desde 1870, nuevas fuentes de energía (<b>electricidad</b>, <b>petróleo</b>), nuevas industrias (química, acero, automóvil) y nuevos países líderes (<b>Alemania</b>, <b>EE. UU.</b>, Japón). Las empresas se concentraron (trust, cártel, holding) y se organizó el trabajo en cadena (Taylor, Ford). Es el capitalismo financiero.</p>'''),
        ('Consecuencias', r'''<p>Éxodo rural y crecimiento de ciudades insalubres; jornadas de 14 horas, trabajo infantil; aparición del <b>proletariado</b> y de la <b>burguesía</b> industrial; liberalismo económico (Adam Smith); y los primeros grandes impactos ambientales (contaminación del aire y de los ríos). En la Sierra Minera, los residuos mineros siguen afectando al entorno y a la bahía de Portmán.</p>
<div class="box trap"><b>Cuidado</b> La Revolución industrial no fue un hecho rápido, sino un proceso de décadas que se extendió a ritmos distintos.</div>'''),
    ],
    reel='hm1-t4-industria', sim=('industria', 'Primera o segunda', 'Clasifica inventos, energías y países en la primera o la segunda Revolución industrial.'),
    ejemplos=[
        dict(t='Causas', enun='¿Por qué la revolución agraria fue necesaria para la industrial?',
             sol=r'''<p class="sol-ok">Produjo más alimentos para una población creciente y liberó campesinos que fueron a trabajar a las fábricas.</p>'''),
        dict(t='Ferrocarril', enun='Explica dos efectos del ferrocarril.',
             sol=r'''<p class="sol-ok">Abarató y aceleró el transporte (mercado nacional) y estimuló la siderurgia y la minería del carbón.</p>'''),
        dict(t='Murcia', enun='¿Qué relación tiene la Sierra Minera de Cartagena-La Unión con la industrialización?',
             sol=r'''<p>En el siglo XIX vivió un auge del plomo y la plata, con inmigración y crecimiento de La Unión; dejó un patrimonio minero y problemas ambientales.</p><p class="sol-ok">Abasteció de metales a la industria europea.</p>'''),
    ],
    test=[
        dict(q='La Revolución industrial empezó en…', o=[('Gran Bretaña', True, 'Finales del XVIII.'), ('Alemania', False, 'Más tarde.'), ('Francia', False, 'Más tarde.'), ('EE. UU.', False, 'Más tarde.')]),
        dict(q='La energía clave de la primera Revolución industrial fue…', o=[('el vapor con carbón', True, 'Watt.'), ('la electricidad', False, 'Segunda.'), ('el petróleo', False, 'Segunda.'), ('la nuclear', False, 'No.')]),
        dict(q='La producción en cadena se asocia a…', o=[('Ford', True, 'Modelo T.'), ('Watt', False, 'Vapor.'), ('Stephenson', False, 'Ferrocarril.'), ('Adam Smith', False, 'Economista.')]),
        dict(q='El primer sector mecanizado fue…', o=[('el textil algodonero', True, 'Máquinas de hilar y tejer.'), ('el automóvil', False, 'Segunda.'), ('la química', False, 'Segunda.'), ('la electricidad', False, 'No.')]),
    ],
    trucos=['1.ª: carbón, vapor, Gran Bretaña. 2.ª: electricidad, petróleo, Alemania y EE. UU.', 'Causas: agraria + población + capital + carbón.', 'Consecuencias en tres planos: economía, sociedad, ambiente.'],
    errores=['Confundir las dos revoluciones industriales.', 'Olvidar las consecuencias ambientales.', 'Pensar que todos los países se industrializaron a la vez.'],
    videos=[('A1lacXFaKow','La Revolución industrial: resumen','A toda leche')],
    mas=r'''<p>Visita (en persona o en línea) el Parque Minero de La Unión y la mina Agrupa Vicenta. ¿Qué te cuenta de la vida de los mineros?</p>''',
)
