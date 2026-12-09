from svgs import *
from ._fig import tabla


def figs():
    b = ''
    lat = [('ī', 'i'), ('ĭ ē', 'e'), ('ĕ', 'ie*'), ('ā ă', 'a'), ('ŏ', 'ue*'), ('ō ŭ', 'o'), ('ū', 'u')]
    for k, (l, c) in enumerate(lat):
        x = 20 + k * 68
        b += f'<rect x="{x}" y="20" width="56" height="34" rx="6" fill="{AC}" opacity=".14"/>' + txt(x + 28, 43, l, AC, 15, 'middle', True)
        b += line(x + 28, 56, x + 28, 84, MU, 1.5, arrow=True)
        b += f'<rect x="{x}" y="88" width="56" height="34" rx="6" fill="{C4 if "*" in c else C6}" opacity=".16"/>' + txt(x + 28, 111, c.replace('*', ''), C4 if '*' in c else C6, 15, 'middle', True)
    b += txt(250, 146, '* diptongan solo en sílaba tónica: terram → tierra, portam → puerta', MU, 11)
    f1 = svg(500, 156, arrow_defs() + b, 'Vocales tónicas del latín al castellano')
    rows = [('-m final', 'se pierde: rosam → rosa', AC), ('-u final', '> -o: lupum → lupu → lobo', C2), ('p, t, k entre vocales', 'sonorizan: lupum → lobo, vitam → vida', C4),
            ('b, d, g entre vocales', 'se pierden o debilitan: regalem → real', C3), ('f- inicial', '> h- (muda): filium → hijo, facere → hacer', C5),
            ('pl-, cl-, fl-', '> ll-: plenum → lleno, clavem → llave', C6), ('-ct-', '> -ch-: noctem → noche, lactem → leche', AC),
            ('-li-, -c\'l-', '> -j-: filium → hijo, oculum → ojo', C2), ('-nn-, -mn-', '> -ñ-: annum → año, somnum → sueño', C4),
            ('s + consonante', 'e- protética: scholam → escuela', C3), ('au', '> o: aurum → oro, causam → cosa', C5)]
    f2 = tabla(rows, x2=170, size=12, label='Reglas básicas de evolución')
    return [('Vocalismo', f1, 'La cantidad (larga o breve) se convierte en timbre: ĭ y ē dan e; ŭ y ō dan o; ĕ y ŏ tónicas diptongan.'),
            ('Consonantismo', f2, 'Las reglas se aplican en orden cronológico: primero las más antiguas (pérdida de -m), luego las demás.')]


