from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Gases', ['CO₂, metano'], C5), ('Efecto', ['invernadero', 'reforzado'], C4), ('Calentamiento', ['global'], AC), ('Impactos', ['sequías, DANA', 'subida del mar'], C2)],
               label='Del gas al impacto', bw=104)
    rows = [('Antropocentrismo fuerte', 'la naturaleza vale solo por lo útil para nosotros', C4), ('Responsabilidad', 'cuidar el planeta para las generaciones futuras (Hans Jonas)', C2),
            ('Biocentrismo', 'todo ser vivo tiene valor', C6), ('Ecocentrismo', 'valen también los ecosistemas: el Mar Menor', C3),
            ('Justicia climática', 'quien menos contamina sufre más los efectos', C5), ('Acuerdo de París (2015)', 'limitar el calentamiento muy por debajo de 2 °C', AC)]
    f2 = tabla(rows, x2=195, size=12, label='Ética ambiental')
    return [('Emergencia climática', f1, 'El consenso científico atribuye el calentamiento actual a la actividad humana.'),
            ('Por qué cuidar la naturaleza', f2, 'En 2022 el Mar Menor fue reconocido por ley como sujeto de derechos, algo pionero en Europa.')]


T = dict(
    n=11, id='etica-ambiental', titulo='Ética ambiental y emergencia climática', bloque='Sostenibilidad y ética ambiental', saberes=['C1'],
    objetivo='Explicar las causas y consecuencias del cambio climático, comparar distintas posturas éticas sobre la naturaleza, valorar la responsabilidad con las generaciones futuras y analizar casos cercanos como el Mar Menor.',
    flash=[
        'Cambio climático: calentamiento global por gases de efecto invernadero de origen humano.',
        'Impactos en la Región: sequías, olas de calor, DANA, subida del nivel del mar.',
        'Ética de la responsabilidad: actuar pensando en las generaciones futuras.',
        'Ley 19/2022: el Mar Menor, sujeto de derechos.',
        'Mitigación (reducir emisiones) y adaptación (prepararse).',
    ],
    cero=[
        'El planeta no es solo nuestro: también es de quienes vendrán.',
        'Las decisiones de hoy cambian el clima de mañana.',
        'La laguna del Mar Menor nos recuerda lo frágil que es un ecosistema.',
    ],
    fondo=[
        ('El cambio climático', r'''<p>Desde la Revolución industrial, la quema de combustibles fósiles ha aumentado el CO₂ en la atmósfera y reforzado el <b>efecto invernadero</b>. La temperatura media global ya ha subido más de 1 °C. En el Mediterráneo y en la Región de Murcia se notan más <b>olas de calor</b>, sequías más largas, lluvias torrenciales (<b>DANA</b>) y un mar más caliente. El <b>Acuerdo de París</b> (2015) compromete a casi todos los países a reducir emisiones.</p>'''),
        ('Posturas éticas', r'''<p>Para el <b>antropocentrismo fuerte</b>, la naturaleza solo vale por lo que nos aporta. El <b>biocentrismo</b> reconoce valor a todo ser vivo y el <b>ecocentrismo</b>, a los ecosistemas completos. El filósofo Hans Jonas propuso una <b>ética de la responsabilidad</b>: actuar de modo que nuestras acciones permitan una vida humana auténtica en el futuro. La <b>justicia climática</b> recuerda que quienes menos contaminan (países pobres, generaciones futuras) sufren más los efectos.</p>'''),
        ('El caso del Mar Menor', r'''<p>El exceso de nutrientes (nitratos de la agricultura intensiva, aguas residuales) y la presión urbanística provocaron episodios de <b>eutrofización</b> y la muerte masiva de peces en 2019 y 2021. Una iniciativa legislativa popular, con más de 600 000 firmas, logró la <b>Ley 19/2022</b>, que reconoce a la laguna personalidad jurídica: es el primer ecosistema de Europa con derechos propios. Es un ejemplo de participación ciudadana y de ética ambiental.</p>
<div class="box trap"><b>Cuidado</b> Que haga frío un día no desmiente el cambio climático: el clima son promedios de muchos años.</div>'''),
    ],
    reel='val3-t11-clima', sim=('huella', 'Tu huella de carbono', 'Ajusta tus hábitos de transporte, alimentación y energía y estima tus emisiones anuales de CO₂.'),
    ejemplos=[
        dict(t='Posturas', enun='«Hay que proteger el Mar Menor porque atrae turismo.» ¿Qué postura ética expresa?',
             sol='<p>¿Por qué se valora la laguna?</p><p class="sol-ok">Antropocentrismo: lo valora por su utilidad para las personas. Un ecocentrista diría que tiene valor en sí mismo.</p>'),
        dict(t='Mitigar y adaptar', enun='Clasifica: plantar sombra en los patios, instalar placas solares, ir en bici.',
             sol='<p>Reducir emisiones o prepararse.</p><p class="sol-ok">Sombra: adaptación. Placas solares y bici: mitigación.</p>'),
        dict(t='Responsabilidad', enun='¿Qué significa tener responsabilidad con personas que aún no han nacido?',
             sol='<p>Piensa en Hans Jonas.</p><p class="sol-ok">Que nuestras decisiones (energía, consumo) no deben dejarles un planeta peor que el que recibimos.</p>'),
    ],
    test=[
        dict(q='El principal gas de efecto invernadero de origen humano es…', o=[
            ('el dióxido de carbono (CO₂)', True, 'Por quemar combustibles fósiles.'),
            ('el oxígeno', False, 'No.'),
            ('el nitrógeno', False, 'No.'),
            ('el helio', False, 'No.')]),
        dict(q='La Ley 19/2022 reconoce como sujeto de derechos a…', o=[
            ('el Mar Menor', True, 'Pionera en Europa.'),
            ('el río Segura', False, 'No.'),
            ('Sierra Espuña', False, 'No.'),
            ('la Manga', False, 'No.')]),
        dict(q='El ecocentrismo defiende el valor de…', o=[
            ('los ecosistemas en su conjunto', True, 'No solo de los individuos.'),
            ('solo las personas', False, 'Antropocentrismo.'),
            ('solo los animales', False, 'No.'),
            ('la economía', False, 'No.')]),
        dict(q='Instalar placas solares es una medida de…', o=[
            ('mitigación', True, 'Reduce emisiones.'),
            ('adaptación', False, 'No.'),
            ('ninguna de las dos', False, 'No.'),
            ('contaminación', False, 'No.')]),
    ],
    trucos=['Mitigar = menos gases; adaptar = prepararse.', 'Antropo, bio, eco: persona, vida, ecosistema.', 'Mar Menor: 2022, primera laguna con derechos.'],
    errores=['Confundir tiempo (un día) con clima (décadas).', 'Pensar que una persona sola no cuenta.', 'Creer que el cambio climático solo afecta al Ártico.'],
    videos=[('FLVCLv3LdUs', 'Objetivos de Desarrollo Sostenible: ¿qué son los ODS?', 'Smile and Learn - Español')],
    mas=r'''<p>Consulta en la web de la AEMET los datos de temperatura media anual de Murcia o Cartagena en las últimas décadas y represéntalos en una gráfica. ¿Qué tendencia observas?</p>''',
)
