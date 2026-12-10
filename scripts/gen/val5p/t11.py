from svgs import *
from ._fig import tabla


def figs():
    rows = [('Más calor', 'veranos más largos', C4), ('Sequías', 'menos agua para la huerta', C3), ('Lluvias fuertes', 'riadas y DANAs', C2), ('Mar Menor', 'ecosistema en peligro', AC)]
    f1 = tabla(rows, x2=150, size=15, label='Retos cerca de casa')
    rows2 = [('Moverse', 'a pie, en bici, en autobús', C6), ('Ahorrar energía', 'apagar luces y aparatos', C3), ('Agua', 'ducha corta, grifo cerrado', C2), ('Residuos', 'reducir, reutilizar, reciclar', AC), ('Naturaleza', 'cuidar plantas y animales', C5)]
    f2 = tabla(rows2, x2=150, size=15, label='Lo que puedo hacer')
    return [('Un planeta que cambia', f1, 'El cambio climático lo causan sobre todo los gases de quemar petróleo, gas y carbón.'),
            ('Pequeños gestos', f2, 'Lo que hace una persona parece poco; lo que hacemos todos, cambia el mundo.')]


T = dict(
    n=11, id='planeta', titulo='Cuidar el planeta', bloque='Desarrollo sostenible y ética ambiental', saberes=['C1'],
    objetivo='Comprender la emergencia climática y sus efectos en la Región de Murcia, calcular la huella de carbono de forma aproximada y adoptar hábitos sostenibles por responsabilidad con las generaciones futuras.',
    flash=[
        'El planeta se calienta por los gases que emitimos.',
        'Efectos: más calor, sequías y lluvias torrenciales.',
        'El Mar Menor necesita protección.',
        'Huella de carbono: lo que contaminamos con lo que hacemos.',
        'Moverse a pie, ahorrar energía y agua, reciclar.',
    ],
    cero=[
        'Ir al cole andando en lugar de en coche reduce tu huella.',
        'Apagar la luz al salir de una habitación ahorra energía.',
        'La Tierra es la casa de todos, también de quienes vendrán.',
    ],
    fondo=[
        ('La emergencia climática', r'''<p>Al quemar <b>petróleo</b>, <b>gas</b> y <b>carbón</b> enviamos gases a la atmósfera que retienen el calor. Por eso la temperatura de la Tierra está subiendo: es el <b>cambio climático</b>. En la Región de Murcia se nota en veranos más largos y calurosos, sequías y lluvias muy fuertes de golpe.</p>'''),
        ('Ética del planeta', r'''<p>Cuidar el planeta es una cuestión de <b>justicia</b>: con las personas que más sufren sus efectos, con los seres vivos y con las <b>generaciones futuras</b>, que heredarán la Tierra que dejemos. El <b>Mar Menor</b> es un ejemplo cercano: su recuperación depende de que todos lo cuidemos.</p>'''),
        ('Lo que puedo hacer', r'''<p>Moverse a pie, en bici o en transporte público; apagar luces y aparatos; ducharse en poco tiempo; comprar solo lo necesario; separar los residuos; cuidar las plantas y los animales.</p>
<div class="box tip"><b>Idea</b> Elige un hábito nuevo esta semana y apúntalo cada día que lo cumplas.</div>'''),
    ],
    reel='v5p-t11-planeta', sim=('huella', 'Calcula tu huella', 'Mueve los deslizadores con tus hábitos y mira una estimación de tu huella de carbono.'),
    ejemplos=[
        dict(t='Causa', enun='¿Por qué ir en coche contamina más que ir en bici?',
             sol='<p>El coche quema gasolina o gasóleo.</p><p class="sol-ok">Porque emite gases que calientan el planeta; la bici no emite nada.</p>'),
        dict(t='Agua', enun='Una ducha gasta unos 10 litros por minuto. ¿Cuánto ahorras si tardas 5 minutos en vez de 10?',
             sol='<p>5 minutos menos × 10 litros.</p><p class="sol-ok">50 litros cada ducha.</p>'),
        dict(t='Futuro', enun='¿Por qué decimos que cuidar el planeta es justo con las generaciones futuras?',
             sol='<p>Ellos vivirán en el planeta que dejemos.</p><p class="sol-ok">Porque tienen derecho a una Tierra sana, igual que nosotros.</p>'),
    ],
    test=[
        dict(q='El cambio climático lo causan sobre todo…', o=[
            ('los gases de quemar petróleo, gas y carbón', True, 'Retienen el calor.'),
            ('la Luna', False, 'No.'),
            ('los volcanes solo', False, 'No principalmente.'),
            ('las plantas', False, 'Al contrario, absorben CO₂.')]),
        dict(q='¿Qué hábito reduce tu huella?', o=[
            ('ir andando al cole', True, 'Cero emisiones.'),
            ('dejar la luz encendida', False, 'Gasta energía.'),
            ('ducharse 20 minutos', False, 'Gasta agua y energía.'),
            ('tirar todo a la misma bolsa', False, 'Hay que separar.')]),
        dict(q='Un efecto del cambio climático en la Región es…', o=[
            ('veranos más calurosos', True, 'Y sequías.'),
            ('más nieve en la playa', False, 'No.'),
            ('menos sol', False, 'No.'),
            ('ninguno', False, 'Sí los hay.')]),
        dict(q='Las tres R son…', o=[
            ('reducir, reutilizar, reciclar', True, 'En ese orden.'),
            ('romper, robar, reír', False, 'No.'),
            ('rápido, recto, rojo', False, 'No.'),
            ('regar, recoger, regalar', False, 'No.')]),
    ],
    trucos=['Primero reducir, después reutilizar y, por último, reciclar.', 'Apaga lo que no uses.'],
    errores=['Pensar que lo que hace uno no cuenta.', 'Creer que reciclar basta sin reducir.', 'Dejar aparatos encendidos en espera.'],
    videos=[('FLVCLv3LdUs', 'Objetivos de Desarrollo Sostenible: ¿qué son los ODS?', 'Smile and Learn - Español')],
    mas=r'''<p>Haced en familia un «plan de ahorro» de luz y agua durante un mes y comparad las facturas.</p>''',
)
