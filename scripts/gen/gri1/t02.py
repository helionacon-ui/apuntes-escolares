from svgs import *
from ._fig import rejilla, flujo


def figs():
    f1 = flujo([('Indoeuropeo', ['h. 4000-3000 a. C.'], AC), ('Micénico', ['lineal B', 's. XV-XII a. C.'], C2), ('Dialectos', ['jónico-ático, dórico', 'eolio…'], C3),
                ('Koiné', ['desde Alejandro', 'Nuevo Testamento'], C4), ('Bizantino', ['hasta 1453'], C5), ('Moderno', ['lengua oficial', 'de Grecia y Chipre'], C6)],
               label='Historia de la lengua griega', bw=104, gap=22, h=66, size=11, filas=2)
    cab = ['Griego', 'Latín', 'Castellano']
    filas = [('θ', ['θέατρον', 'theatrum', 'teatro']), ('φ', ['φιλοσοφία', 'philosophia', 'filosofía']), ('χ', ['χορός', 'chorus', 'coro']),
             ('υ', ['μῦθος', 'mythus', 'mito']), ('αι', ['σφαῖρα', 'sphaera', 'esfera']), ('οι', ['Φοῖβος', 'Phoebus', 'Febo']),
             ('ου', ['Μοῦσα', 'Musa', 'musa']), ('῾', ['ἱστορία', 'historia', 'historia']), ('ῥ', ['ῥυθμός', 'rhythmus', 'ritmo']), ('-ος', ['κύκλος', 'cyclus', 'ciclo'])]
    f2 = rejilla(cab, filas, w0=40, cw=118, size=11.5, label='Transcripción')
    return [('Historia de la lengua', f1, 'El griego se escribe desde hace más de 3000 años: es una de las lenguas con historia escrita más larga.'),
            ('Del griego al castellano', f2, 'Casi todos los helenismos llegaron a través del latín: por eso φ pasó a ph y luego a f.')]


