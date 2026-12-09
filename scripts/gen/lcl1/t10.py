from svgs import *
from ._fig import tabla, linea_tiempo


def figs():
    f1 = linea_tiempo([(1547, 'nace en Alcalá', AC), (1571, 'Lepanto', C4), (1585, 'La Galatea', C2), (1605, 'Quijote I', AC), (1613, 'Novelas ejemplares', C3), (1615, 'Quijote II', AC), (1616, 'muere en Madrid', C6)],
                      1540, 1620, 'Vida y obra de Cervantes')
    rows = [('Don Quijote', 'hidalgo idealista; locura por los libros de caballerías', AC), ('Sancho Panza', 'labrador realista; evoluciona y se «quijotiza»', C2), ('Dulcinea', 'dama idealizada (Aldonza Lorenzo)', C4),
            ('Tres salidas', '1.ª solo; 2.ª y 3.ª con Sancho', C3), ('Narrador', 'juego de autores: Cide Hamete Benengeli', C5), ('Novela moderna', 'perspectivismo, personajes que cambian, humor e ironía', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Claves del Quijote')
    return [('Cronología', f1, 'El Quijote se publica en dos partes separadas por diez años.'),
            ('Claves', f2, 'Don Quijote y Sancho se influyen mutuamente a lo largo de la novela.')]


T = dict(
    n=10, id='cervantes', titulo='Cervantes y el Quijote', bloque='Educación literaria', saberes=['C4', 'C1'],
    objetivo='Conocer la vida y la obra de Cervantes, analizar la estructura, los personajes, los temas y las técnicas del Quijote y explicar por qué se considera la primera novela moderna.',
    flash=[
        'Miguel de Cervantes (1547-1616): soldado en Lepanto, cautivo en Argel, recaudador de impuestos.',
        'El Quijote: primera parte 1605, segunda 1615.',
        'Intención declarada: parodiar los libros de caballerías.',
        'Contraste entre idealismo (don Quijote) y realismo (Sancho).',
        'Novelas ejemplares (1613): doce novelas cortas, de corte idealista o realista.',
    ],
    cero=[
        'Un hidalgo lee tantos libros de caballerías que se cree caballero andante.',
        'Sale a buscar aventuras con su escudero Sancho Panza.',
        'Confunde molinos con gigantes: la realidad choca con su imaginación.',
    ],
    fondo=[
        ('Vida y obra', r'''<p>Cervantes nació en Alcalá de Henares en 1547. Fue herido en la batalla de <b>Lepanto</b> (1571) y perdió la movilidad de la mano izquierda; estuvo cinco años cautivo en Argel. Escribió poesía (<i>Viaje del Parnaso</i>), teatro (<i>Entremeses</i>, <i>La Numancia</i>), novela pastoril (<i>La Galatea</i>), las <i>Novelas ejemplares</i> (como <i>Rinconete y Cortadillo</i> o <i>El coloquio de los perros</i>) y el <i>Persiles</i>. Murió en Madrid en 1616.</p>'''),
        ('Estructura y argumento', r'''<p>La <b>primera parte</b> (1605) incluye dos salidas: la primera, solo; la segunda, con Sancho, con aventuras como los molinos de viento, los rebaños de ovejas y los galeotes, e historias intercaladas (como la de Marcela y Grisóstomo). La <b>segunda parte</b> (1615) narra la tercera salida: los personajes ya han leído la primera parte, aparecen los duques que se burlan de ellos y Sancho gobierna la ínsula Barataria. Don Quijote vuelve a casa vencido, recupera la cordura y muere como Alonso Quijano el Bueno.</p>'''),
        ('Personajes y temas', r'''<p>Don Quijote encarna el idealismo, la justicia y la libertad («La libertad, Sancho, es uno de los más preciosos dones que a los hombres dieron los cielos»); Sancho, el sentido práctico, el humor y la sabiduría popular de los refranes. A lo largo de la novela, don Quijote se «sanchifica» y Sancho se «quijotiza». Temas: realidad y ficción, locura y cordura, literatura dentro de la literatura, amor, justicia y crítica social.</p>'''),
        ('La primera novela moderna', r'''<p>El Quijote rompe con la novela idealista anterior: presenta personajes que cambian, distintos puntos de vista sobre una misma realidad (<b>perspectivismo</b>), mezcla de registros y géneros, un narrador que juega con el lector (finge traducir un manuscrito del árabe Cide Hamete Benengeli) y una ironía constante. Ha influido en novelistas de todo el mundo y es una de las obras más traducidas de la historia.</p>
<div class="box trap"><b>Cuidado</b> El Quijote no es solo una parodia cómica: es también una reflexión profunda sobre el ideal y la realidad.</div>'''),
    ],
    reel='l1-t10-quijote', sim=('quijote', 'Explora el Quijote', 'Elige una aventura o un personaje: verás en qué parte aparece, qué ocurre y qué significa. Después, prueba el test de citas.'),
    ejemplos=[
        dict(t='Interpretar una aventura', enun='¿Qué significa la aventura de los molinos de viento?',
             sol=r'''<p>Don Quijote ve gigantes donde Sancho ve molinos: choque entre la imaginación idealista y la realidad. Él lo explica culpando al encantador Frestón: nunca reconoce su error.</p><p class="sol-ok">Contraste idealismo/realismo y perspectivismo.</p>'''),
        dict(t='Evolución de Sancho', enun='¿En qué episodio se ve mejor la «quijotización» de Sancho?',
             sol=r'''<p>En el gobierno de la ínsula Barataria (segunda parte), Sancho juzga con sabiduría y justicia, aplicando consejos de don Quijote y su sentido común.</p><p class="sol-ok">Sancho actúa con ideales de justicia: se ha «quijotizado».</p>'''),
        dict(t='Rasgos de modernidad', enun='Cita tres rasgos por los que el Quijote es novela moderna.',
             sol=r'''<p class="sol-ok">Personajes que evolucionan, perspectivismo y juego metaliterario (los personajes leen la primera parte; narrador ficticio Cide Hamete).</p>'''),
    ],
    test=[
        dict(q='Cervantes perdió la movilidad de la mano izquierda en…', o=[('la batalla de Lepanto', True, '1571.'), ('Argel', False, 'Fue cautivo.'), ('Alcalá', False, 'Nació allí.'), ('un duelo', False, 'No.')]),
        dict(q='La segunda parte del Quijote se publicó en…', o=[('1615', True, 'Un año antes de morir.'), ('1605', False, 'Primera parte.'), ('1554', False, 'Lazarillo.'), ('1635', False, 'La vida es sueño.')]),
        dict(q='El supuesto autor árabe del Quijote es…', o=[('Cide Hamete Benengeli', True, 'Juego narrativo.'), ('Avellaneda', False, 'Escribió un Quijote apócrifo.'), ('Patronio', False, 'Es de El conde Lucanor.'), ('Frestón', False, 'Es el encantador.')]),
        dict(q='La intención declarada del Quijote es…', o=[('parodiar los libros de caballerías', True, 'Lo dice el prólogo.'), ('criticar a la Iglesia', False, 'No.'), ('narrar una biografía', False, 'No.'), ('enseñar historia', False, 'No.')]),
    ],
    trucos=['Recuerda 1605 y 1615 y las tres salidas.', 'Relaciona cada aventura con un tema.', 'Usa «perspectivismo» y «metaliteratura» con un ejemplo.'],
    errores=['Decir que el Quijote es solo humor.', 'Confundir el Quijote de Avellaneda con la segunda parte de Cervantes.', 'Olvidar las Novelas ejemplares.'],
    videos=[('3-ImQcHdO-M', 'Don Quijote de la Mancha: resumen, personajes, temas e ideas', 'Exam SAM')],
    mas=r'''<p>Lee el capítulo de los molinos (I, 8) y el de la muerte de don Quijote (II, 74). Compara el tono de ambos y el cambio del protagonista.</p>''',
)