T = dict(
    n=9, id='evolucion', titulo='Evolución fonética del latín al castellano', bloque='Léxico', saberes=['B1'],
    objetivo='Explicar paso a paso la evolución de palabras latinas a castellanas aplicando las reglas principales de vocalismo y consonantismo, y distinguir palabras patrimoniales, cultismos y semicultismos.',
    flash=[
        'Partimos del acusativo singular: rosam, lupum, noctem (el acusativo es el caso que dio las palabras romances).',
        'Vocales: ī > i; ĭ, ē > e; ā, ă > a; ō, ŭ > o; ū > u; ĕ tónica > ie; ŏ tónica > ue.',
        'Finales: pérdida de -m; -u > -o; -e final se pierde tras l, r, n, s, d, z (solem > sol, panem > pan).',
        'Consonantes: sonorización de p, t, k intervocálicas; f- > h-; pl-, cl-, fl- > ll-; -ct- > -ch-; -li-, -c\'l- > -j-; -nn- > -ñ-.',
        'Síncopa de la vocal átona interior (pŏpŭlum > poblo > pueblo); e- protética ante s + consonante (scholam > escuela).',
    ],
    cero=[
        'El castellano es latín que ha ido cambiando durante siglos en boca de los hablantes.',
        'Los cambios siguen reglas: si conoces unas veinte, puedes explicar la mayoría de las palabras.',
        'Algunas palabras entraron más tarde, por vía culta, y casi no cambiaron: son los cultismos.',
    ],
    fondo=[
        ('Punto de partida y vocales', r'''<p>Se parte del <b>acusativo singular</b>, que es el caso que sobrevivió en el latín vulgar. Primero se pierde la <b>-m final</b> (<i>lupum > lupu</i>). Las vocales latinas tenían <b>cantidad</b> (largas y breves); en el latín vulgar se convierten en diferencias de <b>timbre</b>: <i>ī > i</i>; <i>ĭ, ē > e</i> (<i>pĭlum > pelo</i>; <i>tēlam > tela</i>); <i>ā, ă > a</i>; <i>ō, ŭ > o</i> (<i>lŭpum > lobo</i>); <i>ū > u</i>. La <b>ĕ</b> y la <b>ŏ</b> breves <b>tónicas</b> diptongan en <i>ie</i> y <i>ue</i>: <i>tĕrram > tierra</i>, <i>pĕtram > piedra</i>, <i>pŏrtam > puerta</i>, <i>fŏcum > fuego</i>. No diptongan si son átonas o si les sigue una yod (<i>nŏctem > noche</i>, <i>fŏlia > hoja</i>). El diptongo <i>au</i> da <i>o</i> (<i>aurum > oro</i>) y <i>ae</i> da <i>e</i> o <i>ie</i> (<i>caelum > cielo</i>).</p>'''),
        ('Vocales finales y átonas', r'''<p><b>Finales</b>: <i>-u > -o</i> (<i>lupu > lupo</i>); <i>-i > -e</i>; la <b>-e</b> se pierde tras una sola consonante <i>l, r, n, s, d, z</i> (<i>solem > sol</i>, <i>panem > pan</i>, <i>mensem > mes</i>, <i>civitatem > ciudad</i>). <b>Síncopa</b>: la vocal átona interior (entre la tónica y la final, o antes de la tónica) se pierde: <i>pŏpŭlum > poblo</i> (y luego <i>pueblo</i>), <i>ŏcŭlum > oclo</i> (y luego <i>ojo</i>), <i>tabŭlam > tabla</i>, <i>calĭdum > caldo</i>. Ante <b>s + consonante</b> inicial aparece una <b>e protética</b>: <i>scholam > escuela</i>, <i>spatium > espacio</i>, <i>stellam > estrella</i>.</p>'''),
        ('Consonantes', r'''<p>Entre vocales, las sordas <b>p, t, c</b> sonorizan en <b>b, d, g</b> (<i>lupum > lobo</i>, <i>vitam > vida</i>, <i>lacum > lago</i>); las sonoras <b>b, d, g</b> se debilitan o pierden (<i>regalem > real</i>, <i>credere > creer</i>, <i>magistrum > maestro</i>); las dobles se simplifican (<i>cuppam > copa</i>, <i>guttam > gota</i>), salvo <b>-ll- > -ll-</b> [ʎ] y <b>-nn- > ñ</b> (<i>annum > año</i>). <b>F-</b> inicial ante vocal > <b>h-</b> aspirada y luego muda (<i>filium > hijo</i>, <i>formicam > hormiga</i>, <i>furtum > hurto</i>). Grupos iniciales <b>pl-, cl-, fl- > ll-</b> (<i>plorare > llorar</i>, <i>clamare > llamar</i>, <i>flammam > llama</i>). <b>-ct- > -ch-</b> (<i>factum > hecho</i>, <i>octo > ocho</i>). <b>-li-, -c'l-, -g'l- > j</b> (<i>muliere > mujer</i>, <i>oculum > ojo</i>, <i>tegulam > teja</i>). <b>-mn-, -gn- > ñ</b> (<i>somnum > sueño</i>, <i>lignum > leño</i>). <b>-ti-, -ci- + vocal > z, c</b> (<i>puteum > pozo</i>; <i>spatium > espacio</i>).</p>'''),
        ('Patrimoniales, cultismos y dobletes', r'''<p>Las <b>palabras patrimoniales</b> han pasado por todos los cambios desde el latín hablado (<i>oculum > ojo</i>). Los <b>cultismos</b> se tomaron más tarde de los textos escritos y apenas cambiaron, salvo la terminación (<i>ocular, oculista</i>; <i>spatium > espacio</i> conserva la <i>-ti-</i> como <i>-ci-</i>). Los <b>semicultismos</b> se quedaron a medio camino (<i>saeculum > siglo</i>, que no completó todos los cambios). Cuando un mismo étimo da una palabra patrimonial y un cultismo tenemos un <b>doblete</b>: <i>fabulam > habla / fábula</i>; <i>clavem > llave / clave</i>; <i>plenum > lleno / pleno</i>; <i>directum > derecho / directo</i>; <i>operam > obra / ópera</i>; <i>laborare > labrar / laborar</i>. Al explicar una evolución en la PAU, escribe cada paso con la regla aplicada.</p>
<div class="box trap"><b>Cuidado</b> Una ŏ o ĕ no diptonga si es átona: <i>pŏrtam > puerta</i> pero <i>pŏrtarium > portero</i>.</div>'''),
    ],
    reel='l-t9-evolucion', sim=('evolucion', 'Evolución paso a paso', 'Elige una palabra latina y sigue cada cambio fonético con la regla que se aplica hasta llegar a la palabra castellana.'),
    ejemplos=[
        dict(t='pŏpŭlum', enun=r'''<p>Explica la evolución de <i>pŏpŭlum</i> hasta <i>pueblo</i>.</p>''',
             sol=r'''<p><i>pŏpŭlum</i> → pérdida de <b>-m</b> final: <i>pŏpŭlu</i> → <b>ŭ > o</b> y <b>-u > -o</b>: <i>pŏpolo</i> → <b>síncopa</b> de la vocal átona interior: <i>pŏplo</i> → <b>sonorización</b> de la <i>-p-</i> intervocálica (en el grupo <i>-pl-</i>): <i>pŏblo</i> → <b>diptongación</b> de la <i>ŏ</i> tónica: <b><i>pueblo</i></b>. Cultismo del mismo étimo: <i>popular</i>.</p>'''),
        dict(t='fīlium', enun=r'''<p>Explica la evolución de <i>fīlium</i> hasta <i>hijo</i>.</p>''',
             sol=r'''<p><i>fīlium</i> → pérdida de <b>-m</b>: <i>fīliu</i> → <b>-u > -o</b>: <i>fīlio</i> → el grupo <b>-li-</b> + vocal da [ʒ] y luego <b>j</b>: <i>fijo</i> → <b>f- > h-</b> (aspirada en castellano medieval, hoy muda): <b><i>hijo</i></b>. La <i>ī</i> larga se mantiene como <i>i</i>. Cultismo: <i>filial</i>.</p>'''),
        dict(t='noctem y magistrum', enun=r'''<p>Explica la evolución de <i>nŏctem</i> y de <i>magĭstrum</i>.</p>''',
             sol=r'''<p><i>nŏctem</i> → pérdida de <b>-m</b>: <i>nocte</i> → <b>-ct- > -ch-</b>: <i>noche</i>. La <i>ŏ</i> no diptonga porque la yod del grupo <i>-ct-</i> lo impide. <i>magĭstrum</i> → pérdida de <b>-m</b>: <i>magĭstru</i> → <b>-u > -o</b>: <i>magĭstro</i> → <b>ĭ > e</b>: <i>magestro</i> → pérdida de la <b>-g-</b> intervocálica: <i>maestro</i>. Cultismos: <i>nocturno</i>, <i>magistral</i>, <i>magisterio</i>.</p>'''),
    ],
    test=[
        dict(q='La ŏ breve tónica latina da en castellano…', o=[
            ('ue', True, 'pŏrtam > puerta.'),
            ('ie', False, 'Es la ĕ.'),
            ('u', False, 'Es la ū.'),
            ('o siempre', False, 'Solo si es átona o hay yod.')]),
        dict(q='clavem da…', o=[
            ('llave', True, 'cl- > ll-; v se conserva.'),
            ('clave (patrimonial)', False, 'clave es el cultismo.'),
            ('chave', False, 'Es portugués.'),
            ('lave', False, 'No.')]),
        dict(q='factum > hecho aplica…', o=[
            ('f- > h- y -ct- > -ch-', True, 'Dos reglas.'),
            ('Sonorización', False, 'No.'),
            ('Diptongación', False, 'No.'),
            ('e protética', False, 'No.')]),
        dict(q='Un doblete es…', o=[
            ('Una palabra patrimonial y un cultismo del mismo étimo', True, 'llave / clave.'),
            ('Dos sinónimos', False, 'No.'),
            ('Una palabra con dos sílabas', False, 'No.'),
            ('Un préstamo griego', False, 'No.')]),
    ],
    trucos=['Escribe la evolución en pasos con flechas y nombra la regla en cada paso.', 'Marca primero la vocal tónica y su cantidad.', 'Si la palabra castellana se parece demasiado al latín, probablemente es un cultismo.'],
    errores=['Partir del nominativo en vez del acusativo.', 'Diptongar vocales átonas.', 'Olvidar la pérdida de la -m final como primer paso.'],
    videos=[('SnmAVd6dhrY', 'Del latín al español: pregunta de léxico o evolución fonética', 'Paco Álvarez philologus'), ('p8qhc9MjKqc', 'Evolución de palabras del latín al español (práctica)', 'Paco Álvarez philologus')],
    mas=r'''<p>Busca el origen de diez palabras de tu entorno (por ejemplo, <i>huerta</i>, <i>acequia</i>, <i>rambla</i>) en el <a href="https://dle.rae.es/" rel="noopener" target="_blank">Diccionario de la lengua española</a>: ¿cuáles vienen del latín y cuáles del árabe?</p>''',
)