T = dict(
    n=2, id='lengua', titulo='La lengua griega: historia, dialectos y transcripción', bloque='Lengua', saberes=['B1', 'A1'],
    objetivo='Situar el griego en la familia indoeuropea, conocer sus etapas y dialectos, entender por qué el griego antiguo sigue presente en nuestro vocabulario y transcribir correctamente palabras griegas al castellano.',
    flash=[
        'El griego es una lengua indoeuropea, como el latín, el sánscrito o las germánicas.',
        'Dialectos antiguos: jónico-ático, dórico, eolio, arcadio-chipriota.',
        'Koiné: griego común desde Alejandro Magno (s. IV a. C.).',
        'Transcripción: θ > t, φ > f, χ > c/qu, υ > i, αι > e, οι > e, ου > u, espíritu áspero > h.',
        'Los helenismos casi siempre pasaron por el latín.',
    ],
    cero=[
        'El griego antiguo es el abuelo del griego que se habla hoy en Grecia.',
        'Usamos miles de palabras griegas sin saberlo: teléfono, democracia, biología.',
        'Hay reglas fijas para pasar una palabra griega a nuestro alfabeto.',
    ],
    fondo=[
        ('Una lengua indoeuropea', r'''<p>El griego pertenece a la gran familia <b>indoeuropea</b>, igual que el latín, las lenguas germánicas (inglés, alemán), las eslavas, el sánscrito o el persa. Se nota en palabras básicas: «padre» es πατήρ en griego, <i>pater</i> en latín, <i>father</i> en inglés. Los primeros textos en griego son las tablillas <b>micénicas</b> en lineal B (siglos XV-XII a. C.), con listas de palacio: aceite, ovejas, armas. Tras la caída de los palacios llegó una época sin escritura, y en el siglo VIII a. C. el griego reapareció escrito con alfabeto.</p>'''),
        ('Dialectos y koiné', r'''<p>Grecia no fue un país unido, sino muchas ciudades independientes, y cada región hablaba su <b>dialecto</b>: el <b>jónico-ático</b> (Atenas y Jonia: Heródoto, Platón, los trágicos), el <b>dórico</b> (Esparta, Corinto, Sicilia; los coros de la tragedia), el <b>eolio</b> (Lesbos: Safo y Alceo) y el arcadio-chipriota. Homero usa una lengua artificial con mezcla de dialectos, sobre todo jónico. Tras las conquistas de <b>Alejandro Magno</b>, el ático simplificado se convirtió en <b>koiné</b> («lengua común») de todo el Mediterráneo oriental: en koiné se escribió el Nuevo Testamento. De ella salen el griego bizantino y el <b>griego moderno</b>.</p>'''),
        ('Transcripción al castellano', r'''<p>Para escribir una palabra griega con nuestro alfabeto, se sigue el camino que hizo el latín: <b>θ > th > t</b> (θέατρον > teatro), <b>φ > ph > f</b> (φιλοσοφία > filosofía), <b>χ > ch > c o qu</b> (χορός > coro; Ἀχιλλεύς > Aquiles), <b>υ > y > i</b> (μῦθος > mito), <b>αι > ae > e</b> (σφαῖρα > esfera), <b>οι > oe > e</b> (Φοῖβος > Febo), <b>ει > i</b> (εἰκών > icono), <b>ου > u</b> (Μοῦσα > musa), <b>κ > c</b> (κύκλος > ciclo), espíritu áspero <b>> h</b> (ἱστορία > historia) y <b>ῥ > rh > r</b>. Las terminaciones -ος y -ον suelen dar -o: κύκλος > ciclo.</p>
<div class="box trap"><b>Cuidado</b> La k no se usa en castellano para helenismos antiguos: es «cinética» (de κινέω) y no «kinética», aunque en algunos nombres modernos se mantenga.</div>'''),
        ('Por qué estudiar griego', r'''<p>El griego es la lengua de la filosofía, la ciencia, la medicina y el teatro de Occidente. La terminología científica sigue creando palabras con raíces griegas (fotosíntesis, cromosoma, telescopio). Entender esas raíces ayuda a deducir el significado de palabras nuevas y a escribirlas bien (con h, con y en otras lenguas, con ph en inglés).</p>'''),
    ],
    reel='gri1-t2-lengua', sim=('alfabeto', 'Transcriptor', 'Elige una palabra griega y mira cómo pasó al latín y al castellano, con la regla de cada cambio.'),
    ejemplos=[
        dict(t='Transcribir', enun=r'''<p>Transcribe al castellano: <b>Ἀχιλλεύς, Αἰσχύλος, Θουκυδίδης</b>.</p>''',
             sol=r'''<p><b>Aquiles</b> (espíritu suave: sin h; χ > qu ante i), <b>Esquilo</b> (αι > e; χ > qu; υ > i; -ος > -o), <b>Tucídides</b> (θ > t; ου > u; υ > i; δ > d; η > e).</p>'''),
        dict(t='Familia indoeuropea', enun=r'''<p>Compara: griego μήτηρ, latín <i>mater</i>, inglés <i>mother</i>, alemán <i>Mutter</i>. ¿Qué demuestra?</p>''',
             sol=r'''<p>Que las cuatro lenguas tienen un <b>origen común</b>: el indoeuropeo. Las semejanzas en palabras básicas (familia, números, cuerpo) no se explican por préstamo, sino por herencia.</p>'''),
        dict(t='Dialectos', enun=r'''<p>En ático se dice θάλαττα y en jónico θάλασσα («mar»). ¿Qué forma usa el griego moderno?</p>''',
             sol=r'''<p><b>θάλασσα</b>: la koiné tomó en este caso la forma jónica (-σσ-). Por eso en el Nuevo Testamento y en griego moderno aparece θάλασσα.</p>'''),
    ],
    test=[
        dict(q='El griego pertenece a la familia…', o=[
            ('Indoeuropea', True, 'Como el latín y las germánicas.'),
            ('Semítica', False, 'Como el fenicio o el árabe.'),
            ('Ibérica', False, 'No.'),
            ('Ugrofinesa', False, 'No.')]),
        dict(q='La koiné es…', o=[
            ('El griego común desde Alejandro', True, 'Basado en el ático.'),
            ('El dialecto de Esparta', False, 'Eso es el dórico.'),
            ('La escritura micénica', False, 'Eso es el lineal B.'),
            ('El griego de Homero', False, 'No.')]),
        dict(q='θέατρον da en castellano…', o=[
            ('teatro', True, 'θ > t.'),
            ('featro', False, 'No.'),
            ('zeatro', False, 'No.'),
            ('cheatro', False, 'No.')]),
        dict(q='El espíritu áspero de ἱστορία da…', o=[
            ('una h: historia', True, 'Aspiración > h.'),
            ('una f', False, 'No.'),
            ('una j', False, 'No.'),
            ('nada', False, 'Eso pasa con el suave.')]),
    ],
    trucos=['Pasa la palabra primero al latín (ph, th, ch, y) y luego al castellano.', 'Recuerda: αι y οι dan e; ου da u.', 'Si dudas, piensa en un derivado que conozcas.'],
    errores=['Transcribir φ como p o θ como z.', 'Escribir k en helenismos antiguos.', 'Creer que el griego moderno es otra lengua sin relación.'],
    videos=[('QdOgNXuauqg', 'La lengua griega antigua: el alfabeto griego', 'Yenny Moreno')],
    mas=r'''<p>Busca en un periódico diez palabras de origen griego y transcribe su étimo. Te sorprenderá cuántas hay en las noticias de ciencia, política y deporte.</p>''',
)
