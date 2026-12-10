from svgs import *
from ._fig import tabla


def figs():
    rows = [('Agudas', 'tilde en vocal, -n, -s: café', AC), ('Llanas', 'tilde si NO: árbol, lápiz', C2), ('Esdrújulas', 'siempre: música', C3),
            ('Hiato', 'í, ú tónicas: día, baúl', C4), ('Diacrítica', 'tú / tu, él / el, sí / si', C5)]
    f1 = tabla(rows, x2=120, size=15, label='Reglas de acentuación')
    rows2 = [('b', 'mb, br, bl; -aba; -bir (escribir)', AC), ('v', 'nv; -ivo, -iva; tuve, estuve', C2), ('g / j', '-gen (origen) · -aje, -jero (viaje)', C3), ('h', 'hie-, hue-: hielo, hueso', C4), ('ll / y', 'y al final: rey, muy · -illo', C5)]
    f2 = tabla(rows2, x2=70, size=14, label='Letras que dudan')
    return [('¿Lleva tilde?', f1, 'Primero separa en sílabas, busca la que suena más fuerte y aplica la regla.'),
            ('Reglas de letras', f2, 'Todas las reglas tienen excepciones: ante la duda, consulta el diccionario.')]


T = dict(
    n=10, id='ortografia', titulo='La ortografía', bloque='Reflexión sobre la lengua', saberes=['D5'],
    objetivo='Separar en sílabas, localizar la sílaba tónica, poner tilde según las reglas generales, en hiatos y en monosílabos, usar las letras dudosas y los signos de puntuación.',
    flash=[
        'Agudas: tilde si acaban en vocal, n o s.',
        'Llanas: tilde si NO acaban en vocal, n o s.',
        'Esdrújulas: siempre tilde.',
        'Punto: fin de idea. Coma: pausa breve y listas.',
        'Mayúscula: al empezar, tras punto y en nombres propios.',
    ],
    cero=[
        'No es lo mismo «papa» que «papá», ni «el» que «él».',
        'Una coma puede cambiar el sentido: «No, quiero» y «No quiero».',
        'Los correctores del ordenador ayudan, pero no lo saben todo.',
    ],
    fondo=[
        ('Sílabas y sílaba tónica', r'''<p>Las palabras se dividen en <b>sílabas</b>: <i>Car-ta-ge-na</i>. La <b>sílaba tónica</b> es la que pronunciamos con más fuerza: <i>Car-ta-<b>ge</b>-na</i>.</p>
<p>Según dónde está la tónica, las palabras son <b>agudas</b> (última), <b>llanas</b> (penúltima) o <b>esdrújulas</b> (antepenúltima).</p>'''),
        ('Reglas de la tilde', r'''<ul><li><b>Agudas</b>: tilde si acaban en vocal, -n o -s: <i>sofá, jamás, limón</i>. Sin tilde: <i>reloj, papel</i>.</li><li><b>Llanas</b>: tilde si NO acaban en vocal, -n o -s: <i>césped, fácil, móvil</i>. Sin tilde: <i>casa, examen</i>.</li><li><b>Esdrújulas</b>: siempre: <i>pájaro, Águilas, teléfono</i>.</li></ul>
<p>En los <b>hiatos</b> con í o ú tónicas, siempre tilde: <i>día, río, baúl</i>.</p>
<div class="box trap"><b>Cuidado</b> Los monosílabos no llevan tilde (<i>fue, dio, vio</i>), salvo para distinguir: <i>tú</i> (pronombre) / <i>tu</i> (posesivo).</div>'''),
        ('Letras dudosas', r'''<ul><li>Se escribe <b>b</b> antes de otra consonante (<i>blanco, brazo</i>), en el pasado -aba (<i>jugaba</i>) y en los verbos en -bir (<i>escribir</i>; excepto hervir, servir, vivir).</li><li>Se escribe <b>v</b> después de <i>n</i> (<i>enviar</i>) y en adjetivos en -ivo, -iva (<i>activo</i>).</li><li><b>g</b> en -gen, -gente (<i>imagen</i>); <b>j</b> en -aje, -jero (<i>garaje, extranjero</i>).</li><li><b>h</b> delante de hue-, hie- (<i>huevo, hielo</i>).</li></ul>'''),
        ('Puntuación', r'''<ul><li><b>Punto</b> (.): cierra una oración. Después, mayúscula.</li><li><b>Coma</b> (,): separa elementos de una lista y marca pausas breves: <i>Compré pan, leche y fruta</i>.</li><li><b>Dos puntos</b> (:): antes de una enumeración o de lo que alguien dice.</li><li><b>Raya</b> (—): marca lo que dice cada personaje en un diálogo.</li></ul>'''),
    ],
    reel='l5p-t10-ortografia', sim=('tilde', '¿Lleva tilde?', 'Elige o escribe una palabra sin tilde, pulsa su sílaba tónica y comprueba si debe llevarla.'),
    ejemplos=[
        dict(t='Tilde', enun='¿Llevan tilde? «cancion», «arbol», «pajaro», «reloj».',
             sol='<p>can-CIÓN aguda en -n; ÁR-bol llana en -l; PÁ-ja-ro esdrújula; re-LOJ aguda en -j.</p><p class="sol-ok">canción, árbol, pájaro, reloj (sin tilde).</p>'),
        dict(t='Diacrítica', enun='Completa con tu o tú: «¿___ vienes con ___ hermano?».',
             sol='<p>El primero es pronombre; el segundo, posesivo.</p><p class="sol-ok">«¿Tú vienes con tu hermano?».</p>'),
        dict(t='Puntuación', enun='Puntúa: «en la mochila llevo un bocadillo una botella de agua y una gorra».',
             sol='<p>Mayúscula al principio, comas en la lista y punto final.</p><p class="sol-ok">«En la mochila llevo un bocadillo, una botella de agua y una gorra.»</p>'),
    ],
    test=[
        dict(q='¿Qué palabra está bien escrita?', o=[
            ('lápiz', True, 'Llana acabada en -z: lleva tilde.'),
            ('cancíon', False, 'La tónica es «ción».'),
            ('exámen', False, 'Llana acabada en -n: sin tilde.'),
            ('relój', False, 'Aguda acabada en -j: sin tilde.')]),
        dict(q='«Murciélago» lleva tilde porque es…', o=[
            ('esdrújula', True, 'Mur-CIÉ-la-go: antepenúltima.'),
            ('aguda', False, 'No.'),
            ('llana', False, 'No.'),
            ('monosílaba', False, 'No.')]),
        dict(q='¿Cuál se escribe con v?', o=[
            ('enviar', True, 'Después de n, v.'),
            ('cantava', False, 'El pasado -aba va con b.'),
            ('escrivir', False, 'Los verbos en -bir van con b.'),
            ('vlanco', False, 'Antes de consonante, b.')]),
        dict(q='En «Él dijo que sí», «él» lleva tilde porque…', o=[
            ('es pronombre personal', True, 'Se distingue del artículo «el».'),
            ('es esdrújula', False, 'Es monosílaba.'),
            ('acaba en -l', False, 'No es esa la razón.'),
            ('siempre la lleva', False, 'El artículo no la lleva.')]),
    ],
    trucos=['Di la palabra en voz alta dando palmas: la palmada fuerte es la tónica.', 'Repasa tus textos buscando solo tildes, y otra vez buscando solo comas.'],
    errores=['Poner tilde a «examen» o «joven».', 'Olvidar la mayúscula después de punto.', 'Escribir «fué» o «dió».'],
    videos=[('817UeqYCx3Q', 'Palabras agudas, llanas y esdrújulas, y la sílaba tónica', 'SmartFun')],
    mas=r'''<p>Haz un dictado de dos minutos en casa y corrígelo tú con el libro o el diccionario. En ESO verás la acentuación de diptongos y triptongos.</p>''',
)
