from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Vista', 'ojos', AC), ('Oído', 'orejas', C2), ('Olfato', 'nariz', C3), ('Gusto', 'lengua', C4), ('Tacto', 'piel', C6)], w=360, x2=100, size=16, label='Los cinco sentidos')
    f2 = tabla([('Cabeza', 'cara, pelo, cuello', AC), ('Tronco', 'pecho, barriga, espalda', C3), ('Extremidades', 'brazos y piernas', C4)], w=372, x2=145, size=16, label='Partes del cuerpo')
    return [('Los cinco sentidos', f1, 'Con los sentidos conocemos lo que nos rodea.'),
            ('Partes del cuerpo', f2, 'Los huesos y los músculos nos permiten movernos.')]


T = dict(
    n=5, id='cuerpo', titulo='Mi cuerpo y los sentidos', bloque='Cultura científica', saberes=['A3'],
    objetivo='Nombrar las partes del cuerpo, conocer los cinco sentidos y sus órganos y saber cómo cuidarlos.',
    flash=[
        'Cabeza, tronco y extremidades.',
        'Vista: ojos. Oído: orejas.',
        'Olfato: nariz. Gusto: lengua.',
        'Tacto: piel.',
        'Huesos y músculos para movernos.',
    ],
    cero=[
        'Oyes las campanas con los oídos.',
        'Hueles el azahar de los naranjos con la nariz.',
        'Notas la arena caliente con la piel.',
    ],
    fondo=[
        ('Mi cuerpo', '<p>Nuestro cuerpo tiene <b>cabeza</b>, <b>tronco</b> y <b>extremidades</b> (brazos y piernas). Dentro tenemos <b>huesos</b> que nos sostienen y <b>músculos</b> que nos mueven. Las <b>articulaciones</b>, como la rodilla o el codo, nos dejan doblarnos.</p>'),
        ('Los sentidos', '<p>Tenemos <b>cinco sentidos</b>: la <b>vista</b> (ojos), el <b>oído</b> (orejas), el <b>olfato</b> (nariz), el <b>gusto</b> (lengua) y el <b>tacto</b> (piel). Con ellos sabemos cómo es lo que nos rodea.</p>'),
        ('Cuidar los sentidos', '<p>No miramos el sol directamente, no ponemos la música muy alta, no metemos nada en la nariz ni en los oídos y nos protegemos la piel del sol con crema y gorra.</p>\n<div class="box tip"><b>Juego</b> Con los ojos tapados, adivina objetos solo con el tacto.</div>'),
    ],
    reel='c1p-t5-cuerpo', sim=('sentidos', 'Los sentidos', 'Di con qué sentido notas cada cosa.'),
    ejemplos=[
        dict(t='Sentido', enun='¿Con qué sentido sabes que el helado está frío?',
             sol='<p>Lo notas en la boca y en la mano.</p><p class="sol-ok">Con el tacto (y el gusto te dice su sabor).</p>'),
        dict(t='Órgano', enun='¿Qué órgano usas para oler?',
             sol='<p>Olfato.</p><p class="sol-ok">La nariz.</p>'),
        dict(t='Cuidar', enun='¿Cómo cuidas tu piel en la playa?',
             sol='<p>Sol fuerte.</p><p class="sol-ok">Con crema solar, gorra y camiseta.</p>'),
    ],
    test=[
        dict(q='Con los ojos usamos…', o=[
            ('la vista', True, 'Vemos.'),
            ('el oído', False, 'Orejas.'),
            ('el gusto', False, 'Lengua.'),
            ('el olfato', False, 'Nariz.')]),
        dict(q='El órgano del tacto es…', o=[
            ('la piel', True, 'Por todo el cuerpo.'),
            ('la lengua', False, 'Gusto.'),
            ('la nariz', False, 'Olfato.'),
            ('el pelo', False, 'No.')]),
        dict(q='Brazos y piernas son…', o=[
            ('extremidades', True, 'Partes del cuerpo.'),
            ('el tronco', False, 'No.'),
            ('la cabeza', False, 'No.'),
            ('sentidos', False, 'No.')]),
        dict(q='¿Cuántos sentidos tenemos?', o=[
            ('cinco', True, 'Vista, oído, olfato, gusto, tacto.'),
            ('tres', False, 'No.'),
            ('diez', False, 'No.'),
            ('uno', False, 'No.')]),
    ],
    trucos=['Ojos, orejas, nariz, lengua, piel.', 'Cabeza, tronco y extremidades.'],
    errores=['Mirar el sol directamente.', 'Poner los cascos muy altos.', 'Pensar que el tacto solo está en las manos.'],
    videos=[('09D2nTdbrs0', 'Los cinco sentidos: vista, oído, gusto, olfato y tacto', 'Patico De Hule')],
    mas='<p>Haz una cata a ciegas en casa: prueba alimentos con los ojos tapados y adivina cuáles son.</p>',
)
